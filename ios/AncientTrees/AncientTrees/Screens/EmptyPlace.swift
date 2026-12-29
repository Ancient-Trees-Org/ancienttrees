// A place we have no trees for becomes an ask to add one (Hidde, 2026-10-25).
//
// Convention: Google Maps and Apple Maps answer a search for any real town,
// whatever their own data holds there, and AllTrails' empty area offers the
// nearest thing it has rather than a dead end. So search finds the place in
// our own list (search_places, supabase/search-places.sql: GeoNames' towns,
// counties, states, countries, islands, parks and postcodes, in any language
// and with a typing error in it), the same list and the same rules as the
// website's search (site/src/lib/search-form.ts placeAnswer; Hidde, 2026-12-17:
// "Build it into the iPhone and Android apps too"). It was Apple's MKLocalSearch
// until then. Where we hold nothing the answer is the grey card below, the ask
// to add the first tree, and the nearest tree we do hold.
//
// Spacing is copied, not set by feel: the card is the map's arrival card
// (surfaceMuted, radius 14, padding 16, 16 in from the edges), the faint
// icon is the Want-to-visit ghost tile's (22 medium, inkSoft at 0.6), the
// button is the sheet button's 48 point capsule, and the row is MapSearch's
// row (14 between icon and words, a 24 point icon column, 56 tall).

import MapKit
import SwiftUI

/// A place in the world, ours or not, as the list gives it.
struct RealPlace: Identifiable, Equatable, Decodable {
    let name: String
    /// t town, r state or province, c county, k country, n island, park or
    /// known region, z postcode area.
    var kind = "t"
    var region = ""
    let country: String
    let lat: Double
    let lng: Double
    var zoom = 11
    /// exact, area (with its state or country behind it), begins, code, or a
    /// guess: close (a typing error), part (a city among other words).
    var how = "exact"
    var id: String { "\(kind)|\(name)|\(country)|\(Int(lat * 100))|\(Int(lng * 100))" }

    /// "Ohio, United States": where it lies, never its own name twice.
    var place: String {
        kind == "k" ? "" : (region.isEmpty || region == name ? "" : region + ", ") + country
    }
    /// How much the map shows: a town and its lanes at zoom 11, twice as wide
    /// for every step out.
    var span: Double { EmptyPlace.spanMetres * pow(2, Double(11 - zoom)) }
}

/// What the search shows for a list of places: ours among them, the rest on
/// the map, and whether the top one is a town with no tree of ours.
struct PlaceAnswer: Equatable {
    enum Ours: Hashable { case city(String), country(String), state(String) }
    var ours: [Ours] = []
    var rest: [RealPlace] = []
    /// The town the grey card is about.
    var card: RealPlace?
    /// The town the nearest tree is measured from.
    var from: RealPlace?
    var isEmpty: Bool { ours.isEmpty && rest.isEmpty }

    /// `oursFor` says which place of ours one stands for; `nearestKm` how far
    /// our nearest tree is from the first one.
    static func make(_ found: [RealPlace], speciesMatch: Bool, nearestKm: Double?,
                     oursFor: (RealPlace) -> Ours?) -> PlaceAnswer {
        var a = PlaceAnswer()
        var seen = Set<String>()
        for p in found {
            if let o = oursFor(p) {
                // "jamiaca" is Jamaica, though a guess further down is ours.
                if p.how == "close" && !a.rest.isEmpty { continue }
                if !a.ours.contains(o) { a.ours.append(o) }
            } else if seen.insert(p.kind == "t" ? p.id : p.name + "|" + p.country).inserted {
                a.rest.append(p)
            }
        }
        // Cedar, Linden and Olive are towns as well: the tree was meant.
        if speciesMatch { a.rest = Array(a.rest.prefix(3)); return a }
        if a.ours.isEmpty, let top = found.first, top.kind == "t", top.how != "close", top.how != "part" {
            a.from = top
            // A town with one of our trees inside 5 km is not empty.
            if (nearestKm ?? .infinity) >= EmptyPlace.emptyKm { a.card = top }
        }
        a.rest = Array(a.rest.prefix(max(2, 5 - a.ours.count)))
        return a
    }
}

/// The map asked to look at a town from somewhere that is not the map
/// (Discover's search). Equatable so MapTab can watch it.
struct PlaceOnMap: Equatable {
    let name: String
    let lat: Double
    let lng: Double
    var span = EmptyPlace.spanMetres
}

/// A search result on its way to the map tab (Navigator.searchOnMap). Each
/// request is new, so the same city picked twice still moves the map.
struct SearchOnMap: Equatable {
    let id = UUID()
    let hit: MapSearch.Hit
    static func == (a: Self, b: Self) -> Bool { a.id == b.id }
}

/// A tile or row that opens a city or a country: straight to the map framed on
/// it, through navigator.push, never a NavigationLink, whose push drew the old
/// page for a moment before the map took over (Hidde, 2026-11-04: "do 2").
struct PlaceLink<Label: View>: View {
    let route: Route
    @ViewBuilder let label: () -> Label
    @Environment(Navigator.self) private var navigator

    var body: some View {
        // A tap, not a Button: it sits in the map's sheet (sheetTap, 2026-11-05).
        label().sheetTap { navigator.push = route }
    }
}

