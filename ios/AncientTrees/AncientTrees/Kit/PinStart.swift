// WHERE A PIN MAP OPENS WHEN THE PHONE DOES NOT KNOW WHERE YOU ARE
//
// A reader in Ferrara (2026-11-28) added a tree with no location fix, and the
// "where does it stand?" map opened on a street at Dam square, the app's
// first-launch default: nothing in Italy to pan to. Google Maps and Apple Maps
// open on your country when they have no fix, so this does too (Hidde,
// 2026-11-29: "Yes, build it"). The country comes from the account first (the
// flag a person chose on their profile), then from the phone's own region
// setting (no permission needed), and only then the wide view of Western
// Europe. The country's box is drawn from the trees we map there, so nothing
// new is stored and a country we do not map falls back to Europe.
//
// The same rule on Android: android/.../ui/PinStart.kt.
import Foundation

enum PinStart {
    /// The app's no-fix default (ContentView.origin).
    static let guess = (lat: 52.3731, lng: 4.8922)
    /// A known spot: the street.
    static let streetMetres = 400.0
    /// No country to go on: Western Europe around the guess.
    static let europeMetres = 1_500_000.0
    /// A photo from the library that does not say where (feedback 2423, 2026-12-12;
    /// Hidde, 2026-12-17: "Ja, bouw het"): you are rarely standing at that tree. A
    /// reader got the street she was in and her tree stood 50 km off, so the map
    /// opens on the region around you.
    static let regionMetres = 100_000.0
    /// Wider than this across, a pin says which village and not which tree.
    static let widestPinMetres = 3_000.0
    static func tooWide(_ metres: Double) -> Bool { metres > widestPinMetres }

    /// THE MAP OPENS WHERE THE PHONE IS, WHICH IS NOT AN ANSWER (Hidde, 2026-12-27):
    /// one press on "The tree is here" filed the tree where the phone was. So the pin counts once
    /// the person has put it somewhere: a finger on the map, an address, the locate
    /// arrow, or a pin they dropped before this step. PlacePin asks the same.
    static func mayPlace(dropped: Bool, moved: Bool) -> Bool { dropped || moved }

    /// True when the point is the no-fix default, not a place anybody chose.
    static func isGuess(_ lat: Double, _ lng: Double) -> Bool {
        Geo.km((lat, lng), guess) < 0.05
    }

    /// Apple's English name for a region code, spelled the way our countries are.
    static func countryName(code: String?) -> String? {
        guard let code, code.count == 2,
              let name = Locale(identifier: "en_US").localizedString(forRegionCode: code.uppercased())
        else { return nil }
        return aliases[name] ?? name
    }

    /// The way back: "United Kingdom" to "GB", for the flag beside a country's name.
    static func code(country: String) -> String? { codes[country] }
    private static let codes: [String: String] = Dictionary(
        Locale.Region.isoRegions.compactMap { r in countryName(code: r.identifier).map { ($0, r.identifier) } },
        uniquingKeysWith: { a, _ in a })

    /// Where a name from the system differs from ours.
    static let aliases: [String: String] = [
        "Czechia": "Czech Republic",
        "Türkiye": "Turkey",
        "Turkiye": "Turkey",
        "United States of America": "United States",
        "Congo - Kinshasa": "Democratic Republic of the Congo",
        "Myanmar (Burma)": "Myanmar",
    ]

    /// Where a pin map opens: the point itself on a street when it is known;
    /// for the no-fix guess, the first country in `codes` we map trees in;
    /// else Western Europe.
    static func opening(lat: Double, lng: Double, known: Bool, codes: [String?],
                                    trees: [(lat: Double, lng: Double, country: String)], elsewhere: Bool = false)
        -> (lat: Double, lng: Double, metres: Double) {
        if known || !isGuess(lat, lng) { return (lat, lng, elsewhere ? regionMetres : streetMetres) }
        for code in codes {
            guard let name = countryName(code: code) else { continue }
            let here = trees.filter { $0.country == name }
            guard !here.isEmpty, let box = box(here.map { ($0.lat, $0.lng) }) else { continue }
            return box
        }
        return (lat, lng, europeMetres)
    }

    /// The trees' middle and a span that shows them all, without the islands
    /// and overseas parts that would frame an ocean: points further than
    /// 1,500 km from the median are left out.
    static func box(_ points: [(Double, Double)]) -> (lat: Double, lng: Double, metres: Double)? {
        guard !points.isEmpty else { return nil }
        let mLat = points.map(\.0).sorted()[points.count / 2]
        let mLng = points.map(\.1).sorted()[points.count / 2]
        let main = points.filter { Geo.km(($0.0, $0.1), (mLat, mLng)) <= 1_500 }
        guard let loLat = main.map(\.0).min(), let hiLat = main.map(\.0).max(),
              let loLng = main.map(\.1).min(), let hiLng = main.map(\.1).max() else { return nil }
        let midLat = (loLat + hiLat) / 2
        let tall = (hiLat - loLat) * 111_000
        let wide = (hiLng - loLng) * 111_000 * cos(midLat * .pi / 180)
        let metres = min(2_500_000, max(50_000, max(tall, wide) * 1.3))
        return (midLat, (loLng + hiLng) / 2, metres)
    }
}
