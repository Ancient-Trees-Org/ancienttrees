import XCTest
@testable import AncientTrees

/// The Feed tab's posts from public.feed() (Kit/FeedPosts.swift). Since
/// 2026-11-26 the server also hands posts a reader shared before the judge
/// looked (checked = false, supabase/feed-live.sql): no tree id, no place, no
/// position, the share page as link. One such row in a page must never stop
/// the page from decoding, and it must never show a place, a save or a heart.
final class FeedPostsTests: XCTestCase {

    private let page = """
    [
     {"key":"a4d1c500-1664-48c1-bc8e-7d9d6ee2ad3f","kind":"photo","tree_id":"bhm_001",
      "tree_name":"The Preston Twin","place":"Brighton","url":"/brighton/preston-twin",
      "latitude":50.84,"longitude":-0.15,"photo_url":"https://x/feed/a.jpg","photo_w":800,"photo_h":1067,
      "published_at":"2026-11-26T09:19:14.045353+00:00","author_name":"Milo S.","author_avatar":null,
      "author_id":null,"checked":true},
     {"key":"af38a0d5-0114-4c0e-8b25-336a957b89a8","kind":"tree","tree_id":null,
      "tree_name":"American Sycamore","place":"","url":"/t/?id=af38a0d5-0114-4c0e-8b25-336a957b89a8",
      "latitude":null,"longitude":null,"photo_url":"https://x/shared-sightings/b.jpg","photo_w":null,"photo_h":null,
      "published_at":"2026-11-25T15:06:55.864564+00:00","author_name":"Leafy Linden 4134","author_avatar":null,
      "author_id":null,"checked":false},
     {"key":"tree:ulv_002","kind":"tree","tree_id":"ulv_002","tree_name":"The Conishead Priory Douglas Fir",
      "place":"Ulverston","url":"/ulverston/conishead-priory-douglas-fir","latitude":54.17,"longitude":-3.07,
      "photo_url":"https://x/feed/c.jpg","photo_w":800,"photo_h":1419,
      "published_at":"2026-11-26T08:46:00Z","author_name":null,"author_avatar":null,"author_id":null}
    ]
    """

    private func posts() throws -> [FeedPosts.Post] {
        try JSONDecoder().decode([FeedPosts.Post].self, from: Data(page.utf8))
    }

    func testAPageWithAnUncheckedPostDecodes() throws {
        XCTAssertEqual(try posts().count, 3)
    }

    /// The grid takes the 400 pixel copy, one by one the full one; a picture
    /// outside the feed bucket has no copy (2026-12-29).
    func testAGridTileTakesTheSmallCopy() throws {
        let host = "https://x/storage/v1/object/public/"
        func tile(_ path: String) throws -> [URL?] {
            let json = page.replacingOccurrences(of: "https://x/feed/a.jpg", with: host + path)
            let p = try JSONDecoder().decode([FeedPosts.Post].self, from: Data(json.utf8))[0]
            return [p.tilePhoto, p.photo]
        }
        XCTAssertEqual(try tile("feed/a-x1.jpg"), [URL(string: host + "feed/s/a-x1.jpg"), URL(string: host + "feed/a-x1.jpg")])
        XCTAssertEqual(try tile("shared-sightings/u/b.jpg"), Array(repeating: URL(string: host + "shared-sightings/u/b.jpg"), count: 2))
    }

    func testACheckedPhotoKeepsEverything() throws {
        let p = try posts()[0]
        XCTAssertTrue(p.isChecked)
        XCTAssertEqual(p.likeId, "a4d1c500-1664-48c1-bc8e-7d9d6ee2ad3f")
        XCTAssertNil(p.sharedId)
        XCTAssertEqual(FeedPosts.deed(p), "photographed a tree")
    }

    func testAnUncheckedPostShowsNoPlaceNoHeartAndOpensTheSharePage() throws {
        let p = try posts()[1]
        XCTAssertFalse(p.isChecked)
        XCTAssertFalse(p.isNewTree, "no First find before the judge looked")
        XCTAssertNil(p.likeId, "no heart on a photograph that is not published")
        XCTAssertEqual(p.sharedId, UUID(uuidString: "af38a0d5-0114-4c0e-8b25-336a957b89a8"))
        XCTAssertEqual(FeedPosts.deed(p), "just shared a tree")
        XCTAssertFalse(FeedPosts.passes(p, .near, following: [], origin: (lat: 52.0, lng: 5.0)),
                       "no position, so never near anybody")
    }

