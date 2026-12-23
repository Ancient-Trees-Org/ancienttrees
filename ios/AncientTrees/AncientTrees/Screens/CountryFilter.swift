// Convention: Apple Mail (the filter button fills when on and says what it filters by), and Baymard
// (a filter list opens in its own layer); CONVENTIONS.md "A filter behind an icon, and one badge on a profile".
// The countries under Collected and Want to visit, behind one icon at the end
// of the tabs (Hidde, 2026-12-23: "dat de landen selectie niet altijd open
// staat maakt het ook wat rustiger"). It was a row of chips that always stood
// open. The icon opens a list; with a country chosen the icon is filled and
// the country's name stands beside it, in ink, never green ("ik zal het
// misschien gewoon zwart houden"). Your own profile and everybody else's.

import SwiftUI

struct CountryFilter: View {
    /// Most trees first. One country is nothing to choose, so nothing is drawn.
    let countries: [(name: String, count: Int)]
    let total: Int
    @Binding var country: String?
    @State private var choosing = false

    var body: some View {
        if countries.count > 1 {
            HStack(spacing: 6) {
                if let country {
                    Text(Self.shown(country)).font(.system(size: 14, weight: .semibold))
                        .lineLimit(1).truncationMode(.tail)
                }
                Image(systemName: country == nil ? "line.3.horizontal.decrease" : "line.3.horizontal.decrease.circle.fill")
                    .font(.system(size: country == nil ? 18 : 22, weight: .semibold))
            }
            .foregroundStyle(Brand.ink)
            .frame(minWidth: 44, minHeight: 44, alignment: .trailing)
            // A tap, not a Button: on your own page the tabs sit in the sheet a thumb raises.
            .sheetTap { choosing = true }
            .accessibilityLabel(country.map { "\(String(localized: "Country")), \(Self.shown($0))" } ?? String(localized: "Country"))
            .accessibilityIdentifier("country-filter")
            .sheet(isPresented: $choosing) {
                BrandSheet(title: String(localized: "Country"), buttons: [], extra: {
                    VStack(spacing: 0) {
                        row(nil, String(localized: "All countries"), total)
                        ForEach(countries, id: \.name) { c in
                            Divider()
                            row(c.name, Self.shown(c.name), c.count)
                        }
                    }
                })
            }
        }
    }

    private func row(_ name: String?, _ label: String, _ count: Int) -> some View {
        Button { country = name; choosing = false } label: {
            HStack(spacing: 12) {
                if let name { CountryFlag(code: PinStart.code(country: name), size: 28).accessibilityHidden(true) } else {
                    Image(systemName: "globe").font(.system(size: 22)).foregroundStyle(Brand.ink).frame(width: 28, height: 28)
                }
                Text(label).font(.body.weight(country == name ? .semibold : .regular)).foregroundStyle(Brand.ink)
                Spacer(minLength: 8)
                Text(count, format: .number).font(.subheadline).foregroundStyle(Brand.inkSoft)
                Image(systemName: "checkmark").font(.system(size: 15, weight: .semibold)).foregroundStyle(Brand.ink)
                    .opacity(country == name ? 1 : 0)
            }
            .frame(minHeight: 52).contentShape(.rect)
        }
        .buttonStyle(.plain)
        .accessibilityAddTraits(country == name ? [.isSelected] : [])
        .accessibilityIdentifier("country-\(name ?? "all")")
    }

    /// The country in the phone's language.
    static func shown(_ name: String) -> String {
        PinStart.code(country: name).flatMap { Locale.current.localizedString(forRegionCode: $0) } ?? name
    }

    static func counted(_ names: [String]) -> [(name: String, count: Int)] {
        Dictionary(names.map { ($0, 1) }, uniquingKeysWith: +).map { (name: $0.key, count: $0.value) }
            .sorted { $0.count != $1.count ? $0.count > $1.count : $0.name < $1.name }
    }
}
