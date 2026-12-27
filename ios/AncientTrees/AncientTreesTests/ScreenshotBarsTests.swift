// The question "Did you take this photo yourself?" rests on this reading
// (Kit/ScreenshotBars.swift). Android's ScreenshotBarsTest and
// scripts/test_photo_checks.py draw the same three pictures.
import CoreLocation
import Testing
import UIKit
@testable import AncientTrees

struct ScreenshotBarsTests {
    /// Noise where the photograph is, `band` outside it, and a light home bar.
    private func picture(_ w: Int, _ h: Int, photo: CGRect, homeBar: CGRect? = nil) -> UIImage {
        let f = UIGraphicsImageRendererFormat(); f.scale = 1
        return UIGraphicsImageRenderer(size: CGSize(width: w, height: h), format: f).image { c in
            UIColor.black.setFill(); c.fill(CGRect(x: 0, y: 0, width: w, height: h))
            var seed: UInt32 = 7
            for x in stride(from: photo.minX, to: photo.maxX, by: 10) {
                for y in stride(from: photo.minY, to: photo.maxY, by: 10) {
                    seed = seed &* 1_664_525 &+ 1_013_904_223
                    UIColor(white: 0.2 + 0.7 * CGFloat(seed >> 24) / 255, alpha: 1).setFill()
                    c.fill(CGRect(x: x, y: y, width: 10, height: 10).intersection(photo))
                }
            }
            if let homeBar { UIColor.lightGray.setFill(); c.fill(homeBar) }
        }
    }

    @Test func aScreenshotWithAHomeBarKeepsOnlyThePhotograph() throws {
        let shot = picture(740, 1600, photo: CGRect(x: 0, y: 306, width: 740, height: 986),
                           homeBar: CGRect(x: 238, y: 1578, width: 264, height: 8))
        let cut = try #require(ScreenshotBars.trimmed(shot))
        #expect(cut.size.width == 740)
        #expect(abs(cut.size.height - 970) < 20)
    }

    @Test func bandsLeftAndRightCountToo() throws {
        let shot = picture(1334, 750, photo: CGRect(x: 167, y: 0, width: 1000, height: 750))
        let cut = try #require(ScreenshotBars.trimmed(shot))
        #expect(cut.size.height == 750)
        #expect(abs(cut.size.width - 986) < 20)
    }

    @Test func anOrdinaryPhotographIsNotAsked() {
        #expect(ScreenshotBars.trimmed(picture(900, 1200, photo: CGRect(x: 0, y: 0, width: 900, height: 1200))) == nil)
        // Plain at the top only, as a clear sky is.
        #expect(ScreenshotBars.trimmed(picture(900, 1200, photo: CGRect(x: 0, y: 300, width: 900, height: 900))) == nil)
    }

    @Test func aNoKeepsTheOthers() throws {
        let shot = picture(740, 1600, photo: CGRect(x: 0, y: 306, width: 740, height: 986))
        let good = picture(900, 1200, photo: CGRect(x: 0, y: 0, width: 900, height: 1200))
        let day = Date(timeIntervalSince1970: 1_700_000_000)
        let p = LibrarySheet.Picked(image: shot, coordinate: .init(latitude: 52, longitude: 5),
                                    extras: [good], extraDates: [day])
        #expect(p.hasScreenshot)
        let left = try #require(p.withoutScreenshots())
        #expect(left.image === good)
        #expect(left.taken == day)
        #expect(left.coordinate == nil)
        #expect(left.extras.isEmpty)
        #expect(LibrarySheet.Picked(image: shot).withoutScreenshots() == nil)
        #expect(p.trimmed().hasScreenshot == false)
    }

    /// Chosen together, one tree: the first photograph that knows its place answers.
    @Test func theNextPhotographGivesThePlaceTheFirstLacks() throws {
        let a = picture(900, 1200, photo: CGRect(x: 0, y: 0, width: 900, height: 1200))
        let shot = picture(740, 1600, photo: CGRect(x: 0, y: 306, width: 740, height: 986))
        let sydney = CLLocationCoordinate2D(latitude: -33.86, longitude: 151.21)
        var p = LibrarySheet.Picked(image: a, extras: [a, a], extraDates: [nil, nil], extraPlaces: [nil, sydney])
        #expect(p.place?.latitude == -33.86)
        p.coordinate = .init(latitude: 52, longitude: 5)
        #expect(p.place?.latitude == 52)
        #expect(LibrarySheet.Picked(image: a, extras: [a], extraPlaces: [nil]).place == nil)
        // A screenshot left out takes its place with it; the one kept has its own.
        let kept = try #require(LibrarySheet.Picked(image: shot, coordinate: .init(latitude: 52, longitude: 5),
                                                    extras: [a], extraPlaces: [sydney]).withoutScreenshots())
        #expect(kept.place?.latitude == -33.86)
    }
}