    func testAnOlderAnswerWithoutTheColumnCountsAsChecked() throws {
        let p = try posts()[2]
        XCTAssertNil(p.checked)
        XCTAssertTrue(p.isChecked)
        XCTAssertTrue(p.isNewTree)
        // Hidde, 2026-12-14: a tree sent by form or mail carries a heart too.
        XCTAssertEqual(p.likeId, "tree:ulv_002", "every checked post carries a heart")
    }

    /// Andrea's Varese trees, 2026-11-26: a reader's own new tree, checked,
    /// keyed by its sightings uuid, carries a heart like any photo post.
    func testAReadersOwnNewTreeCarriesAHeart() throws {
        let one = """
        [{"key":"5B0E2C1A-7D7E-4F7A-9C1E-2D3B4A5C6D7E","kind":"tree","tree_id":"vrs_009",
          "tree_name":"The Picnic-Table Cedars","place":"Varese","url":"/varese/picnic-table-cedars",
          "latitude":45.8,"longitude":8.8,"photo_url":"https://x/feed/d.jpg","photo_w":800,"photo_h":600,
          "published_at":"2026-11-26T08:00:00Z","author_name":"Andrea C.","author_avatar":null,
          "author_id":null,"checked":true}]
        """
        let p = try JSONDecoder().decode([FeedPosts.Post].self, from: Data(one.utf8))[0]
        XCTAssertTrue(p.isNewTree)
        XCTAssertEqual(p.likeId, "5b0e2c1a-7d7e-4f7a-9c1e-2d3b4a5c6d7e")
    }

    /// The grid breaks where both columns end level (Hidde, 2026-11-26: "hier
    /// zit een raar gat"), never after a fixed six.
    func testTheGridBreaksWhereTheColumnsAreLevel() {
        // Six tiles: after six the columns differ by 300, after four by 0.
        let h: [Double] = [400, 400, 300, 300, 200, 500, 300, 300]
        XCTAssertEqual(FeedPosts.evenCut(h), 4)
        XCTAssertEqual(FeedPosts.evenCut([300, 300, 300]), 3)
    }

    /// Hidde, 2026-12-08: he follows ten people who all posted, and Following
    /// said "Nobody you follow has added anything yet." The list on screen had
    /// been read without a session (named posts, no account ids), so Following
    /// matched none of it; such a list must be read again signed in.
    func testAListReadSignedOutIsReadAgainForFollowing() throws {
        let signedOut = try posts()
        XCTAssertTrue(FeedPosts.readSignedOut(signedOut))
        XCTAssertFalse(FeedPosts.passes(signedOut[0], .following, following: ["0e3d9c7a-1111-2222-3333-444455556666"], origin: nil))
        let one = """
        [{"key":"k1","kind":"photo","tree_id":"bhm_001","tree_name":"The Preston Twin","place":"Brighton",
          "url":"/brighton/preston-twin","latitude":50.84,"longitude":-0.15,"photo_url":"https://x/a.jpg",
          "photo_w":800,"photo_h":1067,"published_at":"2026-11-26T09:19:14Z","author_name":"Milo S.",
          "author_avatar":null,"author_id":"0E3D9C7A-1111-2222-3333-444455556666","checked":true},
         {"key":"k2","kind":"tree","tree_id":"ulv_002","tree_name":"A fir","place":"Ulverston",
          "url":"/ulverston/x","latitude":54.1,"longitude":-3.0,"photo_url":"https://x/c.jpg","photo_w":800,
          "photo_h":1419,"published_at":"2026-11-26T08:46:00Z","author_name":null,"author_avatar":null,
          "author_id":null,"checked":true}]
        """
        let signedIn = try JSONDecoder().decode([FeedPosts.Post].self, from: Data(one.utf8))
        XCTAssertFalse(FeedPosts.readSignedOut(signedIn), "a private profile's post has no id either way")
        XCTAssertTrue(FeedPosts.passes(signedIn[0], .following, following: ["0e3d9c7a-1111-2222-3333-444455556666"], origin: nil))
    }

    /// Every post in exactly one block, in order, none longer than a block may be.
    func testTheGridsBlocksHoldEveryPostOnce() {
        for n in [0, 1, 7, 14, 15, 24, 61] {
            let b = FeedPosts.blocks((0..<n).map { Double(200 + ($0 * 73) % 160) })
            XCTAssertEqual(b.flatMap { Array($0) }, Array(0..<n))
            XCTAssertTrue(b.allSatisfy { !$0.isEmpty && $0.count <= 14 })
        }
    }
}
