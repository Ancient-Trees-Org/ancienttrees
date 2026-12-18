// The share card is drawn in code, so nobody sees it unless something looks.
//
// A blank or half-drawn card is the kind of fault that ships silently: the
// button works, the sheet opens, and what leaves the phone is a black
// rectangle with our name on it. These assertions cannot judge whether it is
// any good, which is a session's job with eyes; they check that it exists, is
// the shape it claims, and is not one flat colour.
//
// It also writes the PNG to the test bundle's temporary directory and prints
// the path, so a session can open the thing it just rendered.

import XCTest
import SwiftUI
@testable import AncientTrees

@MainActor
final class ShareCardTests: XCTestCase {

    private func photo(_ w: CGFloat = 1200, _ h: CGFloat = 1600) -> UIImage {
        let format = UIGraphicsImageRendererFormat()
        format.scale = 1
        return UIGraphicsImageRenderer(size: CGSize(width: w, height: h), format: format).image { ctx in
            UIColor(red: 0.72, green: 0.83, blue: 0.90, alpha: 1).setFill()
            ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
            UIColor(red: 0.29, green: 0.42, blue: 0.20, alpha: 1).setFill()
            ctx.cgContext.fillEllipse(in: CGRect(x: w * 0.1, y: h * 0.1, width: w * 0.8, height: h * 0.7))
        }
    }

    /// THE CARD TAKES THE PHOTOGRAPH'S SHAPE (Hidde, 2026-12-18), so a lying
    /// photograph is not cut to a standing card with the tree half gone.
    func testTheCardTakesThePhotographsShape() throws {
        for (w, h, cw, ch) in [(1200, 1600, 1080, 1440), (1600, 1200, 1440, 1080), (900, 900, 1080, 1080),
                               (1080, 1920, 1080, 1440), (1920, 1080, 1440, 1080)] as [(CGFloat, CGFloat, CGFloat, CGFloat)] {
            let card = ShareCard.render(photo: photo(w, h), name: "The Poplar of Borneostraat", place: "Heemstede, Netherlands")
            XCTAssertEqual(card.size, CGSize(width: cw, height: ch), "\(w) by \(h)")
            XCTAssertEqual(card.scale, 1)
            try write(card, "share-card-\(Int(w))x\(Int(h)).png")
        }
    }

    /// Real photographs from a folder, for a session's eyes.
    func testTheCardOnRealPhotographs() throws {
        guard let dir = ProcessInfo.processInfo.environment["SHARE_CARD_PHOTOS"] else { throw XCTSkip("no folder given") }
        let names = ["The Poplar of Borneostraat", "The Fig with the Painted Roots", "The Tisbury Yew",
                     "The Christmas Tree of Rosebery Street", "The Dragon Tree of Quinta Conde dos Arcos"]
        for (i, name) in names.enumerated() {
            let img = try XCTUnwrap(UIImage(contentsOfFile: dir + "/p\(i).jpg"))
            try write(ShareCard.render(photo: img, name: name, place: "Heemstede, Netherlands"), "real-\(i).png")
        }
    }

    /// A tree whose photograph has gone missing still gets a card, because a
    /// share button that works on most trees is a control nobody trusts.
    func testACardIsStillDrawnWithoutAPhotograph() throws {
        let card = ShareCard.render(photo: nil, name: "The lime by the water", place: nil)
        XCTAssertEqual(card.size, CGSize(width: 1080, height: 1440))
        try write(card, "share-card-nophoto.png")
    }

    func testANameNeverLeavesOneWordAlone() throws {
        let font = try XCTUnwrap(UIFont(name: "Gabarito-Bold", size: ShareCard.nameSize))
        XCTAssertEqual(ShareCard.balanced("The Christmas Tree of Rosebery Street", font: font, width: 952),
                       ["The Christmas Tree", "of Rosebery Street"])
        XCTAssertEqual(ShareCard.balanced("The Tisbury Yew", font: font, width: 952), ["The Tisbury Yew"])
    }

    func testOurIconIsInTheApp() { XCTAssertNotNil(UIImage(named: "ShareIcon")) }

    func testACityThatIsItsCountryIsSaidOnce() {
        XCTAssertEqual(ShareCard.place("Heemstede", "Netherlands"), "Heemstede, Netherlands")
        XCTAssertEqual(ShareCard.place("Singapore", "Singapore"), "Singapore")
    }

    /// Not one flat colour, which is what a card renders as when nothing drew.
    func testTheCardIsNotBlank() throws {
        let card = ShareCard.render(photo: photo(), name: "The oak on my street", place: nil)
        let cg = try XCTUnwrap(card.cgImage)
        var seen = Set<UInt32>()
        let w = cg.width, h = cg.height
        var pixels = [UInt32](repeating: 0, count: w * h)
        let space = CGColorSpaceCreateDeviceRGB()
        let ctx = try XCTUnwrap(CGContext(data: &pixels, width: w, height: h,
                                          bitsPerComponent: 8, bytesPerRow: w * 4,
                                          space: space,
                                          bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue))
        ctx.draw(cg, in: CGRect(x: 0, y: 0, width: w, height: h))
        for y in stride(from: 0, to: h, by: 20) {
            for x in stride(from: 0, to: w, by: 20) { seen.insert(pixels[y * w + x]) }
        }
        XCTAssertGreaterThan(seen.count, 20, "the card is one flat colour, so nothing drew")
    }

    private func write(_ image: UIImage, _ name: String) throws {
        // SHARE_CARD_OUT lets a session put the picture somewhere it can open
        // it: the app's own temporary directory is inside a container that
        // xcodebuild deletes as the run ends, so the file is gone before
        // anybody can look. Pass it as TEST_RUNNER_SHARE_CARD_OUT.
        let dir = ProcessInfo.processInfo.environment["SHARE_CARD_OUT"]
            .map { URL(fileURLWithPath: $0) } ?? FileManager.default.temporaryDirectory
        let url = dir.appendingPathComponent(name)
        try XCTUnwrap(image.pngData()).write(to: url)
        print("share card written to \(url.path)")
    }
}
