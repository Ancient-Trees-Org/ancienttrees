// THE FEED, FROM THE SERVER ONLY (Hidde, 2026-11-26: "dit blijft maar fout
// gaan ... hoe gaan we zorgen dat die feed niet elke keer afhankelijk is van
// zon lange deploy"; the Feed tab, approved the same day: "niet slecht").
//
// Every post comes whole from public.feed() (supabase/feed.sql): the tree's
// name, place, pin and a picture in the public `feed` bucket, written by
// scripts/feed_publish.py right after the reader judge looked. Nothing here
// waits on a deploy or on this phone's catalogue: the catalogue only adds the
// story's first sentence when it already knows the tree. The name and avatar
// only of a public profile, else nil ("A visitor"); the account id only to a
// signed-in caller. Nothing kept on the device (hard rule 11).
import Foundation

public enum FeedPosts {
    public struct Post: Decodable, Identifiable, Hashable {
        let key: String
        let kind: String
        /// Nil on a post that is not checked yet: no tree of ours exists.
        let tree_id: String?
        let tree_name: String
        let place: String
        let url: String
        let latitude: Double?
        let longitude: Double?
        let photo_url: String?
        let photo_w: Int?
        let photo_h: Int?
        let published_at: String
        let author_name: String?
        let author_avatar: String?
        let author_id: String?
        /// LIVE FIRST, THEN CHECKED (Hidde, 2026-11-26, supabase/feed-live.sql):
        /// false on a post a reader shared that the judge has not looked at
        /// yet. Its name is the reader's own, it has no place and no position
        /// (hard rule 10), its link is the share page (/t/?id=), and there is
        /// no tree to save or published photograph to like. When the judge
        /// approves, the same key comes back checked at the same time; a hold
        /// or a reject takes it away. Nil in an older answer means checked.
        let checked: Bool?
        public var id: String { key }

        var isChecked: Bool { checked ?? true }

        /// The shared sighting behind an unchecked post (its key).
        var sharedId: UUID? { isChecked ? nil : UUID(uuidString: key) }

        /// A tree somebody added, against a photograph on one of ours. Only
        /// once checked: before that nobody has said where it stands.
        var isNewTree: Bool { kind == "tree" && isChecked }

        /// The heart is the like on a visitor's photograph (PhotoLikes), keyed
        /// by the post's own key: a sightings uuid for what came through the
        /// app, "tip-<n>" for the website's form, "tree:<id>" for a tree sent
        /// by mail. Every checked post carries one (Hidde, 2026-12-14: "opeens
        /// soms random een boomfoto geen hartje", 51 of 1085 posts had none);
        /// photo_likes takes any key, heart-every-post.sql tells its sender.
        var likeId: String? {
            guard isChecked, !key.isEmpty else { return nil }
            return key.lowercased()
        }

        var photo: URL? { photo_url.flatMap(URL.init(string:)) }

        /// The 400 pixel copy for a tile of the grid, a quarter of the bytes
        /// (Hidde, 2026-12-29: "Pas beide apps aan"; the website's nfvImg).
        /// scripts/feed_publish.py writes it beside every picture in the feed
        /// bucket. A post not checked yet has none and keeps its own file.
        var tilePhoto: URL? {
            guard let u = photo_url, let r = u.range(of: "/object/public/feed/"),
                  !u[r.upperBound...].contains("/") else { return photo }
            return URL(string: u.replacingCharacters(in: r, with: "/object/public/feed/s/"))
        }
    }

    enum Filter: String, CaseIterable {
        case everyone, following, near
        var label: String {
            switch self {
            case .everyone: String(localized: "Everyone", comment: "feed filter: all people")
            case .following: String(localized: "feed-filter.following", defaultValue: "Following", comment: "feed filter: people you follow")
            case .near: String(localized: "Near you", comment: "feed filter: posts near you")
            }
        }
    }

    /// Near you is a day out: within 100 km of where the phone is, the
    /// distance AllTrails' Nearby and komoot's "around you" draw around a
    /// person. The server pages by time only, so the filter reads page after
    /// page until it has something to show (FeedView.more).
    static let nearKm = 100.0

    static let pageSize = 24

