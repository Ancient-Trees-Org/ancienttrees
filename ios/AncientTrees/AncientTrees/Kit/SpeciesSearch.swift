// One species search for every screen that asks for a kind of tree.
//
// Hidde, 2026-10-31: "when adding a tree I often dont know the english name -
// some people might even prefer latin names can we make the specie database
// smarter and easier to search through on every occasion in the app possible".
//
// Three screens had each written their own filter (the map's species filter,
// the chooser for naming your own tree, map search), all answering to our
// English name and the Latin and nothing else. Somebody at a hornbeam who
// thinks "haagbeuk" found no row and typed a name of their own, which splits a
// species the way hard rule 9 exists to prevent.
//
// The names travel as data: `names` on /api/species.json, built by
// scripts/species_names.py from our own translations and Wikidata, and read by
// the website's search from the same file. This file only matches.
//
// Convention: iNaturalist's taxon autocomplete, which answers to the
// scientific name and every common name and returns `matched_term`, the name
// that matched, so the row can say why it answered (CONVENTIONS.md,
// "Searching a species by any of its names").
import Foundation

/// One row of the feed's species dictionary.
public struct SpeciesNameRow: Codable, Hashable, Sendable {
    /// Our common name, the one every screen prints (hard rule 9).
    public let c: String
    /// The Latin.
    public let l: String
    /// Every other name, in any of our languages. Search only.
    public let a: [String]?
    /// false: a species we have met in a lead and do not map yet.
    public let m: Bool?
    /// true: a genus, offered as "Oak (Quercus sp.)".
    public let g: Bool?
    /// The one name a screen in that language prints instead of `c`
    /// (language code to name). See SpeciesShown.
    public var s: [String: String]? = nil

    public var isMapped: Bool { m != false && g != true }
    public var isGenus: Bool { g == true }

    /// What a reader's tree is called when they pick this row: the common
    /// name with the Latin, so it groups with the trees that carry it.
    public var species: String {
        isGenus ? "\(c) (\(l) sp.)" : "\(c) (\(l))"
    }
}

/// The name a screen prints for one of our species, in the app's language.
///
/// Hidde, 2026-12-14, after a Dutch Play review ("De vertalingen kunnen
/// beter"): the story arrived in Dutch, but the species above it said
/// "Pedunculate Oak", and the chooser found "zomereik" and then printed the
/// English. Google Maps and AllTrails print a place's kind in the reader's
/// language; so do we, from `s` on /api/species.json (scripts/species_names.py:
/// our own translations first, then the Wikipedia title in that language).
///
/// DISPLAY ONLY. Every key, group, filter and saved value stays our English
/// common name, so a species keeps one name (hard rule 9) and a Dutch phone
/// and an English one file the same tree the same way. A species without a
/// name in the language prints the Latin, right in every language, as the
/// website (tree-lang.ts speciesMap) and Android do (2026-12-28).
public enum SpeciesShown {
    // Behind a lock: a catalogue is built off the main thread while screens
    // read, and a dictionary swapped under a reader is a crash.
    private static let lock = NSLock()
    nonisolated(unsafe) private static var stored: [String: String] = [:]
    private static var names: [String: String] {
        get { lock.lock(); defer { lock.unlock() }; return stored }
        set { lock.lock(); stored = newValue; lock.unlock() }
    }

    /// The app's own language, the one its screens are in.
    static var language: String {
        let code = Bundle.main.preferredLocalizations.first ?? "en"
        return String(code.prefix(2))
    }

    /// Called once per catalogue. A species row wins over a genus of the
    /// same English name (Castanea is also "Sweet Chestnut").
    static func load(_ rows: [SpeciesNameRow], language: String = SpeciesShown.language) {
        var out: [String: String] = [:]
        if language != "en" {
            // A few species are on file twice, once under their Latin; only
            // that row may hold the name.
            var underLatin: [String: String] = [:]
            for r in rows { if let n = r.s?[language] { underLatin[r.c] = n } }
            for genus in [true, false] {
                for r in rows where r.isGenus == genus && !r.l.isEmpty {
                    let latin = bareLatin(r.l)
                    out[r.c] = underLatin[latin] ?? latin
                }
            }
            for r in rows where r.isGenus { if let n = r.s?[language] { out[r.c] = n } }
            for r in rows where !r.isGenus { if let n = r.s?[language] { out[r.c] = n } }
        }
        names = out
    }

    /// Our English common name in, the printed name out.
    public static func name(_ common: String) -> String { names[common] ?? common }

    /// "Pedunculate Oak (Quercus robur)" in, "Zomereik (Quercus robur)" out.
    public static func species(_ value: String) -> String {
        guard let open = value.firstIndex(of: "(") else { return name(value) }
        let shown = name(value[..<open].trimmingCharacters(in: .whitespaces))
        // The Latin stood in for a missing name: once is enough.
        let inside = value[value.index(after: open)...].prefix { $0 != ")" }
        if shown == bareLatin(String(inside)) { return shown }
        return shown + " " + value[open...]
    }