enum EmptyPlace {
    /// Zoom 11 or so: a town and the country lanes around it.
    static let spanMetres: Double = 20_000
    /// With one of our trees closer than this a place is not empty, in the
    /// search and under the map alike.
    static let emptyKm: Double = 5

    /// Whether the map is still flying to the region asked for: the list stands
    /// on that region until the map says what the screen really shows, which is
    /// more. Santa Rosa from England read "No trees mapped in Santa Rosa yet"
    /// until the map landed on two trees (2026-12-29).
    static func onTheWay(asked: MKCoordinateRegion?, region: MKCoordinateRegion?) -> Bool {
        guard let a = asked, let r = region else { return false }
        return a.center.latitude == r.center.latitude && a.center.longitude == r.center.longitude
            && a.span.latitudeDelta == r.span.latitudeDelta && a.span.longitudeDelta == r.span.longitudeDelta
    }

    /// Whether the map asks for a first tree: only where there is plainly
    /// nothing (Hidde, 2026-12-29), never for a searched place, which has trees,
    /// and never before the catalogue is there to say so.
    static func asks(nearestKm: Double?, searching: Bool) -> Bool {
        guard let km = nearestKm, !searching else { return false }
        return km >= emptyKm
    }

    /// Places matching the query, best first. Empty on any failure (offline),
    /// which the caller reads as "nothing matches", the honest thing to say
    /// when nothing came back. Nothing typed is kept, here or on the server.
    static func lookup(_ query: String) async -> [RealPlace] {
        var body: [String: Any] = ["q": String(query.prefix(80)), "n": 6]
        // Whose 72500 and whose Hackney comes first.
        if let near = Locale.current.region?.identifier { body["near"] = near }
        guard let (data, resp) = try? await Net.data(for: Supa.request("/rest/v1/rpc/search_places", body: body)),
              (resp as? HTTPURLResponse)?.statusCode == 200 else { return [] }
        return (try? JSONDecoder().decode([RealPlace].self, from: data)) ?? []
    }

    /// The nearest tree in our catalogue to a point, and how far.
    static func nearest(in catalogue: Catalogue, lat: Double, lng: Double) -> (tree: Tree, km: Double)? {
        var best: (tree: Tree, km: Double)?
        for t in catalogue.trees {
            let d = t.distanceKm(from: lat, lng)
            if best == nil || d < best!.km { best = (t, d) }
        }
        return best
    }

    /// "27 km", "3.4 km", "17 mi": whole numbers once the decimal stops
    /// meaning anything, in the reader's own unit.
    static func distance(_ km: Double, _ unit: DistanceUnit) -> String {
        let v = unit == .metric ? km : km * 0.621371
        let u = unit == .metric ? String(localized: "km", comment: "unit: kilometres") : String(localized: "mi", comment: "unit: miles")
        return v < 10 ? String(localized: "\(v, specifier: "%.1f") \(u)") : String(localized: "\(Int(v.rounded())) \(u)")
    }
}

/// The grey card: no trees here yet, and the ask.
struct EmptyPlaceCard: View {
    /// nil says "here"; a name says where.
    let place: String?
    @Environment(Navigator.self) private var navigator

    var body: some View {
        VStack(alignment: .leading, spacing: 14) {
            VStack(alignment: .leading, spacing: 8) {
                Image(systemName: "tree")
                    .font(.system(size: 22, weight: .medium))
                    .foregroundStyle(Brand.inkSoft.opacity(0.6))
                    .accessibilityHidden(true)
                Text(place.map { String(localized: "No trees mapped in \($0) yet") } ?? String(localized: "No trees mapped here yet"))
                    .font(.system(size: 16, weight: .semibold))
                    .foregroundStyle(Brand.ink)
                    .fixedSize(horizontal: false, vertical: true)
                Text("Know an old tree here? Add the first one.")
                    .font(.system(size: 14))
                    .foregroundStyle(Brand.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
            }
            // The same deed every other "Add a tree" asks for (Discover's
            // growing card): the root opens the camera flow. A tap, not a
            // Button: this card sits in the map's sheet (sheetTap, 2026-11-05).
            Label("Add a tree", systemImage: "camera.fill")
                .font(.system(size: 16, weight: .semibold))
                .foregroundStyle(Brand.ink)
                .frame(maxWidth: .infinity).frame(height: 48)
                .background(Brand.surface, in: .capsule)
                .sheetTap { navigator.collectNearby = true }
                .accessibilityIdentifier("empty-place-add")
        }
        .padding(16)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Brand.surfaceMuted, in: .rect(cornerRadius: 14))
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("empty-place-card")
    }
}

/// One row, MapSearch's shape: icon, name, a line under it.
struct EmptyPlaceRow: View {
    let name: String
    let sub: String
    let icon: String
    var inset: CGFloat = 16

    var body: some View {
        HStack(spacing: 14) {
            Image(systemName: icon)
                .font(.system(size: 17))
                .foregroundStyle(Brand.moss)
                .frame(width: 24)
            VStack(alignment: .leading, spacing: 2) {
                Text(name)
                    .font(.brand(16, .bold)).foregroundStyle(Brand.ink)
                    .lineLimit(1)
                Text(sub).font(.caption).foregroundStyle(Brand.inkSoft).lineLimit(1)
            }
            Spacer(minLength: 8)
        }
        .padding(.horizontal, inset).frame(minHeight: 56)
        .contentShape(.rect)
    }
}
