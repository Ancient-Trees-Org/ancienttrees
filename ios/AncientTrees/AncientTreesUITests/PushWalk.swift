// NOTIFICATIONS, walked (Kit/Push.swift, Hidde 2026-12-17): our question, Apple's
// behind it, and the page in Settings with a switch per kind that moves. -push with
// -signed-in asks the server nothing. iOS asks once per install, so a phone that
// answered before skips Apple's question; the page then has to say On or Off right.
import XCTest

private extension XCUIApplication {
    /// The way back every pushed page has.
    func swipeFromLeftEdge() {
        coordinate(withNormalizedOffset: CGVector(dx: 0, dy: 0.5))
            .press(forDuration: 0.05, thenDragTo: coordinate(withNormalizedOffset: CGVector(dx: 0.9, dy: 0.5)))
    }
}

final class PushWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    private let base = ["-no-wall", "-no-cover", "-no-location-ask", "-no-review-prompt", "-signed-in", "-push"]

    /// The app closed, a notification tapped: its tree opens. The first version of the
    /// delegate crashed the app on exactly this (2026-12-17).
    func testATapOpensTheTreeFromClosed() throws {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushask"]
        app.launch()
        let yes = app.buttons["push-yes"].firstMatch
        XCTAssertTrue(yes.waitForExistence(timeout: 20))
        yes.tapWhenSettled()
        let home = XCUIApplication(bundleIdentifier: "com.apple.springboard")
        let allow = home.alerts.firstMatch.buttons["Allow"].firstMatch
        if allow.waitForExistence(timeout: 5) { allow.tapWhenSettled() }
        app.terminate()
        app.launchArguments = base + ["-pushdemo"]
        app.launch()
        Thread.sleep(forTimeInterval: 5)  // it plans the notice with its photograph first, for 15 s from now
        app.terminate()
        let banner = home.descendants(matching: .any)
            .matching(NSPredicate(format: "label CONTAINS 'The Athens olive'")).firstMatch
        XCTAssertTrue(banner.waitForExistence(timeout: 40), "no notification came")
        banner.tapWhenSettled()  // still sliding in on a large phone, the tap missed it (2026-12-28)
        XCTAssertTrue(app.wait(for: .runningForeground, timeout: 15), "the tap did not open the app")
        // Started by iOS, so without our arguments: the sign-in wall or the tree, never a crash.
        Thread.sleep(forTimeInterval: 8)
        XCTAssertEqual(app.state, .runningForeground, "the app ended after the tap")
    }

    /// Nobody asked: the question comes by itself after signing in, once. A phone where iOS
    /// was answered before never shows it, which is right too.
    func testAFirstOpeningAsksByItselfOnce() throws {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushfirst", "-tab=0"]
        app.launch()
        let yes = app.buttons["push-yes"].firstMatch
        // The name puts it first: after "Allow" in another test iOS never asks again.
        if !yes.waitForExistence(timeout: 20) { throw XCTSkip("iOS was answered on this phone before") }
        app.buttons["sheet-close"].firstMatch.tapWhenSettled()
        XCTAssertTrue(yes.waitForNonExistence(timeout: 10), "the cross did not close it")
        XCTAssertFalse(yes.waitForExistence(timeout: 6), "asked twice")
    }

    /// Just signed in: nothing on the map, nothing over the tree, and the question once
    /// that first tree page is closed (Hidde, 2026-12-23).
    func testANewAccountIsAskedAfterItsFirstTree() throws {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushfirst", "-pushnew", "-tab=0"]
        app.launch()
        let yes = app.buttons["push-yes"].firstMatch
        XCTAssertFalse(yes.waitForExistence(timeout: 12), "asked before a tree was seen")
        app.terminate()
        app.launchArguments = base + ["-pushfirst", "-pushnew", "-tab=0", "-open=tree:lis_001"]
        app.launch()
        XCTAssertFalse(yes.waitForExistence(timeout: 12), "asked over the tree page")
        app.swipeFromLeftEdge()
        if !yes.waitForExistence(timeout: 12) { throw XCTSkip("iOS was answered on this phone before") }
    }

    /// The way most people meet their first tree: a pin, its card, the page over the map.
    func testAfterAPinsPageTheQuestionComes() throws {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushfirst", "-pushnew", "-tab=0", "-select=lis_001"]
        app.launch()
        let yes = app.buttons["push-yes"].firstMatch, card = app.buttons["place-card"].firstMatch
        XCTAssertTrue(card.waitForExistence(timeout: 25), "no card")
        Thread.sleep(forTimeInterval: 4)
        XCTAssertFalse(yes.exists, "asked over the card")
        card.tapWhenSettled()
        let back = app.buttons["pin-page-back"].firstMatch
        XCTAssertTrue(back.waitForExistence(timeout: 10), "the page did not rise")
        XCTAssertFalse(yes.waitForExistence(timeout: 5), "asked over the tree page")
        back.tapWhenSettled()
        if !yes.waitForExistence(timeout: 12) { throw XCTSkip("iOS was answered on this phone before") }
    }

    /// Closed the first question, saved a tree: asked once more, over its page, and not at the
    /// next save (Hidde, 2026-12-28). -pushfirst is an account that was never asked.
    func testASavedTreeAsksOnceMore() throws {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushfirst", "-pushnew", "-tab=0", "-open=tree:lis_001"]
        app.launch()
        let yes = app.buttons["push-yes"].firstMatch, save = app.buttons["save-heart"].firstMatch
        XCTAssertTrue(save.waitForExistence(timeout: 25), "no save button")
        // What an earlier run on this phone saved is taken off first.
        if save.label.hasPrefix("Saved") { save.tapWhenSettled(); Thread.sleep(forTimeInterval: 1) }
        save.tapWhenSettled()
        if !yes.waitForExistence(timeout: 12) { throw XCTSkip("iOS was answered on this phone before") }
        XCTAssertTrue(app.staticTexts["Hear when somebody photographs this tree"].exists, "the general question came")
        app.buttons["sheet-close"].firstMatch.tapWhenSettled()
        XCTAssertTrue(yes.waitForNonExistence(timeout: 10), "the cross did not close it")
        save.tapWhenSettled()
        Thread.sleep(forTimeInterval: 1)
        save.tapWhenSettled()
        XCTAssertFalse(yes.waitForExistence(timeout: 6), "asked twice for a saved tree")
        app.swipeFromLeftEdge()
        XCTAssertFalse(yes.waitForExistence(timeout: 6), "the general question came after it")
    }

    /// A tree added: once "Added to your trees" is put away, the question about that tree.
    func testABrandNewTreeAsks() throws {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushfirst", "-pushnew", "-collect", "-collect-describe"]
        app.launch()
        let send = app.buttons["draft-save"].firstMatch, done = app.buttons["saved-done"].firstMatch
        XCTAssertTrue(send.waitForExistence(timeout: 25), "no draft page")
        send.tapWhenSettled()
        XCTAssertTrue(done.waitForExistence(timeout: 10), "Save did nothing")
        let yes = app.buttons["push-yes"].firstMatch
        XCTAssertFalse(yes.waitForExistence(timeout: 4), "two sheets at once")
        done.tapWhenSettled()
        if !yes.waitForExistence(timeout: 12) { throw XCTSkip("iOS was answered on this phone before") }
        XCTAssertTrue(app.staticTexts["Hear when your tree is on the map"].exists, "the general question came")
    }

    /// Refused: the button says how to turn them on, and the cross closes it.
    func testAfterANoItSaysHow() {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushdenied", "-tab=2", "-settings", "-notifications", "-mailbox"]
        app.launch()
        let on = app.buttons["push-turn-on"].firstMatch
        let open = app.buttons["permission-open-settings"].firstMatch
        XCTAssertTrue(on.waitForExistence(timeout: 20))
        // The page rebuilds itself when the phone's answer and the server's arrive, and
        // on a busy runner the button was gone between the look and the tap (scheduled
        // runs of 2026-12-24, "Activation point invalid"). Find it again and tap only
        // what has settled, until the sheet is up.
        for _ in 0..<4 where !open.exists {
            if on.waitForExistence(timeout: 10), on.waitUntilSettled(timeout: 10) { on.tap() }
            if open.waitForExistence(timeout: 6) { break }
        }
        XCTAssertTrue(open.exists, "no way back")
        XCTAssertFalse(app.buttons["permission-decline"].exists)
        // By its label: PermissionRecovery's own identifier covers the cross's.
        app.buttons["Close"].firstMatch.tapWhenSettled()
        XCTAssertTrue(open.waitForNonExistence(timeout: 10), "the cross did not close it")
    }

    func testTheQuestionTurnsThemOnAndEachKindHasItsSwitch() {
        let app = XCUIApplication()
        app.launchArguments = base + ["-pushask"]
        app.launch()
        let yes = app.buttons["push-yes"].firstMatch
        XCTAssertTrue(yes.waitForExistence(timeout: 20), "our question never came")
        XCTAssertTrue(app.descendants(matching: .any)["push-sample"].firstMatch.exists, "no sample notification")
        yes.tapWhenSettled()
        XCTAssertTrue(yes.waitForNonExistence(timeout: 10), "the question stayed up after Continue")
        let alert = XCUIApplication(bundleIdentifier: "com.apple.springboard").alerts.firstMatch
        if alert.waitForExistence(timeout: 5) {
            alert.buttons["Allow"].firstMatch.tapWhenSettled()
        }

        app.terminate()
        app.launchArguments = base + ["-tab=2", "-settings", "-notifications", "-mailbox"]
        app.launch()
        for topic in ["yours", "saved", "following"] {
            XCTAssertTrue(app.switches["push-\(topic)"].firstMatch.waitForExistence(timeout: 20), "no switch for \(topic)")
        }
        XCTAssertFalse(app.switches["push-trees"].exists, "a switch for messages this account never gets")
        let weekly = app.switches["profile-mail-weekly"].firstMatch
        XCTAssertTrue(weekly.exists, "the mail is not on the same page")
        if !weekly.isHittable { app.swipeUp() }
        XCTAssertTrue(weekly.isEnabled, "the mail must work with notifications off")
        app.swipeDown()
        guard !app.buttons["push-turn-on"].exists else { return }   // refused on this phone earlier
        let s = app.switches["push-yours"].firstMatch
        XCTAssertEqual(s.value as? String, "1")
        s.switches.firstMatch.tap()
        let off = XCTNSPredicateExpectation(predicate: NSPredicate(format: "value == '0'"), object: s)
        XCTAssertEqual(XCTWaiter().wait(for: [off], timeout: 10), .completed, "the switch did not move")
        XCTAssertEqual(app.switches["push-following"].firstMatch.value as? String, "1", "another switch moved with it")

        app.terminate()
        app.launchArguments = base + ["-tab=2", "-settings", "-notifications", "-push-trees"]
        app.launch()
        XCTAssertTrue(app.switches["push-trees"].firstMatch.waitForExistence(timeout: 20), "no switch for who hears about trees")
    }
}
