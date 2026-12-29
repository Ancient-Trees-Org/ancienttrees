// PEOPLE YOU MAY KNOW, between the photographs in the Feed (FeedPeople.swift): Follow
// answers, the cross takes that one card away, a face opens the profile. Android walks it
// in FlowWalk; the iPhone walked it nowhere until 2026-12-29.
import XCTest

final class FeedPeopleWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    func testFollowCrossAndProfile() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-no-review-prompt", "-AppleLanguages", "(en)",
                               "-signed-in", "-people-demo", "-tab=4"]
        app.launch()
        let follow = app.buttons["feed-person-follow"].firstMatch
        XCTAssertTrue(app.buttons["feed-filter-everyone"].firstMatch.waitForExistence(timeout: 45), "no Feed")
        // It stands after ten to sixteen photographs. Half a screen at a time, so it is never thrown past.
        for _ in 0..<30 where !(follow.exists && follow.isHittable && follow.frame.maxY < app.frame.height * 0.8) {
            app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.75))
                .press(forDuration: 0.05, thenDragTo: app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.35)),
                       withVelocity: .default, thenHoldForDuration: 0.1)
        }
        XCTAssertTrue(follow.waitUntilSettled(), "People you may know is nowhere in the Feed")
        XCTAssertEqual(follow.label, "Follow")
        follow.tap()
        expectation(for: NSPredicate(format: "label == 'Following'"), evaluatedWith: follow)
        waitForExpectations(timeout: 5)

        let cross = app.buttons["feed-person-dismiss"].firstMatch
        let gone = cross.label
        cross.tap()
        XCTAssertTrue(app.buttons[gone].waitForNonExistence(timeout: 5), "the cross left its card standing")
        XCTAssertTrue(app.buttons["feed-person"].firstMatch.exists, "the cross took the whole row")

        // Marieke is the made-up person with a public profile, so her name proves whose page it is.
        let face = app.buttons.matching(NSPredicate(format: "identifier == 'feed-person' AND label CONTAINS 'Marieke'")).firstMatch
        XCTAssertTrue(face.waitForExistence(timeout: 5), "no card for Marieke")
        face.tapWhenSettled()
        let name = app.staticTexts["person-name"].firstMatch
        XCTAssertTrue(name.waitForExistence(timeout: 15), "a face opened no profile")
        XCTAssertEqual(name.label, "Marieke", "a face opened somebody else")
    }
}
