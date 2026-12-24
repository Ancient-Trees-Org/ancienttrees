// A tapped pin stays where the finger put it (Hidde, 2026-11-27: "dan verspringt
// de hele kaart"); the map moves only for a pin out of sight or under the card
// (CONVENTIONS.md, "Tapping a pin on a map that has a list in a sheet").
import XCTest
@testable import AncientTrees

final class TreeMapPinTapTests: XCTestCase {
    private let phone = CGSize(width: 402, height: 874)

    func testAPinInTheOpenUpperMapStaysPut() {
        XCTAssertFalse(TreeMap.pinNeedsMove(CGPoint(x: 200, y: 300), in: phone, topCover: 120))
    }

    func testAPinTheCardWouldCoverIsBroughtUp() {
        XCTAssertTrue(TreeMap.pinNeedsMove(CGPoint(x: 200, y: 700), in: phone, topCover: 120))
    }

    func testAPinUnderTheSearchFieldOrOffTheEdgeIsBroughtIn() {
        XCTAssertTrue(TreeMap.pinNeedsMove(CGPoint(x: 200, y: 100), in: phone, topCover: 120))
        XCTAssertTrue(TreeMap.pinNeedsMove(CGPoint(x: 10, y: 300), in: phone, topCover: 120))
        XCTAssertTrue(TreeMap.pinNeedsMove(CGPoint(x: 200, y: -50), in: phone, topCover: 120))
    }

    /// Hidde, 2026-12-24: a pin tapped over the UK zoomed the map in.
    func testATappedPinNeverZooms() {
        XCTAssertEqual(TreeMap.zoomForChosen(tapped: true, now: 4.2), 4.2)
        XCTAssertGreaterThan(TreeMap.zoomForChosen(tapped: false, now: 4.2), 8)
        XCTAssertEqual(TreeMap.zoomForChosen(tapped: false, now: 15), 15)
    }

    /// Once the card is up: only a pin in the strip between the controls and
    /// the card counts as seen.
    func testOnceTheCardIsUpOnlyACoveredPinIsHidden() {
        XCTAssertFalse(TreeMap.pinHidden(CGPoint(x: 200, y: 300), in: phone, top: 150, bottom: 380))
        XCTAssertTrue(TreeMap.pinHidden(CGPoint(x: 200, y: 600), in: phone, top: 150, bottom: 380))
        XCTAssertTrue(TreeMap.pinHidden(CGPoint(x: 200, y: 160), in: phone, top: 150, bottom: 380))
    }

    /// A pin just inside the card's strip moves only as far as it must
    /// (build 45 pass 3: it swung the whole map to centre it).
    func testAPinNearTheEdgeMovesOnlyAsFarAsItMust() {
        let open = TreeMap.openRect(phone, top: 150, bottom: 380)
        let d = TreeMap.shift(CGPoint(x: 200, y: open.maxY + 1), into: open)
        XCTAssertEqual(d.dx, 0)
        XCTAssertEqual(d.dy, 1, accuracy: 0.001)
        XCTAssertEqual(TreeMap.shift(CGPoint(x: 200, y: 300), into: open), CGVector(dx: 0, dy: 0))
    }
}
