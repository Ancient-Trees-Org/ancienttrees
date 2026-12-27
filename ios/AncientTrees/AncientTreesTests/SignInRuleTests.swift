// THE WALL'S APPLE SHEET AND THE SIGN-IN STEPS (Hidde, 2026-12-14, "Yes, build
// it", after PostHog showed iPhone build 51 at 77% through the wall against
// Android build 15's 91% with Google's sheet over it, and 8 of 10 stuck
// iPhones with nothing after the wall to say why).
import XCTest
import AuthenticationServices
@testable import AncientTrees

final class SignInRuleTests: XCTestCase {
    func testTheWallOffersAppleOnceToSomebodySignedOut() {
        XCTAssertTrue(SignInSheet.shouldOfferAppleSheet(wall: true, switchOn: true, offered: false, signedIn: false))
    }

    func testNeverTwiceInOneStart() {
        XCTAssertFalse(SignInSheet.shouldOfferAppleSheet(wall: true, switchOn: true, offered: true, signedIn: false))
    }

    func testNeverFromTheSheetASaveOrTickRaises() {
        // The sheet asked from a heart or a tick waits for a tap, as before.
        XCTAssertFalse(SignInSheet.shouldOfferAppleSheet(wall: false, switchOn: true, offered: false, signedIn: false))
    }

    func testTheServerSwitchTurnsItOff() {
        XCTAssertFalse(SignInSheet.shouldOfferAppleSheet(wall: true, switchOn: false, offered: false, signedIn: false))
    }

    /// Apple only when somebody chooses it (Hidde, 2026-12-15): without the feed, or
    /// with a feed that says nothing, the wall waits for a tap.
    @MainActor
    func testAppleWaitsForATapUnlessTheFeedSaysOtherwise() async {
        XCTAssertFalse(AppSwitches.appleSheet(feed: nil, args: []))
        XCTAssertFalse(AppSwitches.appleSheet(feed: false, args: []))
        XCTAssertTrue(AppSwitches.appleSheet(feed: true, args: []))
    }

    /// Eight digits until the feed says six (Supabase's setting, 2026-12-15).
    @MainActor
    func testTheCodeLengthFollowsTheFeed() async {
        XCTAssertEqual(AppSwitches.codeLength(feed: nil), 8)
        XCTAssertEqual(AppSwitches.codeLength(feed: 6), 6)
        XCTAssertEqual(AppSwitches.codeLength(feed: 40), 8)
        XCTAssertEqual(AppSwitches.codeLength(feed: true), 8)
    }

    /// iOS names the host the Google page starts at, so it is ours (2026-12-27).
    func testGoogleStartsAtOurOwnAddress() {
        XCTAssertEqual(OAuth.googleStart.host, "ancienttrees.app")
    }

    /// A cancel is the person's own; anything else went wrong and is said.
    func testAClosedGooglePageIsNotAFailedOne() {
        XCTAssertEqual(OAuth.outcome(nil, ASWebAuthenticationSessionError(.canceledLogin)), .closed)
        XCTAssertEqual(OAuth.outcome(nil, ASWebAuthenticationSessionError(.presentationContextInvalid)), .failed)
        XCTAssertEqual(OAuth.outcome(nil, nil), .failed)
        XCTAssertEqual(OAuth.outcome(URL(string: "ancienttrees://auth-callback#refresh_token=r&type=x"), nil),
                       .back(["refresh_token": "r", "type": "x"]))
    }

    /// Two quick taps are one request, and its answer is checked against its own
    /// nonce (2026-12-25: four of four phones that tapped twice failed with Apple).
    func testASecondQuickTapIsNotASecondRequest() {
        var ask = AppleAsk()
        let t = Date()
        let first = ask.begin(nonce: "one", auto: true, now: t)
        XCTAssertTrue(ask.isOpening(t.addingTimeInterval(1)))
        ask.wanted()
        let answered = ask.finish(first.id)
        XCTAssertEqual(answered?.nonce, "one")
        XCTAssertEqual(answered?.auto, false, "the person tapped, so a failure must be said")
        XCTAssertFalse(ask.isOpening(t.addingTimeInterval(1)), "answered: the button works again at once")
    }

    /// Apple never answering leaves no dead button, and an answer that comes
    /// after all to the replaced request is nobody's.
    func testALaterTapReplacesARequestAppleNeverAnswered() {
        var ask = AppleAsk()
        let t = Date()
        let first = ask.begin(nonce: "one", auto: false, now: t)
        XCTAssertFalse(ask.isOpening(t.addingTimeInterval(AppleAsk.opening)))
        let second = ask.begin(nonce: "two", auto: false, now: t.addingTimeInterval(3))
        XCTAssertNil(ask.finish(first.id))
        XCTAssertEqual(ask.finish(second.id)?.nonce, "two")
    }

    func testNeverToSomebodySignedIn() {
        XCTAssertFalse(SignInSheet.shouldOfferAppleSheet(wall: true, switchOn: true, offered: false, signedIn: true))
    }

    /// The same keys Android's Measure.signInStepProps sends, so one PostHog
    /// query reads both phones; nothing else gets through.
    func testAStepCarriesAndroidsKeysOnly() {
        let p = SignInSheet.stepProps("problem", ["reason": "general", "from": "wall", "method": "email",
                                                  "problem": "code_wrong", "address": "x@y.z"])
        XCTAssertEqual(p, ["step": "problem", "reason": "general", "from": "wall",
                           "method": "email", "problem": "code_wrong"])
    }

    /// Async and run on the main actor the way FailureTests builds its Account:
    /// the synchronous form aborted the test host on CI (signal abrt, iOS 18 and
    /// 26, 2026-12-14 and -15) while every async Account test passed.
    @MainActor
    func testAppleFailingNamesItsKind() async {
        let a = Account(restoring: nil)
        a.appleFailed()
        XCTAssertEqual(a.problemKind, "apple_failed")
        XCTAssertNotNil(a.problem)
    }
}