    /// WHERE THE GRID BREAKS FOR PEOPLE YOU MAY KNOW (Hidde, 2026-11-26, a
    /// screenshot: "hier zit een raar gat"). A full-width row ends the masonry
    /// above it, so a cut after a fixed six left the shorter column's hole
    /// above the row. The cut goes where the two columns end most nearly
    /// level, between four and eight tiles, placed as the grid places them
    /// (each into the shorter column). `heights` are the tiles' heights.
    static func evenCut(_ heights: [Double], from lo: Int = 4, to hi: Int = 8) -> Int {
        guard heights.count > lo else { return heights.count }
        var cols = [0.0, 0.0]
        var best = (cut: min(6, heights.count), gap: Double.infinity)
        for (i, h) in heights.prefix(hi).enumerated() {
            let c = cols[1] < cols[0] ? 1 : 0
            cols[c] += h
            let n = i + 1
            if n >= lo, abs(cols[0] - cols[1]) < best.gap - 0.5 { best = (n, abs(cols[0] - cols[1])) }
        }
        return best.cut
    }

    /// THE MASONRY IN BLOCKS (2026-12-15): two lazy columns side by side each
    /// guessed their own height and kept correcting the other, and on iOS 26
    /// the Feed sometimes laid itself out for ever under a swipe: a frozen app
    /// (StressWalk, sampled). So the columns are plain stacks, cut into blocks
    /// where both end most nearly level, and only the list of blocks is lazy.
    static func blocks(_ heights: [Double], from lo: Int = 8, to hi: Int = 14) -> [Range<Int>] {
        var out: [Range<Int>] = [], at = 0
        while at < heights.count {
            let left = heights.count - at
            let n = left <= hi ? left : max(1, evenCut(Array(heights[at...]), from: lo, to: hi))
            out.append(at..<(at + n)); at += n
        }
        return out
    }

    /// The posts after `after`, newest first, by the server's keyset paging:
    /// a post that goes live while somebody scrolls never repeats one. Nil
    /// when the server did not answer.
    static func page(after: Post?, n: Int = pageSize, token: String?) async -> [Post]? {
        var body: [String: Any] = ["n": n]
        if let after {
            body["before_at"] = after.published_at
            body["before_key"] = after.key
        }
        let r = Supa.request("/rest/v1/rpc/feed", token: token, body: body)
        guard let (data, resp) = try? await Net.data(for: r),
              let http = resp as? HTTPURLResponse else { return nil }
        // A session the server no longer accepts still gets the public feed
        // (names come without account ids, as signed out), never an empty tab.
        if (http.statusCode == 401 || http.statusCode == 403), token != nil {
            return await page(after: after, n: n, token: nil)
        }
        guard (200..<300).contains(http.statusCode),
              let rows = try? JSONDecoder().decode([Post].self, from: data) else { return nil }
        #if DEBUG
        // THE STORE SCREENSHOTS' NAMES (-demo-names, 2026-11-30): the real
        // posts with made-up names and no faces, because a real person's name
        // has no place in an advert (Hidde, 2026-10-14: "dont show a real
        // name"), the same rule as appstore_shots.py's "-as=Alex".
        if ProcessInfo.processInfo.arguments.contains("-demo-names") {
            let names = ["Sam K.", "Lena V.", "Marco R.", "Aiko T.", "Jonas B.", "Clara M.",
                         "Tom H.", "Inês F.", "Noah D.", "Eva L.", "Luca P.", "Mia S."]
            return rows.enumerated().map { i, p in
                Post(key: p.key, kind: p.kind, tree_id: p.tree_id, tree_name: p.tree_name,
                     place: p.place, url: p.url, latitude: p.latitude, longitude: p.longitude,
                     photo_url: p.photo_url, photo_w: p.photo_w, photo_h: p.photo_h,
                     published_at: p.published_at, author_name: names[i % names.count],
                     author_avatar: nil, author_id: nil, checked: p.checked)
            }
        }
        #endif
        return rows
    }

    /// Whose post this is, asked again as a signed-in caller after the sign-in
    /// a tap on the name asked for: the post before it is the cursor that
    /// returns exactly this one.
    static func author(of post: Post, after prev: Post?, token: String?) async -> String? {
        await page(after: prev, n: 1, token: token)?.first { $0.key == post.key }?.author_id
    }

    /// "added a new tree", "photographed a tree", or "just shared a tree"
    /// before the check (no claim yet that it is new or which tree it is).
    static func deed(_ p: Post) -> String {
        if !p.isChecked { return String(localized: "just shared a tree", comment: "feed post, after the person's name") }
        return p.isNewTree ? String(localized: "added a new tree", comment: "feed post, after the person's name") : String(localized: "photographed a tree", comment: "feed post, after the person's name")
    }