    /// "Ficus sp." in, "Ficus" out.
    private static func bareLatin(_ latin: String) -> String {
        latin.replacingOccurrences(of: #"\s+spp?\.$"#, with: "", options: .regularExpression)
            .trimmingCharacters(in: .whitespaces)
    }
}

/// A place in the app's language: Copenhagen in, Kopenhagen out on a Dutch phone
/// (Hidde, 2026-12-28, "Ja, bouwen"; Airbnb and AllTrails, CONVENTIONS.md "A
/// place's name in the reader's language"). The feed carries the names on its city
/// facets (browse.json `names`, data/place-names.json). Printed only: the English
/// name stays the key that is grouped by, stored and sent, so a row from the
/// server (a post's place, an ambassador's) is looked up by it too. No name in the
/// language, or a snapshot from before the field, prints the English one.
public enum PlaceShown {
    private static let lock = NSLock()
    nonisolated(unsafe) private static var stored: [String: String] = [:]

    /// Called once per catalogue.
    static func load(_ cities: [BrowseFacet], language: String = SpeciesShown.language) {
        var out: [String: String] = [:]
        if language != "en" {
            for c in cities { if let n = c.names?[language], !n.isEmpty { out[c.name] = n } }
        }
        lock.lock(); stored = out; lock.unlock()
    }

    /// Our English place name in, the printed name out.
    public static func name(_ english: String) -> String {
        lock.lock(); defer { lock.unlock() }
        return stored[english] ?? english
    }

    /// "Denmark" in, "Denemarken" out: the phone's own list of countries.
    static func country(_ english: String, in language: String = SpeciesShown.language) -> String {
        guard language != "en", let code = PinStart.code(country: english) else { return english }
        return Locale(identifier: language).localizedString(forRegionCode: code) ?? english
    }
}

extension Tree {
    /// The place as a screen prints it (PlaceShown). Never a key: group, store
    /// and send `city`.
    public var shownCity: String { PlaceShown.name(city) }
    var shownCountry: String { PlaceShown.country(country) }

    /// The species as a screen prints it (SpeciesShown). Never a key: group,
    /// filter and save by `commonName`.
    public var shownCommonName: String { SpeciesShown.name(commonName) }

    /// The title in the app's language where we have one ("De eik van Baarn"),
    /// else as written. Never a key: search, share links and sorting by id stay on `name`.
    public var shownName: String { shownName(in: SpeciesShown.language) }

    public func shownName(in language: String) -> String {
        guard language != "en", let t = titles?[language], !t.isEmpty else { return name }
        return t
    }

    /// A feed post's title: the server sends the English one, our catalogue may
    /// hold the reader's own. A tree newer than the catalogue keeps the sent one.
    static func postTitle(_ sent: String, known: Tree?, language: String = SpeciesShown.language) -> String {
        guard language != "en", let t = known?.titles?[language], !t.isEmpty else { return sent }
        return t
    }

    /// The card's age in the app's language: the feed's age_short is English
    /// ("120 years"), and a Dutch list read "Hollandse iep · 120 years"
    /// (2026-12-14). The words are the website's own (i18n.ts ageYears).
    public var shownAgeShort: String? { Tree.ageInLanguage(ageShort, SpeciesShown.language) }

    public static func ageInLanguage(_ short: String?, _ language: String) -> String? {
        guard let s = short, language != "en", s.hasSuffix(" years") else { return short }
        let n = String(s.dropLast(6))
        switch language {
        case "es": return "\(n) años"
        case "it": return "\(n) anni"
        case "nl": return "\(n) jaar"
        case "de": return "\(n) Jahre"
        case "pt": return "\(n) anos"
        case "fr": return "\(n) ans"
        case "ja": return "\(n)年"
        case "ko": return "\(n)년"
        default: return s
        }
    }
}

/// Why a species answered a query, best first.
public enum SpeciesHit: Equatable, Sendable, Comparable {
    case name
    case latin
    /// Another name of it, which the row shows so the answer makes sense.
    case other(String)
    /// One letter off, which on a phone keyboard is most typing.
    case nearly

    private var rank: Int {
        switch self {
        case .name: 0
        case .latin: 1
        case .other: 2
        case .nearly: 3
        }
    }
    public static func < (a: SpeciesHit, b: SpeciesHit) -> Bool { a.rank < b.rank }

    /// The name to print under the row, when it is not the one on top.
    public var via: String? {
        if case .other(let n) = self { return n }
        return nil
    }
}

public enum SpeciesSearch {
    /// Lower case, accents off, so "chene" finds Chêne and "fachen" Fächer.
    public static func fold(_ s: String) -> String {
        s.folding(options: [.caseInsensitive, .diacriticInsensitive], locale: nil)
            .trimmingCharacters(in: .whitespaces)
    }

    private static func words(_ folded: String) -> [Substring] {
        folded.split(whereSeparator: { $0 == " " || $0 == "-" || $0 == "(" || $0 == "'" })
    }

