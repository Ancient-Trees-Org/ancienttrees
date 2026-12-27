// A web address of ours, turned into a screen.
//
// Convention: Universal Links the way AllTrails and Google Maps use them. A
// link to a trail or a place opens the app when it is installed and the page
// when it is not, and the same link is shared either way. The association file
// on the website (site/public/.well-known/apple-app-site-association) says
// which paths iOS hands to the app; scripts/qa.py refuses a route on the site
// that is neither claimed there nor excluded, so a new page type has to decide.
//
// Hidde, 2026-10-02: "I have the app but whenever clicking it opens the website
// but it should prefer app open if there." Until then the file claimed only
// /t, /auth and /open, so every tree and city link went to Safari by design.
//
// PURE on purpose: the parser takes closures for what the catalogue knows, so
// AncientTreesTests/WebLinkTests.swift can prove every path shape without a
// catalogue, and ContentView passes the live one.
import Foundation

public enum WebLink {
    public enum Target: Equatable {
        case route(Route)
        /// /explore: the map tab itself, which is not a Route.
        case map
        /// "Add a tree" in the weekly mail: the add button's own sheet.
        case add
        /// "Tell us" in the weekly mail: the Plus question.
        case plus
        /// The home page, an unknown path, or a page the app has no screen for.
        case none
    }

    public struct Lookup {
        /// "/paris/turkey-oak-of-square-rene-le-gall" -> "par_033"
        public var treeId: (String) -> String?
        public var isCity: (String) -> Bool
        /// A country page slug -> the country's name as the feed spells it.
        public var countryName: (String) -> String?
        /// A species page slug -> the common name Route.species expects.
        public var speciesName: (String) -> String?

        public init(treeId: @escaping (String) -> String?, isCity: @escaping (String) -> Bool,
                    countryName: @escaping (String) -> String?, speciesName: @escaping (String) -> String?) {
            self.treeId = treeId; self.isCity = isCity
            self.countryName = countryName; self.speciesName = speciesName
        }

        public static let empty = Lookup(treeId: { _ in nil }, isCity: { _ in false },
                                         countryName: { _ in nil }, speciesName: { _ in nil })

        public init(catalogue cat: Catalogue?) {
            guard let cat else { self = .empty; return }
            self.init(
                treeId: { path in
                    let parts = path.split(separator: "/").map(String.init)
                    guard let city = parts.first else { return nil }
                    let trees = cat.trees(inCity: city)
                    if let id = trees.first(where: { $0.url == path })?.id { return id }
                    // A tree without a web page any more (the Google cut,
                    // 2026-12-24) has another url in the feed; a link shared
                    // before then still names it.
                    guard parts.count >= 2 else { return nil }
                    return trees.first(where: { WebLink.slugify($0.name) == parts[1] })?.id
                },
                isCity: { !cat.trees(inCity: $0).isEmpty },
                countryName: { slug in cat.countriesWithTrees.keys.first(where: { WebLink.slugify($0) == slug }) },
                speciesName: { slug in cat.speciesNames.first(where: { WebLink.slugify($0) == slug }) })
        }
    }

    /// THE HEART IN THE WEEKLY MAIL (Hidde, 2026-12-17: "het liken van een foto
    /// vanaf de mail werkt niet"): its link is the tree's page with
    /// ?like=<photo id>, and the tap in the mail was the heart. Only beside a
    /// tree page, and only an id, as the website's fromMail reads it.
    public static func like(_ comps: URLComponents) -> String? {
        guard let v = comps.queryItems?.first(where: { $0.name == "like" })?.value,
              let id = UUID(uuidString: v) else { return nil }
        return id.uuidString.lowercased()
    }

    /// WHICH WEEKLY MAIL, AND WHICH PART OF IT, opened the app (Hidde,
    /// 2026-12-20, "Ja, bouw het"): the mail's links carry the issue's day and
    /// the part tapped, never who. Nil for any other link. The website counts
    /// the same as mail_arrived (Base.astro), Android the same as here.
    public static func mail(_ comps: URLComponents) -> [String: String]? {
        func q(_ n: String) -> String { comps.queryItems?.first(where: { $0.name == n })?.value ?? "" }
        let issue = q("utm_campaign"), spot = q("utm_content")
        guard q("utm_source") == "weekly",
              issue.range(of: "^[0-9]{4}-[0-9]{2}-[0-9]{2}$", options: .regularExpression) != nil,
              spot.range(of: "^[a-z-]{1,20}$", options: .regularExpression) != nil else { return nil }
        return ["issue": issue, "spot": spot]
    }