    /// The story's first sentence, for the two lines under the name. Cut at the
    /// first full stop that ends a sentence (followed by a space and a
    /// capital, or a quote), so "St. Peter" and "c. 1650" do not cut it short.
    static func firstSentence(_ story: String) -> String {
        let s = story.trimmingCharacters(in: .whitespacesAndNewlines)
        let chars = Array(s)
        var i = 0
        while i < chars.count {
            let c = chars[i]
            if c == "." || c == "!" || c == "?" {
                var j = i + 1
                while j < chars.count, chars[j] == "\"" || chars[j] == "”" || chars[j] == "’" { j += 1 }
                if j >= chars.count { return s }
                if chars[j] == " ", j + 1 < chars.count {
                    let next = chars[j + 1]
                    let prevWord = String(chars[..<i]).split(separator: " ").last.map(String.init) ?? ""
                    let abbreviation = prevWord.count <= 2 && prevWord.first?.isUppercase == true
                        || ["c", "ca", "St", "Mt", "Dr", "Mr", "Mrs", "approx"].contains(prevWord)
                    if (next.isUppercase || next == "\"" || next == "“") && !abbreviation {
                        return String(chars[...min(j - 1, chars.count - 1)])
                    }
                }
            }
            i += 1
        }
        return s
    }

    /// Kilometres between two points (haversine), for Near you.
    static func km(_ lat1: Double, _ lng1: Double, _ lat2: Double, _ lng2: Double) -> Double {
        let r = 6371.0
        let dLat = (lat2 - lat1) * .pi / 180, dLng = (lng2 - lng1) * .pi / 180
        let a = sin(dLat / 2) * sin(dLat / 2)
            + cos(lat1 * .pi / 180) * cos(lat2 * .pi / 180) * sin(dLng / 2) * sin(dLng / 2)
        return 2 * r * asin(min(1, sqrt(a)))
    }

    /// Posts read without a session: a named post with no account id. The
    /// server gives the id only to a signed-in caller, so a list loaded while
    /// the session could not be refreshed (or before it was there) holds no
    /// ids, and Following matched none of it for as long as the app stayed
    /// open (Hidde, 2026-12-08: he follows ten people who all posted, and
    /// Following said "Nobody you follow has added anything yet."). Following
    /// reads the list again when this is true.
    static func readSignedOut(_ posts: [Post]) -> Bool {
        posts.contains { $0.author_name != nil && $0.author_id == nil }
    }

    /// Whether a post passes the filter.
    static func passes(_ p: Post, _ f: Filter, following: Set<String>,
                       origin: (lat: Double, lng: Double)?) -> Bool {
        switch f {
        case .everyone: return true
        case .following:
            guard let a = p.author_id?.lowercased() else { return false }
            return following.contains(a)
        case .near:
            guard let o = origin, let lat = p.latitude, let lng = p.longitude else { return false }
            return km(o.lat, o.lng, lat, lng) <= nearKm
        }
    }

    /// A tree the server has and this phone's catalogue does not yet (the
    /// judge put it live after the last deploy): its page from the post
    /// itself, the name, place, picture and pin. The full page comes with the
    /// next catalogue.
    static func stub(_ p: Post) -> Tree {
        let treeId = p.tree_id ?? "shared:" + p.key
        let slug = p.url.split(separator: "/").first.map(String.init) ?? ""
        let photo = p.photo_url.map {
            Photo(url: $0, license: nil, attribution: nil, width: p.photo_w, height: p.photo_h,
                  thumbRaw: $0, heroRaw: $0, creditRequiredRaw: false, attributionShort: nil,
                  creditLine: nil, creditURL: nil, frameRaw: nil, takenMonth: nil, season: nil,
                  sighting: nil, by: nil)
        }
        return Tree(id: treeId, name: p.tree_name, species: "", age: nil, ageMin: nil, ageMax: nil,
                    lat: p.latitude ?? 0, lng: p.longitude ?? 0,
                    city: p.place, citySlug: slug, country: "", neighbourhoodRaw: nil,
                    access: "", paidEntryRaw: nil, transportRaw: nil, story: "",
                    recogniseRaw: nil, url: p.url, precision: .approximate, photo: photo,
                    bestTime: nil, peak: nil)
    }
}
