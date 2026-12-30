// THE SIGN-IN WALL (Hidde, 2026-12-08, "Bouw maar de harde paywall"):
// without an account the app is the wall and nothing else; with one, the wall
// never shows. Every other walk launches with -no-wall to test the app behind
// it; this one launches with -wall, which holds it on whatever the server's
// switch says, so the test does not depend on the feed.
import XCTest

final class SignInWallWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    private func launch(_ args: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-location-ask", "-wall", "-at=52.3731,4.8922"] + args
        app.launch()
        return app
    }

    func testSignedOutMeetsOnlyTheWall() {
        let app = launch([])
        let wall = app.descendants(matching: .any)["signin-wall"].firstMatch
        XCTAssertTrue(wall.waitForExistence(timeout: 30), "no sign-in wall signed out")
        XCTAssertTrue(app.buttons["signin-apple"].exists, "no Apple button on the wall")
        XCTAssertTrue(app.buttons["signin-email"].exists, "no email button on the wall")
        // Nothing to close: the wall has no cross and does not swipe away.
        XCTAssertFalse(app.buttons["Close"].exists, "the wall carries a close button")
        app.swipeDown()
        XCTAssertTrue(wall.exists, "a swipe took the wall away")
        // The tabs behind it are not reachable.
        XCTAssertFalse(app.tabBars.buttons.firstMatch.isHittable, "a tab is hittable behind the wall")
        // Nor offered to VoiceOver: the wall is modal, so VoiceOver reads it alone.
        // XCUITest itself ignores modality and still lists the app behind, so the
        // check is the trait, which XCUITest reports as an alert.
        XCTAssertTrue(app.alerts["signin-wall"].exists, "the wall is not modal: VoiceOver reaches the app behind it")
        // The email route opens its field inside the wall.
        app.buttons["signin-email"].tap()
        XCTAssertTrue(app.textFields.firstMatch.waitForExistence(timeout: 5), "email field did not open")
        XCTAssertTrue(wall.exists, "the email step left the wall")
        // EMAIL ALONE, AND A WAY BACK (Hidde, 2026-12-09, AllTrails): after "Continue
        // with email" Apple had stopped answering; now the others step aside and the
        // back arrow brings all three again.
        XCTAssertFalse(app.buttons["signin-apple"].exists, "Apple still beside the email field")
        app.buttons["signin-email-back"].tap()
        XCTAssertTrue(app.buttons["signin-apple"].waitForExistence(timeout: 5), "back did not bring Apple again")
        XCTAssertTrue(app.buttons["signin-email"].exists, "back did not bring the email button again")
    }

    // THROUGH THE WALL AS A NEW PERSON GOES (2026-12-09, Hidde: "de harde inlogwall
    // zit er bij beide in?"; the release check now runs this walk): an address typed,
    // Send, and the check-your-email step comes inside the wall. No mail goes out:
    // -stub=/auth/v1/otp answers Supabase's 200 {} (Faults.swift, DEBUG only).
    func testTheEmailRouteReachesCheckYourEmail() {
        let app = launch(["-no-cover", "-stub=/auth/v1/otp"])
        let wall = app.descendants(matching: .any)["signin-wall"].firstMatch
        XCTAssertTrue(wall.waitForExistence(timeout: 30), "no sign-in wall signed out")
        app.buttons["signin-email"].tap()
        let field = app.textFields.firstMatch
        XCTAssertTrue(field.waitForExistence(timeout: 5), "email field did not open")
        field.tap()
        field.typeText("walk@example.org\n")
        let step = app.descendants(matching: .any)["signin-change-address"].firstMatch
        XCTAssertTrue(step.waitForExistence(timeout: 20), "Send never reached the check-your-email step")
        XCTAssertTrue(wall.exists, "the check-your-email step left the wall")
    }

    // THE CODE FROM THE MAIL (2026-12-15): the mail says to type it, so the step has
    // its field. The eighth digit sends; a wrong code keeps the step and empties the
    // field (2026-12-17: left standing, every next digit sent it again), where the first step used to jump in while it was checked. Nothing leaves the
    // phone: both calls are stubbed, and {} carries no session, so it reads as wrong.
    func testACodeCanBeTypedAndAWrongOneStays() {
        let app = launch(["-no-cover", "-stub=/auth/v1/otp", "-stub=/auth/v1/verify"])
        XCTAssertTrue(app.buttons["signin-email"].waitForExistence(timeout: 30), "no email button on the wall")
        app.buttons["signin-email"].tap()
        let field = app.textFields.firstMatch
        XCTAssertTrue(field.waitForExistence(timeout: 5), "email field did not open")
        field.tap()
        field.typeText("walk@example.org\n")
        // ONE WAY IN AT A TIME (Hidde, 2026-12-30): the button to the mail app alone,
        // the code behind a line of text, and no number pad until that is tapped.
        let code = app.textFields["signin-code-field"], instead = app.buttons["signin-use-code"]
        XCTAssertTrue(instead.waitForExistence(timeout: 20), "no way to the code in the mail")
        let mail = app.buttons["signin-open-mail"]
        XCTAssertTrue(mail.isHittable, "no button to the mail app")
        XCTAssertFalse(code.exists, "the code field stands there before anybody asked for it")
        XCTAssertFalse(app.keyboards.firstMatch.exists, "the number pad came by itself")
        let link = XCTAttachment(screenshot: app.screenshot())
        link.lifetime = .keepAlways
        link.name = "link-step"
        add(link)
        instead.tap()
        XCTAssertTrue(code.waitForExistence(timeout: 5), "no field for the code in the mail")
        XCTAssertFalse(mail.exists, "two ways in at once")
        let go = app.buttons["signin-code-send"]
        XCTAssertFalse(go.exists, "Sign in shows with nothing to send")
        XCTAssertTrue(app.keyboards.firstMatch.waitForExistence(timeout: 5), "no number pad for the code")
        XCTAssertTrue(code.isHittable, "the number pad covers the field")
        code.typeText("8765")
        XCTAssertTrue(go.waitForExistence(timeout: 3), "no Sign in for a typed code")
        let typing = XCTAttachment(screenshot: app.screenshot())
        typing.lifetime = .keepAlways
        typing.name = "code-typing"
        add(typing)
        code.typeText("4321")
        let wrong = app.staticTexts.containing(NSPredicate(format: "label CONTAINS 'That code did not work'")).firstMatch
        XCTAssertTrue(wrong.waitForExistence(timeout: 10), "a wrong code said nothing")
        XCTAssertTrue(wrong.isHittable, "the number pad covers what went wrong")
        // An empty field reads as its own example.
        XCTAssertEqual(code.value as? String, "12345678", "the refused code still stands in the field")
        code.typeText("8765")
        XCTAssertEqual(code.value as? String, "8765", "a new code cannot be typed straight after a wrong one")
        // A second mail says which one to use.
        let again = app.buttons["Send another email"]
        if !again.isHittable {
            let title = app.staticTexts[code.exists ? "Type the code" : "Check your email"]
            title.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5))
                .press(forDuration: 0.05, thenDragTo: title.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: -4)))
        }
        again.tap()
        let newest = app.staticTexts.containing(NSPredicate(format: "label CONTAINS 'the newest one'")).firstMatch
        XCTAssertTrue(newest.waitForExistence(timeout: 10), "a second mail does not say which one to use")
        let second = XCTAttachment(screenshot: app.screenshot())
        second.lifetime = .keepAlways
        second.name = "code-second-mail"
        add(second)
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.lifetime = .keepAlways
        shot.name = "code-step"
        add(shot)
        // And the ways on can be reached, the number pad up or not.
        let other = app.buttons["signin-change-address"]
        if !other.isHittable {
            // From the title, never app.swipeUp(): on an iPhone SE with iOS 26 that
            // one starts on the number pad, which scrolls nothing (2026-12-15).
            let title = app.staticTexts[code.exists ? "Type the code" : "Check your email"]
            title.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5))
                .press(forDuration: 0.05, thenDragTo: title.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: -4)))
        }
        XCTAssertTrue(other.isHittable, "Use a different address is out of reach")
        other.tap()
        XCTAssertTrue(app.buttons["signin-email-back"].waitForExistence(timeout: 5), "not back at the address")
        XCTAssertEqual(app.textFields.firstMatch.value as? String, "walk@example.org", "the address went")
    }

    // APPLE FAILING AFTER A TAP IS SAID (2026-12-14: on build 51 two phones got
    // Apple's error 1000 and the button seemed to do nothing). -apple-fails makes
    // Apple answer with that error at once, as a phone with no Apple Account does.
    func testAppleFailingAfterATapSaysSo() {
        let app = launch(["-no-cover", "-apple-fails"])
        let wall = app.descendants(matching: .any)["signin-wall"].firstMatch
        XCTAssertTrue(wall.waitForExistence(timeout: 30), "no sign-in wall signed out")
        app.buttons["signin-apple"].tap()
        let line = app.staticTexts.containing(NSPredicate(format: "label CONTAINS 'did not work on this phone'")).firstMatch
        XCTAssertTrue(line.waitForExistence(timeout: 5), "Apple failed after a tap and nothing was said")
        XCTAssertTrue(app.buttons["signin-google"].exists, "the way in the line points at is not there")
    }

    // THE WALL'S OWN SHEET FAILING STAYS QUIET: nobody tapped anything, so a phone
    // without an Apple Account just sees the wall (-apple-sheet turns the sheet on
    // under -wall, which otherwise keeps it off for the other walks).
    func testTheWallsOwnSheetFailingStaysQuiet() {
        let app = launch(["-no-cover", "-apple-sheet", "-apple-fails"])
        let wall = app.descendants(matching: .any)["signin-wall"].firstMatch
        XCTAssertTrue(wall.waitForExistence(timeout: 30), "no sign-in wall signed out")
        XCTAssertTrue(app.buttons["signin-apple"].waitForExistence(timeout: 5), "no Apple button on the wall")
        // The sheet is asked for 0.5 s after the wall appears; give it time to fail.
        let line = app.staticTexts.containing(NSPredicate(format: "label CONTAINS 'did not work on this phone'")).firstMatch
        XCTAssertFalse(line.waitForExistence(timeout: 3), "the wall's own Apple sheet failing showed a problem")
        XCTAssertTrue(wall.exists, "the wall went")
    }

    // THE MAIL BOX STANDS UNDER EVERY WAY IN, EMPTY (Hidde, 2026-12-17: "bouw het
    // vakje"): Google and Apple never saw it while it sat on the email step alone.
    // -mailbox turns the server's switch on. The tick stays on the email step.
    func testTheMailBoxStandsUnderEveryWayInAndStartsEmpty() {
        let app = launch(["-no-cover", "-mailbox"])
        let box = app.switches["signin-mail"]
        XCTAssertTrue(box.waitForExistence(timeout: 30), "no mail box on the wall's first screen")
        XCTAssertTrue(app.buttons["signin-google"].exists, "the box is not beside Google")
        XCTAssertTrue(box.isHittable, "the mail box is off the screen")
        XCTAssertEqual(box.value as? String, "0", "the mail switch starts on")
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.lifetime = .keepAlways
        shot.name = "mail-box"
        add(shot)
        // The knob: a tap on the middle of a switch row lands on its words.
        box.coordinate(withNormalizedOffset: CGVector(dx: 0.92, dy: 0.5)).tap()
        XCTAssertEqual(box.value as? String, "1", "a tap did not turn the mail switch on")
        app.buttons["signin-email"].tap()
        XCTAssertTrue(app.textFields.firstMatch.waitForExistence(timeout: 5), "email field did not open")
        XCTAssertEqual(box.value as? String, "1", "the yes went on the email step")
    }

    // SIGNING OUT STARTS OVER (Hidde, 2026-12-30): he signed out in Settings, signed
    // in with a new account and stood in Settings again. Nothing of the last
    // account's place may wait behind the wall. XCUITest still lists what is there.
    func testSigningOutLeavesNoPageBehindTheWall() {
        let app = launch(["-signed-in", "-no-cover", "-tab=2", "-settings"])
        let out = app.buttons["settings-signout"]
        for _ in 0..<8 where !(out.exists && out.isHittable) { app.swipeUp() }
        XCTAssertTrue(out.isHittable, "no Sign out in Settings")
        out.tap()
        let yes = app.buttons["signout-confirm"]
        XCTAssertTrue(yes.waitForExistence(timeout: 5), "Sign out asks nothing")
        yes.tap()
        XCTAssertTrue(app.descendants(matching: .any)["signin-wall"].waitForExistence(timeout: 10), "no wall after signing out")
        XCTAssertTrue(out.waitForNonExistence(timeout: 5), "Settings still stands behind the wall")
    }

    func testSignedInNeverSeesTheWall() {
        let app = launch(["-signed-in", "-no-cover"])
        _ = app.staticTexts.firstMatch.waitForExistence(timeout: 30)
        XCTAssertFalse(app.descendants(matching: .any)["signin-wall"].waitForExistence(timeout: 4),
                       "the wall showed to a signed-in phone")
    }
}