    /// The seven translated sites live under a prefix; the screens are the same.
    public static let languages: Set<String> = ["de", "es", "fr", "it", "nl", "pt", "ja"]

    public static func parse(_ comps: URLComponents, lookup: Lookup) -> Target {
        var parts = comps.path.split(separator: "/").map(String.init).filter { !$0.isEmpty }
        // A shared sighting, the first link this app ever claimed (2026-09-03).
        if parts.first == "t" {
            guard let idStr = comps.queryItems?.first(where: { $0.name == "id" })?.value,
                  let id = UUID(uuidString: idStr) else { return .none }
            return .route(.shared(id))
        }
        // Somebody's profile, /profile?u=<id>: what Share your profile
        // sends (2026-10-28). The app asks the server who may be seen.
        if parts == ["profile"] {
            guard let u = comps.queryItems?.first(where: { $0.name == "u" })?.value,
                  UUID(uuidString: u) != nil else { return .none }
            return .route(.person(u.lowercased()))
        }
        if let first = parts.first, languages.contains(first) { parts.removeFirst() }
        guard let first = parts.first else { return .none }
        // THE WEEKLY MAIL'S TWO BUTTONS (Hidde, 2026-12-27: "brengt me niet naar
        // de app maar naar de website"). Only the mail's own links: /contribute
        // is also the copyright form, and /feed a page the app leaves to the web.
        let asked = { (n: String) in comps.queryItems?.first(where: { $0.name == n })?.value }
        if parts == ["contribute"], asked("utm_source") == "weekly", asked("utm_content") == "add" { return .add }
        if parts == ["feed"], asked("plus") == "mail" { return .plus }
        // The feed's address of a tree without a page: the map, or its city's
        // map, with its card (Android the same).
        if let f = comps.fragment, f.hasPrefix("tree="), f.count > 5, first == "explore" || lookup.isCity(first) {
            return .route(.tree(String(f.dropFirst(5))))
        }
        switch first {
        case "explore":
            return .map
        case "species":
            guard parts.count == 2, let name = lookup.speciesName(parts[1]) else { return .none }
            return .route(.species(name))
        case "collections":
            guard parts.count == 2 else { return .none }
            return .route(.collection(parts[1]))
        default:
            break
        }
        // /<city>/<tree>, and /<city>/<question page> falls back to the city.
        if parts.count >= 2, let id = lookup.treeId("/" + parts[0] + "/" + parts[1]) {
            return .route(.tree(id))
        }
        if lookup.isCity(first) { return .route(.city(first)) }
        if let name = lookup.countryName(first) { return .route(.country(name)) }
        return .none
    }

    /// The website's slug rules (site/src/lib/slug.ts): lower case, apostrophes
    /// dropped, a leading "the " dropped, accents folded away, anything that is
    /// not a letter or digit becomes one hyphen.
    public static func slugify(_ name: String) -> String {
        var s = name.lowercased().replacingOccurrences(of: "'", with: "").replacingOccurrences(of: "\u{2019}", with: "")
        if s.hasPrefix("the ") { s = String(s.dropFirst(4)) }
        s = s.folding(options: [.diacriticInsensitive, .widthInsensitive], locale: nil)
        var out = ""
        var hyphen = false
        for ch in s.unicodeScalars {
            if (ch.value >= 97 && ch.value <= 122) || (ch.value >= 48 && ch.value <= 57) {
                out.unicodeScalars.append(ch); hyphen = false
            } else if ch.value < 128 {
                if !hyphen && !out.isEmpty { out.append("-"); hyphen = true }
            }
        }
        while out.hasSuffix("-") { out.removeLast() }
        return out
    }

    /// The website's address for a path on it ("lisbon", "lisbon/walks"),
    /// never a crash: a slug carrying a character a URL cannot hold is
    /// escaped, and if even that fails the home page is what gets shared.
    public static let home = URL(string: "https://ancienttrees.app/")!
    public static func site(_ path: String) -> URL {
        var c = URLComponents()
        c.scheme = "https"
        c.host = "ancienttrees.app"
        c.path = "/" + path
        return c.url ?? home
    }
}
