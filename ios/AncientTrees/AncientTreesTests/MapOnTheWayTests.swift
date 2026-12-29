import MapKit
import SwiftUI
import XCTest
@testable import AncientTrees

/// THE LIST STAYS ON THE PLACE ASKED FOR WHILE THE MAP IS ON ITS WAY (Hidde,
/// 2026-12-29: "dan gaat die naar de nieuwe plek maar dan verschijnt de [no]
/// trees are here kaart terwijl die gewoon nog onderweg is"). The sheet rises
/// to its middle stop with the search, which cuts the first move short; where
/// the map stood at that moment was reported as where it was, so the list
/// described the place you had left. Every position the map reports after a
/// search must be the place searched for.
@MainActor
final class MapOnTheWayTests: XCTestCase {
    @Observable final class Search {
        var region: MKCoordinateRegion?
        var move: (token: UUID, region: MKCoordinateRegion)?
        var sheet: SheetHeight = .peek
        var said: [CLLocationCoordinate2D] = []
    }

    struct Host: View {
        let s: Search
        var body: some View {
            TreeMap(trees: [], focus: .init(latitude: 52.37, longitude: 4.90),
                    sheetLift: s.sheet,
                    region: Binding(get: { s.region }, set: { s.region = $0; if let c = $0?.center { s.said.append(c) } }),
                    moveTo: s.move, selected: .constant(nil))
        }
    }

    private func reports(to lat: Double, _ lng: Double) async throws -> [CLLocationCoordinate2D] {
        let s = Search()
        // In the app's own scene, or the map never draws a frame (MapHiddenControlsTests).
        let scene = try XCTUnwrap(UIApplication.shared.connectedScenes.compactMap { $0 as? UIWindowScene }.first)
        let window = UIWindow(windowScene: scene)
        window.rootViewController = UIHostingController(rootView: Host(s: s))
        window.makeKeyAndVisible()
        defer { window.isHidden = true }
        try await Task.sleep(for: .seconds(2))
        s.said = []
        // MapTab.take: the place, the list on it, then the sheet.
        let there = MKCoordinateRegion(center: .init(latitude: lat, longitude: lng),
                                       latitudinalMeters: 3000, longitudinalMeters: 3000)
        s.move = (UUID(), there)
        s.region = there
        // A moment later, as on the phone: the card or the search is still going down.
        try await Task.sleep(for: .milliseconds(100))
        s.sheet = .half
        try await Task.sleep(for: .seconds(5))
        XCTAssertFalse(s.said.isEmpty, "the map never said where it landed")
        return s.said
    }

    func testAPlaceNextDoorIsTheOnlyPlaceReported() async throws {
        for c in try await reports(to: 52.37, 4.96) {
            XCTAssertEqual(c.longitude, 4.96, accuracy: 0.01, "reported on the way")
        }
    }

    func testAPlaceFarAwayIsTheOnlyPlaceReported() async throws {
        for c in try await reports(to: 41.90, 12.49) {
            XCTAssertEqual(c.longitude, 12.49, accuracy: 0.01, "reported on the way")
            XCTAssertEqual(c.latitude, 41.90, accuracy: 0.02, "reported on the way")
        }
    }
}
