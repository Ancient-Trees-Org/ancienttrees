import XCTest

/// ONE OR TWO COLLECTED TREES END IN "ADD A TREE" (Hidde, 2026-12-17: "Ja, bouw
/// het"). The tile opens the sheet the camera disc opens, with the camera and
/// the photos; a full row of three carries none.
final class AddTileWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    private func myTrees(_ collected: String, _ more: [String] = []) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-signed-in", "-reset-collection", "-no-cover", "-no-location-ask", "-tab=2",
                               "-collected=\(collected)", "-at=51.5072,-0.1276"] + more
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any).matching(identifier: "tree-card").firstMatch
            .waitForExistence(timeout: 30), "Collected shows no tree")
        return app
    }

    private func frame(_ name: String) {
        let shot = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
        shot.name = name
        shot.lifetime = .keepAlways
        add(shot)
    }

    func testTheTileOpensTheAddSheet() {
        let app = myTrees("lon_001")
        let tile = app.descendants(matching: .any).matching(identifier: "mytrees-add-tile").firstMatch
        XCTAssertTrue(tile.waitForExistence(timeout: 10), "one collected tree and no tile to add another")
        frame("add-tile")
        tile.tapWhenSettled()
        XCTAssertTrue(app.buttons["add-start"].waitForExistence(timeout: 10), "the tile did not open Add a tree")
        XCTAssertTrue(app.buttons["add-library"].exists, "Add a tree without the photo library")
        frame("add-tile-sheet")
    }

    /// The longest words, in the dark, beside two trees.
    func testTheTileInGerman() {
        let app = myTrees("lon_001,lon_002", ["-AppleLanguages", "(de)", "-appearance", "dark"])
        XCTAssertTrue(app.descendants(matching: .any).matching(identifier: "mytrees-add-tile").firstMatch
            .waitForExistence(timeout: 10))
        frame("add-tile-de")
    }

    func testAFullRowHasNoTile() {
        let app = myTrees("lon_001,lon_002,lon_003")
        XCTAssertFalse(app.descendants(matching: .any).matching(identifier: "mytrees-add-tile").firstMatch.exists)
    }
}
