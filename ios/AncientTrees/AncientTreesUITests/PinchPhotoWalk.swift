import XCTest

/// PINCHING THE PHOTOGRAPH ON A TREE'S PAGE ZOOMS IT (a reader, 2026-12-18, who
/// asked for zoomable photographs while the viewer had it behind a tap). The real
/// gesture on the real page: the hero sits in a pager inside a scroll view, and
/// either could swallow the second finger. Android's PinchPhotoWalk is the same.
final class PinchPhotoWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    func testPinchOpensThePhotographAndATapStillDoes() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-cover", "-no-review-prompt", "-tab=0", "-open=tree:ath_004"]
        app.launch()
        let hero = app.descendants(matching: .any)["tree-photo-open"].firstMatch
        XCTAssertTrue(hero.waitForExistence(timeout: 60), "no photograph on the tree's page")
        sleep(3)
        keep(app, "pinch-1-page")
        hero.pinch(withScale: 2.2, velocity: 2)
        let close = app.buttons["photo-close"].firstMatch
        XCTAssertTrue(close.waitForExistence(timeout: 5), "pinching the photograph did nothing")
        sleep(2)
        keep(app, "pinch-2-zoomed")
        // The photograph is a landscape: whole, it leaves black above it; magnified,
        // it fills the screen there. An open viewer alone passed while nothing was
        // zoomed (2026-12-20).
        XCTAssertGreaterThan(brightness(app, atHeight: 0.28), 0.05, "the photograph opened, but not zoomed in")
        close.tap()
        XCTAssertTrue(close.waitForNonExistence(timeout: 5), "the viewer did not close")
        hero.tap()
        XCTAssertTrue(close.waitForExistence(timeout: 5), "a tap no longer opens the photograph")
        sleep(1)
        keep(app, "pinch-3-tapped")
        XCTAssertLessThan(brightness(app, atHeight: 0.28), 0.05, "a tap should open the whole photograph")
    }

    /// The mean brightness of a thin band across the screen, 0 black to 1 white.
    private func brightness(_ app: XCUIApplication, atHeight y: CGFloat) -> CGFloat {
        guard let cg = app.screenshot().image.cgImage,
              let band = cg.cropping(to: CGRect(x: 0, y: CGFloat(cg.height) * y, width: CGFloat(cg.width), height: 20)) else { return -1 }
        var px: [UInt8] = [0, 0, 0, 0]
        let ctx = CGContext(data: &px, width: 1, height: 1, bitsPerComponent: 8, bytesPerRow: 4,
                            space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)
        ctx?.interpolationQuality = .high
        ctx?.draw(band, in: CGRect(x: 0, y: 0, width: 1, height: 1))
        return (CGFloat(px[0]) + CGFloat(px[1]) + CGFloat(px[2])) / 765
    }

    private func keep(_ app: XCUIApplication, _ name: String) {
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.name = name
        shot.lifetime = .keepAlways
        add(shot)
    }
}
