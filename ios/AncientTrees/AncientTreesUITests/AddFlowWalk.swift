// THE WHOLE WAY OF ADDING A TREE, a picture at every step (Hidde, 2026-12-30: "zet
// de hele flow visueel uit"). One walk through, so what one step leaves for the next
// is looked at too: the add sheet, which one is it, the one screen to fill in, the
// card to share over your own trees, and the saved tree's page.
import XCTest

final class AddFlowWalk: XCTestCase {
    /// The picture on the opening screen, by its place in this repository.
    private static let photo = URL(fileURLWithPath: #filePath).deletingLastPathComponent().deletingLastPathComponent()
        .appendingPathComponent("AncientTrees/Heroes/hero-3.jpg").path

    override func setUp() { continueAfterFailure = false }

    private func shot(_ name: String) {
        sleep(1)
        let a = XCTAttachment(screenshot: XCUIScreen.main.screenshot()); a.name = name; a.lifetime = .keepAlways; add(a)
    }
    private func open(_ args: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-cover", "-no-wall", "-no-location-ask", "-no-nudge", "-no-review-prompt", "-signed-in", "-mine-demo",
                               "-describe-photo=\(Self.photo)"] + args
        app.launch(); return app
    }

    func testFromThePhotographToYourTrees() {
        // A new spot each time: the trees of an earlier walk stay on the simulator.
        let at = String(format: "-at=52.%d,5.29%d", Int.random(in: 2130...2190), Int.random(in: 10...90))
        var app = open(["-collect", "-collect-identify", at])
        let new = app.buttons["collect-none-of-these"]
        XCTAssertTrue(new.waitForExistence(timeout: 30)); shot("2-which-one")
        new.tap()
        let save = app.buttons["draft-save"]
        XCTAssertTrue(save.waitForExistence(timeout: 10), "Add new tree opened no screen"); shot("3-fill-in")
        app.swipeUp(); shot("4-fill-in-below")
        let age = app.textFields["edit-tree-age"]
        XCTAssertTrue(age.waitForExistence(timeout: 5)); age.tap(); age.typeText("150 years"); shot("5-typing")
        save.tap()
        let done = app.buttons["saved-done"]
        XCTAssertTrue(done.waitForExistence(timeout: 15), "no card after Save"); shot("6-saved")
        done.tap()
        XCTAssertTrue(app.descendants(matching: .any)["collect-lane"].firstMatch.waitForExistence(timeout: 10), "Save did not land on your trees"); shot("7-your-trees")
        app.buttons["mine-tile"].firstMatch.tap()
        XCTAssertTrue(app.descendants(matching: .any)["own-age"].firstMatch.waitForExistence(timeout: 10)); shot("8-its-page")
        // THE SAME SPOT AGAIN: your own tree is the question (2026-12-30, seen on these
        // pictures), where "We don't have a tree here yet" stood above it.
        app.terminate()
        app = open(["-collect", "-collect-identify", at])
        XCTAssertTrue(app.buttons["collect-yours-0"].waitForExistence(timeout: 30), "your own tree is not offered"); shot("e-your-own")
        XCTAssertFalse(app.staticTexts["A new tree?"].exists, "asks about a new tree with yours at 0 m")
    }

    func testTheAddSheetItself() {
        let app = open(["-collect"])
        XCTAssertTrue(app.descendants(matching: .any)["spot-sheet"].firstMatch.waitForExistence(timeout: 30)); shot("1-add")
    }

    func testTheOtherSteps() {
        var app = open(["-collect", "-collect-place"])
        XCTAssertTrue(app.descendants(matching: .any)["collect-place"].firstMatch.waitForExistence(timeout: 30)); shot("a-place")
        app.terminate()
        app = open(["-collect", "-collect-identify", "-at=52.3666,4.9084"])
        XCTAssertTrue(app.buttons["collect-candidate-0"].waitForExistence(timeout: 30)); shot("b-near")
        app.buttons["collect-candidate-0"].tap(); shot("c-compare")
        app.buttons["collect-back-to-list"].tap(); app.buttons["collect-not-sure"].tap()
        XCTAssertTrue(app.buttons["draft-save"].waitForExistence(timeout: 10)); shot("d-unsure")
    }
}
