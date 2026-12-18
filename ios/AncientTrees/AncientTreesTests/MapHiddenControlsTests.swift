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

    // 2026-12-18: the searched place's name ("Aarhus") is words on the map, and
    // MapLibre listed it as a button, 28 points high; appfit went red on it.

    private final class DrawsTheName: NSObject, MLNMapViewDelegate {
        func mapView(_ mapView: MLNMapView, viewFor annotation: MLNAnnotation) -> MLNAnnotationView? {
            MainActor.assumeIsolated {
                annotation.title == "Aarhus" ? TreeMap.Coordinator.placeLabelView("Aarhus") : nil
            }
        }
    }

    /// Once with the name drawn as its view, once with MapLibre's stand-in.
    @Test(arguments: [true, false]) func thePlacesNameIsNotOfferedAsAButton(drawn: Bool) async throws {
        // MapLibre lists pins only once a style is there: an empty one, on disk.
        let style = FileManager.default.temporaryDirectory.appendingPathComponent("empty-style.json")
        try Data(#"{"version":8,"sources":{},"layers":[]}"#.utf8).write(to: style)
        let map = LaidOutMapView(frame: CGRect(x: 0, y: 0, width: 375, height: 667), styleURL: style)
        // In the app's own scene, or the map never draws a frame.
        let scene = try #require(UIApplication.shared.connectedScenes.compactMap { $0 as? UIWindowScene }.first)
        let window = UIWindow(windowScene: scene)
        window.addSubview(map)
        window.isHidden = false
        defer { window.isHidden = true }
        let delegate = DrawsTheName()
        if drawn { map.delegate = delegate }
        let spot = CLLocationCoordinate2D(latitude: 56.15, longitude: 10.2)
        map.setCenter(spot, zoomLevel: 10, animated: false)
        let pins = ["Another pin", "Aarhus"].map { title in
            let pin = MLNPointAnnotation()
            pin.coordinate = spot
            pin.title = title
            return pin
        }
        map.addAnnotations(pins)
        func names() -> [String] {
            Self.elements(of: map).compactMap { ($0 as? NSObject)?.accessibilityLabel }
        }
        for _ in 0..<100 where !names().contains("Aarhus") {
            try await Task.sleep(for: .milliseconds(50))
        }
        // MapLibre does list it, or this test proves nothing.
        #expect(names().contains("Aarhus"))
        map.placeName = pins[1]
        #expect(!names().contains("Aarhus"))
        #expect(names().contains("Another pin"))
        let listed = Self.elements(of: map)
        #expect(listed.count == map.accessibilityElementCount())
        for (i, e) in listed.enumerated() {
            #expect(map.index(ofAccessibilityElement: e) == i)
        }
        map.removeAnnotation(pins[1])
        #expect(names().contains("Another pin"))
        map.delegate = nil
    }
}
