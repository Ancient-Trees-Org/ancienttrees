// SIGNED OUT, EVERY ACCOUNT CONTROL ASKS (2026-10-07).
//
// Hidde, after a week of finding one gate after another: "how do we make sure
// we dont have more gaps and this doesnt happen in the future". The website
// got a sweep that clicks every button on every page type with no session and
// fails on any that writes, flips or stores. The app cannot click everything
// (a tap on the wrong thing hands you to Safari or Maps), so this walks the
// controls that touch the account, by identifier, with no session, and
// asserts one thing after each tap: THE SIGN-IN SHEET IS ON SCREEN. Nothing
// else is asserted, because nothing else is certain from outside.
//
// The list here is kept honest by scripts/gatecheck.py: every Swift file that
// gates on the account (nudge.require, signingIn = true) must carry an
// identifier that appears in this file, or name its reason for not being
// walked. Adding a gate without a step here fails the push.
import XCTest

final class SignedOutWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    private func launch(_ args: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask"] + args
        app.launch()
        _ = app.staticTexts.firstMatch.waitForExistence(timeout: 30)
        return app
    }

    /// Scroll until the control exists (a lazy list keeps what is below the
    /// fold out of the tree entirely), then tap it; a control that exists but
    /// reads as not hittable (the bar's heart, behind the sheet's hit test) is
    /// tapped at its centre, which is what a finger does.
    private func tap(_ app: XCUIApplication, _ id: String, file: StaticString = #filePath, line: UInt = #line) {
        let b = app.descendants(matching: .any)[id].firstMatch
        var tries = 0
        while !b.waitForExistence(timeout: 3) && tries < 14 { app.swipeUp(); tries += 1 }
        XCTAssertTrue(b.exists, "no control \(id) on screen", file: file, line: line)
        // DRAWN BUT BELOW THE FOLD: scroll to it as a person would. A blind
        // tap at its middle landed on the tab bar (2026-12-03, iOS 18 SE:
        // Cadiz's ambassador box under a Highlights shelf of two-line titles
        // sat behind the bar, the tap opened Feed and the walk went red).
        // TOWARDS IT, WHICHEVER WAY IT LIES, and no further than it is away. A
        // swipe up flew past "Write a note" on a busy runner, every next one went
        // further from it, and the tap on a point above the screen sent the page
        // to its top (2026-12-30, the iOS 18 floor; the page was right).
        let screen = app.windows.firstMatch.frame
        var scrolls = 0
        while b.exists && !b.isHittable && scrolls < 8 {
            let before = b.frame.midY
            let step = max(-0.5, min(0.5, (before - screen.midY) / screen.height))
            app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5 + step / 2))
                .press(forDuration: 0.05, thenDragTo: app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5 - step / 2)),
                       withVelocity: .slow, thenHoldForDuration: 0.2)
            scrolls += 1
            if b.exists && abs(b.frame.midY - before) < 1 { break }  // it does not scroll: the bar's heart
        }
        if b.isHittable { b.tap() }
        else { b.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5)).tap() }
    }

    private func expectSignIn(_ app: XCUIApplication, after id: String, file: StaticString = #filePath, line: UInt = #line) {
        let sheet = app.descendants(matching: .any)["signin-sheet"].firstMatch
        XCTAssertTrue(sheet.waitForExistence(timeout: 10),
                      "tapping \(id) signed out did not open the sign-in sheet", file: file, line: line)
    }

    func testDiscoverWantToVisitAsks() {
        // Discover's empty Want to visit row, signed out, offers Sign in
        // (Hidde, 2026-10-12).
        let app = launch(["-tab=1", "-discoverto=want"])
        sleep(3)
        tap(app, "discover-want-signin"); expectSignIn(app, after: "discover-want-signin")
    }

    func testHeartAsks() {
        let app = launch(["-tree=ams_001"])
        tap(app, "save-heart"); expectSignIn(app, after: "save-heart")
    }

    func testSuggestAnEditUnderGettingThereAsks() {
        let app = launch(["-tree=cad_001"])
        tap(app, "there-suggest"); expectSignIn(app, after: "there-suggest")
    }

    func testAddAFactAsks() {
        // cad_001 has no girth and no height, so its facts row offers them.
        let app = launch(["-tree=cad_001"])
        tap(app, "tree-add-facts"); expectSignIn(app, after: "tree-add-facts")
    }

    func testVoteAsks() {
        // The tree page's own vote is WorthItButton; the thumbs pair
        // (worth-the-trip-up) lives on the payoff screen after a tick.
        // The compact one in the line under the name is on screen at load;
        // the full one sits further down the page.
        let app = launch(["-tree=ams_001"])
        tap(app, "worthit-count"); expectSignIn(app, after: "worthit-count")
    }

    func testNoteAsks() {
        // "Write a note" (2026-10-25), inside the grey empty card under the story.
        // -notesdemo: the block hides itself while the server has no notes
        // function (TreeNotes.gone), and the runner has no server.
        let app = launch(["-tree=ams_001", "-notesdemo"])
        let b = app.descendants(matching: .any)["tree-note-ask"].firstMatch
        XCTAssertTrue(b.waitForExistence(timeout: 10), "the note button is not on the tree page")
        // The notes stand higher on the page since 2026-12-16: two blind swipes
        // went past the button, and tap() only ever scrolls down.
        app.swipeUp(velocity: .slow)
        tap(app, "tree-note-ask"); expectSignIn(app, after: "tree-note-ask")
    }

    func testCollectAsksBeforeTheChoice() {
        // Sign in FIRST, then the overlay (Hidde, 2026-10-12: "first login
        // than overlay"): every way to collect needs the account, so the
        // tree page's Collect asks before offering camera, photos or a tick.
        // No -at=, so Collect is the circle beside Take me there.
        let app = launch(["-tree=ams_001"])
        tap(app, "tree-add-photo-bar"); expectSignIn(app, after: "tree-add-photo-bar")
    }

    func testSeenTickAsks() {
        // The Seen tick is on the ARRIVAL card, which the map shows when the
        // phone stands within reach of a tree and nothing is selected. -at=
        // puts the phone at the Heimanseik; -sheet=half opens the sheet at
        // launch, because the card only shows on a raised sheet. It used to
        // tap at 88% of the screen to raise it, which on the SE lands in the
        // gap between the count strip and the first card and raises nothing
        // (2026-10-14: then every swipe looking for the tick panned the map).
        let app = launch(["-tab=0", "-at=52.3652537,4.9182379", "-sheet=half"])
        tap(app, "seen-tick"); expectSignIn(app, after: "seen-tick")
    }

    func testFavouritesChipAsks() {
        let app = launch(["-tab=0"])
        tap(app, "filter-favourites"); expectSignIn(app, after: "filter-favourites")
    }

    func testMyTreesChipAsks() {
        let app = launch(["-tab=0"])
        tap(app, "filter-mine"); expectSignIn(app, after: "filter-mine")
    }

    func testCameraAsks() {
        let app = launch(["-tab=0"])
        tap(app, "tab-collect"); expectSignIn(app, after: "tab-collect")
    }

    func testAmbassadorSeatAsks() {
        // Cadiz has no ambassador, so its city page shows the open seat at the
        // top of the sheet. Since 2026-11-04 a city IS the Map tab with its
        // place header, so this walks it at the sheet's opening height and
        // the test below walks it with the sheet full.
        let app = launch(["-tab=0", "-open=city:cadiz"])
        tap(app, "ambassador-wanted"); expectSignIn(app, after: "ambassador-wanted")
    }

    func testAmbassadorSeatOnTheMapPageAsks() {
        let app = launch(["-tab=0", "-open=city:cadiz", "-sheet=full"])
        tap(app, "ambassador-wanted"); expectSignIn(app, after: "ambassador-wanted")
    }

    func testVisitorNameOnSeeAllAsks() {
        // Discover's New from visitors, See all (VisitorPhotos.swift,
        // 2026-11-18): a public name, tapped signed out, asks for a sign-in
        // first, as the row does. From the server, so it waits for the tiles.
        let app = launch(["-tab=1", "-open=visitors:all"])
        _ = app.descendants(matching: .any)["visitor-tile"].firstMatch.waitForExistence(timeout: 30)
        tap(app, "visitor-name"); expectSignIn(app, after: "visitor-name")
    }

    func testFeedFollowingAsks() {
        // The Feed tab (Screens/Feed.swift, 2026-11-26): Following is your
        // follows, so signed out the chip asks for a sign-in first.
        let app = launch(["-tab=4"])
        tap(app, "feed-filter-following"); expectSignIn(app, after: "feed-filter-following")
    }

    func testFeedFindPeopleAsks() {
        // The person with a plus on the Feed (2026-11-26): signed out it asks
        // for a sign-in, never opens Find people.
        let app = launch(["-tab=4"])
        tap(app, "feed-find-people"); expectSignIn(app, after: "feed-find-people")
    }

    func testFeedNameAsks() {
        // A public name on a post, tapped signed out, asks for a sign-in
        // first, as the row's and the See all page's do. From the server.
        let app = launch(["-tab=4"])
        // The Feed opens zoomed out (2026-11-26): the tiles' bylines.
        _ = app.descendants(matching: .any)["feed-tile"].firstMatch.waitForExistence(timeout: 30)
        tap(app, "feed-author"); expectSignIn(app, after: "feed-author")
    }

    func testPhotoHeartAsks() {
        // The heart on a visitor's photograph (Kit/PhotoLikes.swift,
        // 2026-11-20): signed out it asks for a sign-in and gives nothing.
        let app = launch(["-tab=1", "-open=visitors:all"])
        _ = app.descendants(matching: .any)["visitor-tile"].firstMatch.waitForExistence(timeout: 30)
        tap(app, "photo-like"); expectSignIn(app, after: "photo-like")
    }

    func testPhotoHeartOnATreePageStandsBesideTheName() {
        // The photographer's line between the photograph and the tree's name
        // (TreeDetail.photographerLine; Hidde, 2026-12-18: the heart "naast de
        // naam", never at the far end of the line).
        let app = launch(["-tab=1", "-open=tree:ach_001"])
        let by = app.buttons["photo-by"].firstMatch
        XCTAssertTrue(by.waitForExistence(timeout: 40), "nobody named under the photograph")
        let heart = app.buttons["photo-like"].firstMatch
        XCTAssertLessThan(heart.frame.minX - by.frame.maxX, 90, "the heart left the name")
        // The empty "Your photo here" card is nobody's photograph.
        let photo = app.coordinate(withNormalizedOffset: CGVector(dx: 0.9, dy: 0.2))
        photo.press(forDuration: 0.05, thenDragTo: app.coordinate(withNormalizedOffset: CGVector(dx: 0.1, dy: 0.2)))
        XCTAssertTrue(by.waitForNonExistence(timeout: 5), "a name under the empty photo card")
        app.coordinate(withNormalizedOffset: CGVector(dx: 0.1, dy: 0.2))
            .press(forDuration: 0.05, thenDragTo: photo)
        XCTAssertTrue(by.waitForExistence(timeout: 5), "the name did not come back")
        tap(app, "photo-like"); expectSignIn(app, after: "photo-like")
    }

    func testFollowOnAProfileAsks() {
        // Somebody's public profile (PersonProfile.swift, 2026-10-19): the
        // -people-demo person a1 is public, so Follow is on screen.
        let app = launch(["-tab=0", "-people-demo", "-open=person:00000000-0000-0000-0000-0000000000a1"])
        tap(app, "person-profile-follow"); expectSignIn(app, after: "person-profile-follow")
    }

    func testTheLeaderboardCardAsks() {
        // The leaderboard that is coming (ProfileStatsPage.swift, 2026-12-22):
        // telling us you want it needs an account to tell you back.
        let app = launch(["-tab=0", "-people-demo", "-open=stats:00000000-0000-0000-0000-0000000000a1"])
        let tell = app.buttons["leaderboard-tellme"]
        XCTAssertTrue(app.staticTexts["stats-title"].waitForExistence(timeout: 30), "the numbers did not open")
        for _ in 0..<4 where !(tell.exists && tell.isHittable) { app.swipeUp() }
        tap(app, "leaderboard-tellme"); expectSignIn(app, after: "leaderboard-tellme")
    }

    func testContributeAsks() {
        // The form opens sign-in by itself for anybody without an account.
        // -contribute is read by the profile screen (Profile.swift), which is
        // pushed from the Collection tab, so push it with -open=profile.
        let app = launch(["-tab=2", "-open=profile:me", "-contribute"])
        expectSignIn(app, after: "-contribute")
    }

    func testPlusTellMeAsks() {
        // The Plus question's last step (PlusAsk.swift, 2026-11-04): answering
        // needs no account, "Tell me" does. -plusask opens the sheet from
        // Settings, -plusthanks starts it on that step.
        let app = launch(["-tab=2", "-open=profile:me", "-plusask", "-plusthanks"])
        XCTAssertTrue(app.descendants(matching: .any)["plus-sheet"].firstMatch.waitForExistence(timeout: 10),
                      "-plusask did not open the Plus question")
        tap(app, "plus-tellme"); expectSignIn(app, after: "plus-tellme")
    }
}
