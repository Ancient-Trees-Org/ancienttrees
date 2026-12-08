import XCTest

/// A COUNTRY YOU PICK STAYS PICKED (2026-11-22, a reader: "helaas wil het land
/// bij mij nog niet blijven staan", after the server took the flag again).
/// The editor filled its name and country in a .task on the Form, and the
/// Country picker pushes its list over that Form, so coming back ran the task
/// again and put the old country back before Save. This picks Belgium
/// over a profile that has NL and checks the row still says so on return.
final class CountryStaysWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    func testAPickedCountryStaysOnTheRow() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-signed-in", "-tab=2", "-profile-edit", "-country=NL"]
        app.launch()

        let row = app.buttons["profile-country"].firstMatch
        XCTAssertTrue(row.waitForExistence(timeout: 30), "the editor shows no Country row")
        // The row is there before the profile's country has filled it in (run
        // 46320726974: the same code passed at 20:20 and failed at 22:58), so
        // wait for the saved country instead of reading the label once.
        for _ in 0..<40 where !Self.says(row, "Netherlands") { usleep(500_000) }
        XCTAssertTrue(Self.says(row, "Netherlands"), "the row does not start on the saved country")
        row.tapWhenSettled()

        // Picked through the search, one row and no scrolling (2026-12-07:
        // up to twelve swipes for "Don't show" at the top, then a tap on a
        // list still gliding, failed three ways on CI's iOS 26 runner: no
        // Don't show found, or a tap that never left the list). Any other
        // country than the saved one tests the same thing.
        let search = app.searchFields["Search countries"]
        XCTAssertTrue(search.waitForExistence(timeout: 10), "the country list did not open")
        search.tap()
        search.typeText("Belgium")
        let pick = app.buttons.containing(NSPredicate(format: "label CONTAINS %@", "Belgium")).firstMatch
        XCTAssertTrue(pick.waitForExistence(timeout: 10), "the search found no Belgium")
        pick.tapWhenSettled()

        XCTAssertTrue(row.waitForExistence(timeout: 20), "the list did not go back to the editor")
        // Long enough for an appearance task to have run again.
        sleep(3)
        XCTAssertTrue(Self.says(row, "Belgium"),
                      "coming back from the list put the old country back: \(row.label) / \(String(describing: row.value))")
    }

    static func says(_ e: XCUIElement, _ text: String) -> Bool {
        e.label.contains(text) || ((e.value as? String)?.contains(text) ?? false)
    }
}