    /// Does the query start the name, or any word inside it? "oak" finds Holm
    /// Oak, "robur" Quercus robur, "eiche" Stiel-Eiche.
    public static func startsAWord(_ name: String, _ q: String) -> Bool {
        let n = fold(name)
        return n.hasPrefix(q) || words(n).contains { $0.hasPrefix(q) }
    }

    /// The query one letter off the start of a word: a swap, a slip, a
    /// missing or extra letter. Five letters at least, because below that one
    /// letter off matches half the list.
    public static func nearlyStartsAWord(_ name: String, _ q: String) -> Bool {
        guard q.count >= 5 else { return false }
        let qa = Array(q)
        return words(fold(name)).contains { w in
            let wa = Array(w)
            for len in [qa.count - 1, qa.count, qa.count + 1] where len > 0 && len <= wa.count {
                if editDistance(qa, Array(wa[0..<len]), limit: 1) <= 1 { return true }
            }
            return false
        }
    }

    private static func editDistance(_ a: [Character], _ b: [Character], limit: Int) -> Int {
        if abs(a.count - b.count) > limit { return limit + 1 }
        if a.isEmpty || b.isEmpty { return max(a.count, b.count) }
        var prev = Array(0...b.count)
        for i in 1...a.count {
            var cur = [i] + Array(repeating: 0, count: b.count)
            for j in 1...b.count {
                cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] == b[j - 1] ? 0 : 1))
            }
            prev = cur
        }
        return prev[b.count]
    }

    /// How a species answers a folded query, or nil.
    public static func hit(common: String, latin: String?, other: [String], _ q: String) -> SpeciesHit? {
        guard !q.isEmpty else { return .name }
        if startsAWord(common, q) { return .name }
        // The name the row prints is a name hit too: "zomereik" on a Dutch
        // phone answers to Zomereik, with no "via" line repeating it.
        let shown = SpeciesShown.name(common)
        if shown != common, startsAWord(shown, q) { return .name }
        if let latin, startsAWord(latin, q) { return .latin }
        if let n = other.first(where: { startsAWord($0, q) }) { return .other(n) }
        if nearlyStartsAWord(common, q) { return .nearly }
        if let latin, nearlyStartsAWord(latin, q) { return .nearly }
        if let n = other.first(where: { nearlyStartsAWord($0, q) }) { return .other(n) }
        return nil
    }
}

extension Catalogue {
    /// Our species, the ones with most trees first, name breaking ties. Map
    /// search hands this to filterSpecies, whose ties keep this order: before,
    /// it handed the alphabet, so "oak" showed Adriatic Oak (2 trees) and
    /// Aleppo Oak (4) in Top results and never Pedunculate Oak (426) (release
    /// walk, 2026-11-25). Google Maps and AllTrails put the biggest match first.
    public func speciesByTreeCount() -> [String] {
        let count = Dictionary(uniqueKeysWithValues: speciesNames.map { ($0, trees(ofSpecies: $0).count) })
        return speciesNames.sorted { (count[$0] ?? 0, $1) > (count[$1] ?? 0, $0) }
    }

    /// How one of our species answers what somebody typed, or nil.
    public func speciesHit(_ common: String, query: String) -> SpeciesHit? {
        SpeciesSearch.hit(common: common, latin: scientificName(of: common),
                          other: otherNames(of: common), SpeciesSearch.fold(query))
    }

    /// Our species that answer the query, best match first; ties keep the
    /// order they came in, which is each screen's own (around you, then most).
    public func filterSpecies(_ commons: [String], query: String) -> [(name: String, hit: SpeciesHit)] {
        let q = SpeciesSearch.fold(query)
        let hits = commons.enumerated().compactMap { i, c -> (Int, String, SpeciesHit)? in
            guard let h = SpeciesSearch.hit(common: c, latin: scientificName(of: c),
                                            other: otherNames(of: c), q) else { return nil }
            return (i, c, h)
        }
        return hits.sorted { $0.2 == $1.2 ? $0.0 < $1.0 : $0.2 < $1.2 }.map { ($0.1, $0.2) }
    }

    /// Species and genera we do not map, for somebody naming their own tree.
    /// Only once something is typed: a list of 500 strangers is no help.
    public func unmappedSpecies(matching query: String, limit: Int = 8) -> [(row: SpeciesNameRow, hit: SpeciesHit)] {
        let q = SpeciesSearch.fold(query)
        guard q.count >= 2 else { return [] }
        let hits = speciesDirectory.enumerated().compactMap { i, r -> (Int, SpeciesNameRow, SpeciesHit)? in
            // A genus we already map ("Oak (Quercus sp.)") is a row above.
            guard !r.isMapped, trees(ofSpecies: r.c).isEmpty,
                  let h = SpeciesSearch.hit(common: r.c, latin: r.l, other: r.a ?? [], q) else { return nil }
            return (i, r, h)
        }
        // A genus first when it is what was typed ("eik" is Oak, not one oak).
        return hits.sorted {
            if $0.2 != $1.2 { return $0.2 < $1.2 }
            if $0.1.isGenus != $1.1.isGenus { return $0.1.isGenus }
            return $0.0 < $1.0
        }.prefix(limit).map { ($0.1, $0.2) }
    }
}
