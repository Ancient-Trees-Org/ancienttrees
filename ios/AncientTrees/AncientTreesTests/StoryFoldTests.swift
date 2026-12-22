// A story folds past 150 words, never at or under it (Hidde, 2026-12-22;
// data/story-fold.json).
import XCTest
@testable import AncientTrees

final class StoryFoldTests: XCTestCase {
    private func story(_ n: Int) -> String { Array(repeating: "olive", count: n).joined(separator: " ") + "." }

    func testOnlyALongStoryFolds() {
        XCTAssertNil(StoryFold.limit(for: ""))
        XCTAssertNil(StoryFold.limit(for: story(150)))
        XCTAssertEqual(StoryFold.limit(for: story(151)), 5)
    }

    /// Japanese has no spaces: split on them, the whole story is one word.
    func testJapaneseIsCountedInWords() {
        let sentence = "この木は古い公園に立っています。"
        XCTAssertGreaterThan(StoryFold.wordCount(sentence), 4)
        XCTAssertEqual(StoryFold.limit(for: String(repeating: sentence, count: 60)), 5)
    }
}
