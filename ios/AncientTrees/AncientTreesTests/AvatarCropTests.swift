import XCTest
@testable import AncientTrees

/// Move and Scale for a profile picture (2026-12-14). The same cases as
/// android AvatarCropTest and site/src/lib/avatar-crop-js.ts's check.
final class AvatarCropTests: XCTestCase {
    let photo = CGSize(width: 4000, height: 3000)   // landscape
    let d: CGFloat = 300

    func testAtZoomOneTheShortSideFillsTheCircle() {
        let r = AvatarCrop.rect(image: photo, d: d, zoom: 1, offset: .zero)
        XCTAssertEqual(r.width, 3000, accuracy: 0.5)
        XCTAssertEqual(r.minX, 500, accuracy: 0.5)
        XCTAssertEqual(r.minY, 0, accuracy: 0.5)
    }

    func testZoomingInKeepsASmallerSquareAroundTheMiddle() {
        let r = AvatarCrop.rect(image: photo, d: d, zoom: 2, offset: .zero)
        XCTAssertEqual(r.width, 1500, accuracy: 0.5)
        XCTAssertEqual(r.midX, 2000, accuracy: 0.5)
        XCTAssertEqual(r.midY, 1500, accuracy: 0.5)
    }

    func testDraggingFarNeverShowsPastAnEdge() {
        let r = AvatarCrop.rect(image: photo, d: d, zoom: 1, offset: CGSize(width: 9999, height: 9999))
        XCTAssertEqual(r.minX, 0, accuracy: 0.5)   // dragged right shows the left edge
        XCTAssertEqual(r.minY, 0, accuracy: 0.5)   // no room vertically at zoom 1
        let l = AvatarCrop.rect(image: photo, d: d, zoom: 1, offset: CGSize(width: -9999, height: 0))
        XCTAssertEqual(l.maxX, 4000, accuracy: 0.5)
    }

    func testZoomStaysBetweenOneAndFour() {
        XCTAssertEqual(AvatarCrop.rect(image: photo, d: d, zoom: 0.2, offset: .zero).width, 3000, accuracy: 0.5)
        XCTAssertEqual(AvatarCrop.rect(image: photo, d: d, zoom: 10, offset: .zero).width, 750, accuracy: 0.5)
    }
}
