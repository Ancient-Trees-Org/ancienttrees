// The language each event carries (Hidde, 2026-12-31): the one the app is shown
// in, two letters, the same shape Android sends (MeasureTest.kt).
import XCTest
@testable import AncientTrees

final class MeasureLanguageTests: XCTestCase {
    func testTheShownLanguageInTwoLetters() {
        XCTAssertEqual(Measure.language(["es"]), "es")
        XCTAssertEqual(Measure.language(["pt-BR", "en"]), "pt")
        XCTAssertEqual(Measure.language([]), "en")
    }
}
