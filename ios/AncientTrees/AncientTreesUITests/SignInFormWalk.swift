// THE SIGN-IN FORM, TYPED AS A PERSON TYPES IT (2026-12-08).
//
// Hidde, after the website got its signed-in walk: "app en web dezelfde
// quality assurance". The web walk opens the sign-in sheet, picks email,
// types an address and sees "check your inbox"; until now no phone test ever
// typed into this form, so a field that lost its keyboard, a send that never
// left or a step that never came would only be found by a stranger.
//
// No mail goes out: -stub=/auth/v1/otp (Faults.swift, DEBUG only) answers the
// one send request with Supabase's own 200 {} and lets every other request
// reach the network, so the app loads its trees as it always does.
import XCTest

final class SignInFormWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    func testEmailFormReachesCheckYourEmail() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-tab=0", "-stub=/auth/v1/otp"]
        app.launch()
        _ = app.staticTexts.firstMatch.waitForExistence(timeout: 30)

        // The Collect tab asks for the account first (SignedOutWalk.testCameraAsks).
        let collect = app.descendants(matching: .any)["tab-collect"].firstMatch
        XCTAssertTrue(collect.waitForExistence(timeout: 15), "no Collect tab")
        collect.tap()
        let sheet = app.descendants(matching: .any)["signin-sheet"].firstMatch
        XCTAssertTrue(sheet.waitForExistence(timeout: 10), "the sign-in sheet did not open")

        let email = app.descendants(matching: .any)["signin-email"].firstMatch
        XCTAssertTrue(email.waitForExistence(timeout: 5), "no Continue with email")
        email.tap()

        let field = app.textFields["you@example.com"].firstMatch
        XCTAssertTrue(field.waitForExistence(timeout: 5), "the email field did not open")
        // Focus is set by the button; tap anyway, as a finger would.
        if !field.hasKeyboardFocus { field.tap() }
        field.typeText("walk@example.org\n")

        let step = app.descendants(matching: .any)["signin-change-address"].firstMatch
        XCTAssertTrue(step.waitForExistence(timeout: 10),
                      "after sending, the check-your-email step never came")
    }
}

private extension XCUIElement {
    var hasKeyboardFocus: Bool { (value(forKey: "hasKeyboardFocus") as? Bool) ?? false }
}
