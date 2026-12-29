// Where a tapped notification goes, and what the app reads from push_state().
import XCTest
@testable import AncientTrees

final class PushTests: XCTestCase {
    private let lookup = WebLink.Lookup(treeId: { $0 == "/lisbon/the-weeping-cedar" ? "lis_001" : nil },
                                        isCity: { $0 == "lisbon" }, countryName: { _ in nil }, speciesName: { _ in nil })

    func testATapOpensWhatItIsAbout() {
        XCTAssertEqual(Push.route("/lisbon/the-weeping-cedar", lookup: lookup), .tree("lis_001"))
        XCTAssertEqual(Push.route("/activity", lookup: lookup), .activity)
        XCTAssertEqual(Push.route("/visitors", lookup: lookup), .visitors)
        // An app-only tree: the city map with its card on the web, its page here.
        XCTAssertEqual(Push.route("/lisbon#tree=lis_044", lookup: lookup), .tree("lis_044"))
    }

    /// Two trees in one notification: Activity lists both. An older sender sends no list.
    func testSeveralNewTreesOpenTheListOfThem() {
        XCTAssertEqual(Push.link(["link": "/lisbon#tree=lis_044", "list": "/activity"]), "/activity")
        XCTAssertEqual(Push.link(["link": "/lisbon#tree=lis_044"]), "/lisbon#tree=lis_044")
        XCTAssertEqual(Push.link([:]), "/activity")
    }

    /// The server's tree row is a tree, never "A visitor liked your photo".
    func testATreeOfYoursIsItsOwnRow() throws {
        let json = #"[{"kind":"tree","photo_id":null,"tree_id":"lis_044","hearts":0,"latest_at":"2026-12-29T12:00:00Z","names":[],"avatars":[],"is_new":true,"user_id":null,"following":null,"tree_name":"Old Oak","tree_url":"/lisbon#tree=lis_044","tree_photo":null}]"#
        let r = try XCTUnwrap(JSONDecoder().decode([ActivityStore.Row].self, from: Data(json.utf8)).first)
        XCTAssertTrue(r.isTree)
        XCTAssertFalse(r.isFollow)
        XCTAssertEqual([r.id, r.tree_name], ["t-lis_044", "Old Oak"])
    }

    /// A tree the phone has not heard of is nil, never its city: the app then
    /// asks for the new list, and only then falls back to Activity.
    func testAnUnknownTreeIsNotItsCity() {
        XCTAssertNil(Push.route("/lisbon/brand-new-oak", lookup: lookup))
        XCTAssertNil(Push.route("", lookup: lookup))
        // Several new trees at once name their place.
        XCTAssertEqual(Push.route("/lisbon", lookup: lookup), .city("lisbon"))
    }

    /// About ten kilometres, also south and west.
    func testOnlyARoughPlaceLeavesThePhone() {
        let a = Push.rough((52.21234, 5.28765)), b = Push.rough((-33.86882, -70.66931))
        XCTAssertEqual([a.lat, a.lng, b.lat, b.lng], [52.2, 5.3, -33.9, -70.7])
    }

    func testTheServersAnswer() {
        let got = Push.parse(["tree_live": true, "reactions": false, "ask": true])
        XCTAssertEqual(got.on, [.tree_live: true, .reactions: false, .followers: true, .following: true,
                                .saved_photo: true, .nearby: true])
        XCTAssertTrue(got.ask)
        XCTAssertFalse(Push.parse([:]).ask, "silence is not leave to ask")
    }

    /// Four switches for six columns: none forgotten, none twice.
    func testEveryKindHasOneSwitch() {
        XCTAssertEqual(Push.Topic.allCases.flatMap(\.kinds).map(\.rawValue).sorted(), Push.Kind.allCases.map(\.rawValue).sorted())
    }

    /// "Tree suggestions" only for who gets them (push_send.py hears_trees, held_out, tree_langs).
    func testOnlyWhoHearsAboutTreesSeesTheirSwitch() {
        XCTAssertTrue(Push.hearsTrees(-1, held: false, share: 0, langs: ["en"], lang: "en-GB"))
        XCTAssertTrue(Push.hearsTrees(9, held: false, share: 10, langs: ["en"], lang: "en"))
        XCTAssertFalse(Push.hearsTrees(10, held: false, share: 10, langs: ["en"], lang: "en"))
        XCTAssertFalse(Push.hearsTrees(9, held: true, share: 10, langs: ["en"], lang: "en"))
        XCTAssertFalse(Push.hearsTrees(9, held: false, share: 10, langs: ["en"], lang: "nl"))
        XCTAssertFalse(Push.hearsTrees(100, held: false, share: 100, langs: ["en"], lang: "en"), "not known yet")
        XCTAssertTrue(Push.parse(["held": true]).held)
        XCTAssertFalse(Push.parse([:]).held)
    }

    /// Who just signed in is asked after a tree, or an hour on (Hidde, 2026-12-23).
    func testWhoJustSignedInSeesATreeFirst() {
        let now = Date()
        XCTAssertTrue(Push.stillNew(now.addingTimeInterval(-3599), now: now))
        XCTAssertFalse(Push.stillNew(now.addingTimeInterval(-3600), now: now))
        XCTAssertFalse(Push.stillNew(nil, now: now), "an account from before waits for nothing")
    }

    /// Three moments, each once; a server that does not keep them yet asks only the general one.
    func testWhichQuestionComes() {
        XCTAssertEqual(Push.due(ask: true, asked: [], pending: nil), .first)
        XCTAssertEqual(Push.due(ask: true, asked: [], pending: .saved), .saved, "what was just done goes first")
        XCTAssertEqual(Push.due(ask: false, asked: ["first"], pending: .added), .added, "closed once, asked once more")
        XCTAssertNil(Push.due(ask: false, asked: ["first", "saved"], pending: .saved))
        XCTAssertNil(Push.due(ask: false, asked: ["saved"], pending: nil), "after any question the general one never comes")
        XCTAssertNil(Push.due(ask: false, asked: nil, pending: .saved))
        XCTAssertEqual(Push.parse(["asked": ["first"]]).asked, ["first"])
        XCTAssertNil(Push.parse([:]).asked)
    }

    /// Opened for a few first: ours at 0, nobody before the server gave a number.
    func testAShareOfAccounts() {
        XCTAssertEqual(Push.parse(["bucket": 7]).bucket, 7)
        XCTAssertTrue(Push.within(-1, 0))
        XCTAssertFalse(Push.within(0, 0))
        XCTAssertTrue(Push.within(4, 5))
        XCTAssertFalse(Push.within(5, 5))
        XCTAssertTrue(Push.within(99, 100))
        XCTAssertFalse(Push.within(Push.parse([:]).bucket, 100))
    }
}
