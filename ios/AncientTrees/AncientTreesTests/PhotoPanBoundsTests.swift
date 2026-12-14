// A magnified photograph could be dragged off the screen until only black was
// left (Hidde, 2026-12-14: "alle kanten opschuiven tot je m kwijt bent en een
// zwart scherm heb"). PanBounds holds it the way Apple Photos does: the picture's
// edge stops at the screen's edge, past it only rubber.

import XCTest
@testable import AncientTrees

final class PhotoPanBoundsTests: XCTestCase {
    let phone = CGSize(width: 390, height: 844)
    let landscape = CGSize(width: 4000, height: 3000)   // fits 390 x 292.5

    func testUnzoomedPictureDoesNotMove() {
        let l = PanBounds.limit(image: landscape, box: phone, scale: 1)
        XCTAssertEqual(l, .zero)
    }

    func testZoomedPanStopsAtThePicturesEdge() {
        let l = PanBounds.limit(image: landscape, box: phone, scale: 2)
        XCTAssertEqual(l.width, 195, accuracy: 0.01)          // (780 - 390) / 2
        XCTAssertEqual(l.height, 0, accuracy: 0.01)           // 585 tall, still under 844
        let far = PanBounds.clamp(CGSize(width: 5000, height: -5000), to: l)
        XCTAssertEqual(far.width, 195, accuracy: 0.01)
        XCTAssertEqual(far.height, 0, accuracy: 0.01)
    }

    func testRubberNeverLetsThePictureLeaveTheScreen() {
        let l = PanBounds.limit(image: landscape, box: phone, scale: 3)
        let r = PanBounds.rubber(CGSize(width: 100_000, height: -100_000), to: l, box: phone)
        XCTAssertLessThan(r.width, l.width + phone.width)
        XCTAssertGreaterThan(r.height, -(l.height + phone.height))
        // Inside the edge the finger is followed exactly.
        let inside = CGSize(width: l.width / 2, height: 0)
        XCTAssertEqual(PanBounds.rubber(inside, to: l, box: phone), inside)
    }

    func testUnknownPictureStillBounded() {
        let l = PanBounds.limit(image: nil, box: phone, scale: 2)
        XCTAssertEqual(l.width, 195, accuracy: 0.01)
        XCTAssertEqual(l.height, 422, accuracy: 0.01)
    }
}
