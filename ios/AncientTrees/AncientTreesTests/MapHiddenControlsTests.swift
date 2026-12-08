// The release check of 2026-12-08 (ButtonWalk, iPhone SE) and CI since at least
// 2026-12-04 found "Compass" and "About this map" on every map screen as buttons
// that change nothing when tapped. Both are MapLibre's own controls, which we
// hide on every update (TreeMap.swift: our recentre button resets north, and the
// map credit lives in About). Hidden, they still reached VoiceOver and every UI
// test, because MLNMapView is an accessibility container that hands out its
// compass and attribution button from accessibilityElement(at:) whatever their
// isHidden or isAccessibilityElement says. LaidOutMapView leaves them out of
// that list now.

import Testing
import UIKit
import MapLibre
@testable import AncientTrees

@MainActor
struct TheMapsHiddenControlsAreNotOfferedToVoiceOver {

    private static func elements(of map: LaidOutMapView) -> [AnyObject] {
        (0..<map.accessibilityElementCount()).compactMap { map.accessibilityElement(at: $0) as AnyObject? }
    }

    @Test func neitherTheCompassNorTheCreditButtonIsListed() {
        let map = LaidOutMapView(frame: CGRect(x: 0, y: 0, width: 375, height: 667), styleURL: nil)
        let listed = Self.elements(of: map)
        #expect(!listed.contains { $0 === map.compassView })
        #expect(!listed.contains { $0 === map.attributionButton })
        #expect(map.index(ofAccessibilityElement: map.compassView) == NSNotFound)
        #expect(map.index(ofAccessibilityElement: map.attributionButton) == NSNotFound)
    }

    @Test func everythingElseKeepsItsPlaceInTheList() {
        let map = LaidOutMapView(frame: CGRect(x: 0, y: 0, width: 375, height: 667), styleURL: nil)
        let listed = Self.elements(of: map)
        #expect(listed.count == map.accessibilityElementCount())
        for (i, e) in listed.enumerated() {
            #expect(map.index(ofAccessibilityElement: e) == i)
        }
        #expect(map.accessibilityElement(at: listed.count) == nil)
        #expect(map.accessibilityElement(at: -1) == nil)
    }
}
