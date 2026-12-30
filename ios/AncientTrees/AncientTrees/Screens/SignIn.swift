// The one sign-in surface, presented as a sheet from wherever the moment
// happened rather than as a destination somebody has to go and find.
//
// The shape is read off the products people already know, per the convention
// rule: Apple's own button first at full width, a hairline "or", then a single
// email field. AllTrails, Airbnb and Google Maps all put the one-tap identity
// above the typed one, and they are right about the order for the same reason
// every time. On a phone, typing an address, leaving for Mail and finding the
// way back is four chances to give up, and one Face ID tap is none.
//
// Two things this screen refuses to do, both learned from watching our own
// website's dialog:
//
// There is ONE job here. The web version offers "Email me a code", then
// "More options", then "Get the app", and "More options" leads to a page with
// exactly the same single option on it. Three buttons at the moment of decision
// is not generosity, it is a fork in a road somebody was already walking down.
//
// And the copy names the tree. "The Last Elm of Stationsplein is ticked off" is
// a sentence about something that just happened to you; "Create an account" is a
// sentence about us. The name sits in the line underneath rather than in the
// headline, because at title size a long name runs the whole width of a phone.

import SwiftUI
import AuthenticationServices
import CryptoKit

struct SignInSheet: View {
    let reason: SignInReason
    /// Drawn inside the first-start wall (SignInWall.swift) rather than as a
    /// sheet: the same buttons, steps and events, without the cross, the
    /// handle, the detents or the headline the photograph above already says.
    var wall = false
    /// The wall draws the email step's back arrow itself, top left of the
    /// whole screen (Hidde, 2026-12-10: "doe gewoon conventie en links boven
    /// het totale scherm"); this tells it when, and its tap comes back here.
    var emailShown: Binding<Bool>? = nil
    /// On the wall: "Check your email" is up, so the wall's logo and line step
    /// aside and the code, its error and every way on stay above the number pad.
    var codeShown: Binding<Bool>? = nil

    @Environment(Account.self) private var account
    @Environment(Saved.self) private var saved
    @Environment(Nudge.self) private var nudge
    @Environment(\.dismiss) private var dismiss
    @Environment(\.colorScheme) private var scheme

    @State private var address = ""
    @State private var code = ""
    /// "Use the code instead" was tapped: the code's own step (codeEntry).
    @State private var codeOpen = false
    /// The field just dropped a digit too many and stands as it was.
    @State private var putBack = false
    @State private var merged: Int?
    /// For the sign-in events (2026-12-03): where the sheet was asked from,
    /// which button signed in (nil means the email route), and whether
    /// "signin_done" already went.
    @State private var origin = ""
    @State private var method: String?
    @State private var reported = false
    @State private var apple = AppleSignIn()
    /// The sheet stands as tall as what it holds, measured (the add sheet's
    /// fix of 2026-09-28), so no fixed number leaves a gap to explain.
    @State private var askHeight: CGFloat = 470
    @FocusState private var focus: Field?

    private enum Field { case email, code }
    /// The green this screen presses in, and the deeper one it FILLS with. They
    /// used to be one fixed value written out here, which is fine in daylight
    /// and wrong twice over in the dark: a mid green as text on a near-black
    /// ground is 2.5:1, and a filled button needs a green that white still
    /// reads on. Brand carries both and each follows the appearance.
    private let brand = Brand.moss

    /// iOS 26 draws a sheet as a floating card; iOS 18 runs it to the edge.
    /// See the comment on FlushBottomOnFloatingSheet below.
    private static var floating: Bool {
        if #available(iOS 26, *) { return true } else { return false }
    }
    /// The home indicator's room, 34 on most phones and 0 on the SE: the same
    /// reading TabBar.bottomGap takes.
    private static var bottomInset: CGFloat {
        UIApplication.shared.connectedScenes
            .compactMap { ($0 as? UIWindowScene)?.keyWindow?.safeAreaInsets.bottom }
            .first ?? 0
    }

    /// The address "Check your email" stands for, kept while the code is being
    /// checked or a new one asked for: the account says `.working` then, and the
    /// first step jumped in between with the typed digits gone (2026-12-15).
    @State private var mailedTo: String?
    private var checkingMail: String? {
        switch account.state {
        case .codeSent(let to): to
        case .working: mailedTo
        default: nil
        }
    }

    /// What the sheet and the wall both hold: the step this sign-in is on.
    private var steps: some View {
        VStack(spacing: 18) {
            if case .signedIn = account.state { done }
            else if let to = checkingMail {
                if wall {
                    ScrollView { codeEntry(to).padding(.bottom, 12) }
                        .scrollBounceBehavior(.basedOnSize)
                        .scrollDismissesKeyboard(.interactively)
                } else { codeEntry(to) }
            }
            else { ask }
        }
        // Every problem the person meets is one step too, by its kind.
        .onChange(of: account.problemKind) { _, kind in
            if let kind { step("problem", ["problem": kind]) }
        }
    }

    var body: some View {
        if wall { wallBody } else { sheetBody }
    }

    /// In the wall: no ScrollView (the card is as tall as its step), no
    /// cross, nothing to swipe away. Inset 24, the measured sheet's number.
    private var wallBody: some View {
        steps
            .onChange(of: emailStep) { _, v in emailShown?.wrappedValue = v }
            .onChange(of: checkingMail != nil, initial: true) { _, v in codeShown?.wrappedValue = v }
            .onChange(of: emailShown?.wrappedValue ?? false) { _, v in
                if !v, emailOpen { focus = nil; withAnimation(.snappy) { emailOpen = false } }
            }
            .padding(.horizontal, 24)
            .padding(.top, 24)
            .padding(.bottom, 12)
            .onAppear(perform: setUp)
            .accessibilityElement(children: .contain)
            .accessibilityIdentifier("signin-wall")
    }

    private var sheetBody: some View {
        ScrollView {
            steps
            .padding(.horizontal, 22)
            // 36: room for the handle drawn 12 down (below), then the tile.
            .padding(.top, 36)
            .padding(.bottom, Self.floating ? 28 : 16)
            // Floor 200, not 320: the email step is shorter than the first
            // and the old floor left half the sheet empty (2026-10-14).
            .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { askHeight = max(200, $0) }
        }
        // THE BLANK BAND UNDER THE FINE PRINT, which Hidde read as the sheet
        // being out of true three times (2026-10-01 "the vertical alignments
        // once again feels off", 2026-10-08, 2026-10-09). Measured on the 17
        // Pro: 30pt above the icon, 46pt below the last line. A .height detent
        // is the height ABOVE the bottom safe area: the system adds the
        // home-indicator inset (34pt) to the sheet on top of it, and whatever
        // we pad, that inset is laid out empty under our content. Ignoring the
        // safe area alone does not help, it only lets the content reach into
        // a band the sheet is still too tall for (tried first, measured 63pt
        // of blank). So on iOS 26, where the sheet is a floating card whose
        // bottom edge already sits above the indicator, the detent is the
        // content MINUS that inset and the content fills the card: 28 above
        // the icon, 28 below the last line. On iOS 18 the sheet is flush to
        // the screen edge and the inset is the indicator's own room, kept.
        .modifier(FlushBottomOnFloatingSheet())
        // A cross in the corner rather than a "Not now" at the bottom (Hidde,
        // 2026-08-24). A sheet is dismissed by its corner everywhere, and a
        // worded refusal at the end of the offer makes declining feel like an
        // answer you owe rather than a thing you close.
        .overlay(alignment: .topLeading) {
            if emailStep {
                backButton
                    .padding(.top, 10)
                    .padding(.leading, 12)
            }
        }
        .overlay(alignment: .topTrailing) {
            Button { dismiss() } label: {
                // APPLE'S CLOSE BUTTON: a small grey circle with the cross in
                // it, inset from the corner (Hidde, 2026-10-09: "het kruisje
                // van de login overlay staat raar"). A bare glyph flush in the
                // corner of a floating card read as a stray mark rather than
                // a control. 30 points drawn, 44 to hit.
                Image(systemName: "xmark")
                    .font(.system(size: 13, weight: .bold))
                    .foregroundStyle(.secondary)
                    .frame(width: 30, height: 30)
                    .background(Brand.surfaceMuted, in: .circle)
                    .frame(width: 44, height: 44)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .padding(.top, 10)
            .padding(.trailing, 12)
            .accessibilityLabel("Close")
        }
        // A CLOSED SHEET LEAVES NOTHING ARMED. Swiping this away is an answer,
        // and the save it was going to finish should not land on the next
        // sign-in an hour later. `done` has already settled and cleared by the
        // time this runs, so the two cannot both fire.
        .onDisappear { nudge.sheetGone() }
        .scrollBounceBehavior(.basedOnSize)
        .onAppear(perform: setUp)
        // 660 was measured against a sheet carrying the typed email route as
        // well. With that hidden for 1.0 (Launch.emailSignIn) the same height
        // left nearly half the sheet empty under the two buttons, which reads
        // as a screen that failed to load rather than a short one. The height
        // follows what is actually on it.
        .presentationDetents([.height(askHeight - (Self.floating ? Self.bottomInset : 0)), .large])
        // SOLID, not the system's glass: on a glass sheet the page behind
        // showed through the email button as a green blur (2026-10-01).
        .presentationBackground(Color(.systemBackground))
        // THE HANDLE IS OURS, drawn where the website draws its own: 36 by 5,
        // 12 points down, cream. The system's indicator sits 5 points from the
        // edge, which Hidde read as "the small grey button on top in the
        // middle is too high up" (2026-10-09). The sheet still swipes away;
        // only the picture of the handle is ours.
        .brandSheetHandle()
        // One container with a name, so the layout sweep can measure the
        // sheet on its own rather than together with the screen behind it.
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("signin-sheet")
    }

    /// Once per appearance, sheet or wall.
    private func setUp() {
        // WHO MEETS THIS SHEET AND WHO GOES THROUGH (Hidde, 2026-12-03,
        // on 10% of phones signed in). Where it was asked from and why,
        // never who: "signin_done" below closes the pair.
        origin = wall ? "wall" : (nudge.from ?? Measure.tab)
        nudge.from = nil
        if !account.isSignedIn {
            Measure.event("signin_shown", ["reason": Self.kind(reason), "from": origin])
        }
        apple.onCredential = { cred, nonce in
            guard let data = cred.identityToken,
                  let token = String(data: data, encoding: .utf8) else { return }
            let given = [cred.fullName?.givenName, cred.fullName?.familyName]
                .compactMap { $0 }.joined(separator: " ")
            Task {
                // The wall's own sheet keeps its name, as Android's google_sheet.
                if method != "apple_sheet" { method = "apple" }
                step("came_back")
                await account.signInWithApple(idToken: token, nonce: nonce, name: given)
                await finishIfSignedIn()
            }
        }
        apple.onFailure = { code, auto in
            if code == ASAuthorizationError.canceled.rawValue {
                // Counted after a tap too since 2026-12-27: without it a
                // cancel and a sheet that never came looked the same.
                step("closed")
            } else if !auto {
                // Said on the screen only after a tap: the wall's own sheet
                // failing on a phone without an Apple Account is not news to
                // somebody who tapped nothing.
                account.appleFailed()
            }
            if method == "apple_sheet" { method = nil }
        }
        offerAppleSheet()
    }

    /// In memory only, never kept: the wall raises Apple's sheet once per
    /// start of the app, as Android raises Google's (ui/SignInWall.kt
    /// sheetOffered). Closed, the wall is there as before.
    private static var appleSheetOffered = false

    /// APPLE'S SHEET OVER THE WALL (Hidde, 2026-12-14, "Yes, build it";
    /// CONVENTIONS.md "Apple's sheet with the wall, on the iPhone"). The same
    /// request as the button, so a returning person sees Apple's "continue"
    /// and a new one Apple's sign-up, one Face ID away either way.
    private func offerAppleSheet() {
        guard Self.shouldOfferAppleSheet(wall: wall, switchOn: AppSwitches.shared.appleSheet,
                                         offered: Self.appleSheetOffered,
                                         signedIn: account.isSignedIn) else { return }
        Self.appleSheetOffered = true
        // A beat after the wall fades in (0.35 s), so the sheet rises over a
        // screen that is already there.
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {
            guard !account.isSignedIn, !emailOpen, account.state == .signedOut else { return }
            method = "apple_sheet"
            step("provider_opened")
            apple.start(auto: true, nonce: Self.nonce())
        }
    }

    /// The rule on its own, for SignInRuleTests.
    static func shouldOfferAppleSheet(wall: Bool, switchOn: Bool, offered: Bool, signedIn: Bool) -> Bool {
        wall && switchOn && !offered && !signedIn
    }

    /// EVERY STEP BETWEEN THE ASK AND THE YES, as Android has sent since
    /// 2026-12-13 (account/Measure.kt signInStep; Hidde 2026-12-14, after
    /// 8 of 10 stuck iPhones on build 51 showed nothing after the wall): one
    /// "signin_step" event, the same step names, the ask's reason, from and
    /// method, and for a problem its kind. Never the address, never the code.
    private func step(_ name: String, _ extra: [String: String] = [:]) {
        var p = ["reason": Self.kind(reason), "from": origin]
        if let method { p["method"] = method }
        Measure.event("signin_step", Self.stepProps(name, p.merging(extra) { _, new in new }))
    }

    /// The props of one step, the keys Android sends and nothing else.
    static func stepProps(_ name: String, _ props: [String: String]) -> [String: String] {
        var out = props.filter { ["reason", "from", "method", "problem"].contains($0.key) }
        out["step"] = name
        return out
    }

    /// For the wall's own back arrow (SignInWall.swift), which lives outside
    /// this view.
    static func wallStep(_ name: String) {
        Measure.event("signin_step", stepProps(name, ["reason": kind(.general), "from": "wall", "method": "email"]))
    }

    // MARK: - the ask

    /// THE SHAPE OF AllTrails' AND Airbnb's SHEET (Hidde, 2026-10-01: "do we
    /// need this text underneath? less is more", "where is email smart link
    /// login?", "the vertical alignments once again feels off"). A title and
    /// a line, three sign-in buttons of one size and one spacing, then one
    /// line linking the terms. Email is a third button that opens its field,
    /// rather than a field always on show below an "or".
    private var ask: some View {
        VStack(alignment: .leading, spacing: 24) {
            if !wall { header }

            // 16 between 48-tall buttons, the website's own dialog measured
            // against AllTrails (CONVENTIONS.md, the shape of a sign-in
            // sheet). Hidde, 2026-10-09, after one loud and two outlined
            // buttons at 12 read as three separate offers: the website's
            // stack, one dark and two cream, "looks better ... steal of it".
            // 10 apart. 16, the website's number, read as too far on a phone
            // (Hidde, 2026-10-09: "still the buttons feel too far from each
            // other vertically"); 8 is where he had stopped complaining.
            VStack(spacing: 10) {
                // ONCE EMAIL IS CHOSEN, EMAIL ALONE (Hidde, 2026-12-09: "net als
                // bij alltrails ... alleen die optie te belichten maar een vorige
                // knop toe te voegen"): Apple and Google step aside and a back
                // arrow brings them back. In the wall the arrow stands here; in
                // the sheet it takes the corner opposite the cross.
                if !emailOpen {
                // A CUSTOM Sign in with Apple button, which Apple's guidelines
                // allow (HIG, Sign in with Apple, "Creating a custom button":
                // their logo, "Continue with Apple", black or white). The
                // stock control centres its mark and words as one unit and
                // cannot be told otherwise, so beside two pills that put the
                // mark at the leading edge it was the one out of line (Hidde,
                // 2026-10-09). The request underneath is unchanged.
                Button {
                    // KEYBOARD DOWN FIRST (Hidde, 2026-12-09: after "Continue
                    // with email" Google still worked and Apple did nothing).
                    // Apple's sheet is refused while the email field holds the
                    // keyboard and says nothing about it; Google opens a web
                    // page and was never affected. Close the field, let the
                    // keyboard go, then ask.
                    guard account.state != .working else { return }
                    // Apple's sheet is on its way up: a second tap is the same
                    // wish, not a second request (AppleAsk).
                    guard !apple.tappedWhileOpening() else { return }
                    let typing = focus != nil
                    focus = nil
                    method = "apple"
                    holdMailYes()
                    step("provider_opened")
                    DispatchQueue.main.asyncAfter(deadline: .now() + (typing ? 0.35 : 0)) {
                        apple.start(nonce: Self.nonce())
                    }
                } label: {
                    SignInPill(title: String(localized: "Continue with Apple"), loud: true) {
                        Image(systemName: "apple.logo")
                            .font(.system(size: 17, weight: .medium))
                    }
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("signin-apple")
                // BUSY WITHOUT GREYING (Hidde, 2026-12-11, build 51 on his
                // phone: "het lijkt alsof de knop van apple ingedrukt is als je
                // google knop indrukt"): .disabled dims a plain button, and the
                // black Apple pill dimmed to grey looked pressed while Google's
                // page opened. A second tap is still refused, without the look.
                .allowsHitTesting(account.state != .working)

                GoogleSignInButton {
                    guard account.state != .working else { return }
                    focus = nil
                    method = "google"
                    holdMailYes()
                    step("provider_opened")
                    Task {
                        let closed = await account.signInWithGoogle()
                        // Closed by the person, or back from Google's page
                        // with an answer; a page that never opened is neither.
                        if closed { step("closed") }
                        else if account.problemKind != "google_failed" { step("came_back") }
                        await finishIfSignedIn()
                    }
                }
                .accessibilityIdentifier("signin-google")
                .allowsHitTesting(account.state != .working)
                }

                if Launch.emailSignIn { emailRoute }
            }

            if mailShown { mailBox }
            problemLine
            footer
        }
    }

    @State private var emailOpen = false

    /// On the email step of the first screen, not on "Check your email".
    private var emailStep: Bool {
        guard emailOpen, checkingMail == nil else { return false }
        if case .signedIn = account.state { return false }
        return true
    }

    /// Back to all three ways in, the address kept. The close button's grey
    /// circle with Apple's arrow, so the two corners read as a pair.
    private var backButton: some View {
        Button {
            focus = nil
            step("email_back")
            withAnimation(.snappy) { emailOpen = false }
        } label: {
            Image(systemName: "arrow.left")
                .font(.system(size: 13, weight: .bold))
                .foregroundStyle(.secondary)
                .frame(width: 30, height: 30)
                .background(Brand.surfaceMuted, in: .circle)
                .frame(width: 44, height: 44)
                .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .accessibilityLabel("Back")
        .accessibilityIdentifier("signin-email-back")
    }
    /// The mail box above the terms (MailConsent.swift), unticked.
    @State private var mailYes = false
    /// The address a "Did you mean ...?" was shown for on a Send (Kit/
    /// EmailSuggest.swift). The first Send with a suggestion holds once so it
    /// is seen; a second Send for the same address goes out as typed.
    @State private var suggestionHeldFor: String?

    private var trimmedAddress: String { address.trimmingCharacters(in: .whitespacesAndNewlines) }

    /// Shown once the person leaves the field or presses Send, never while
    /// they are still typing (a half-typed "gmail.c" is not a mistake yet).
    private var shownSuggestion: String? {
        guard let s = EmailSuggest.suggestion(for: address) else { return nil }
        return (focus != .email || suggestionHeldFor == trimmedAddress) ? s : nil
    }

    private func send() {
        if EmailSuggest.suggestion(for: address) != nil, suggestionHeldFor != trimmedAddress {
            suggestionHeldFor = trimmedAddress
            focus = nil
            return
        }
        focus = nil
        // A tick goes two ways (MailConsent.swift): in the request, for a new
        // account, and held in memory for one that already exists.
        let mail = mailShown && mailYes ? MailConsent.signupData(words: MailConsent.boxWords) : nil
        holdMailYes()
        Task {
            await account.sendCode(to: address, mail: mail)
            if case .codeSent = account.state { step("mail_sent") }
        }
    }

    /// Only while the server keeps it (AppSwitches.mailConsent).
    private var mailShown: Bool { AppSwitches.shared.mailConsent }

    /// The third way in, closed until asked for.
    @ViewBuilder private var emailRoute: some View {
        if !emailOpen {
            Button {
                method = "email"
                step("email_chosen")
                withAnimation(.snappy) { emailOpen = true }
                focus = .email
            } label: {
                // The website's quiet pill with no mark, as the website draws
                // it (Hidde, 2026-10-09: "skip the mail logo anyways").
                SignInPill(title: String(localized: "Continue with email"), loud: false)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("signin-email")
        } else {
            // A String, not a key: SwiftUI reads a key as Markdown and draws the
            // example address as a blue link.
            TextField(String(localized: "you@example.com"), text: $address)
                .textContentType(.emailAddress)
                .keyboardType(.emailAddress)
                .textInputAutocapitalization(.never)
                .autocorrectionDisabled()
                .submitLabel(.go)
                .focused($focus, equals: .email)
                .onSubmit { send() }
                .padding(.horizontal, 18).frame(height: 52)
                .background(Brand.surfaceMuted, in: .capsule)

            // "Did you mean ...?", the corrected address the tap target, in
            // the website's words and weight (signin-suggest).
            if let s = shownSuggestion {
                Text("Did you mean \(Text(s).bold().underline())?")
                    .font(.footnote).foregroundStyle(Brand.inkSoft)
                    .multilineTextAlignment(.center)
                    .frame(maxWidth: .infinity)
                    .contentShape(Rectangle())
                    .onTapGesture {
                        address = s
                        suggestionHeldFor = nil
                    }
                    .accessibilityAddTraits(.isButton)
                    .accessibilityLabel("Did you mean \(s)? Tap to use it.")
                    .accessibilityIdentifier("signin-email-suggest")
            }

            Button {
                send()
            } label: {
                HStack(spacing: 8) {
                    if account.state == .working { ProgressView().tint(.white) }
                    Text("Email me a magic link")
                }
                .font(.headline).foregroundStyle(.white)
                .frame(maxWidth: .infinity).frame(height: 52)
                .background(brand, in: .capsule)
            }
            .buttonStyle(.plain)
            .disabled(account.state == .working || !address.contains("@"))
        }
    }

    /// WEEKLY TREE MAIL AND PRODUCT UPDATES (Hidde, 2026-12-08): unticked, above
    /// the terms, where AllTrails puts it. Under every way in since 2026-12-17
    /// ("bouw het vakje"): 530 of 928 new accounts came through Google or Apple
    /// and never saw it.
    ///
    /// ALLTRAILS' OWN ROW since 2026-12-23, late (Hidde, with their screen: "te
    /// onsubtiel, doe maar precies deze na ... 1 op 1 ... zoals die mooi
    /// uitlijnt"), after a day as an outlined switch: a 22 point box on the
    /// buttons' own left edge, small grey words 13 further, no frame. Measured
    /// on his screenshot (402 wide). The website's own longer sentence, so the
    /// line runs about as far as theirs ("maak alleen de regel ongeveer even
    /// lang").
    private var mailBox: some View {
        Toggle(isOn: $mailYes) {
            Text(MailConsent.boxWords)
                .font(.footnote).foregroundStyle(Brand.inkSoft)
                .multilineTextAlignment(.leading)
                .fixedSize(horizontal: false, vertical: true)
        }
        .toggleStyle(TickRow())
        // The row takes the height its words need: squeezed, it drew over the
        // terms at the largest text size (sweep, iPhone SE, 2026-12-17).
        .fixedSize(horizontal: false, vertical: true)
        .accessibilityIdentifier("signin-mail")
    }

    /// The tick as this try leaves, whichever way in: held in memory until the
    /// session is stored (MailConsent.recordPending). Nil when unticked, so a
    /// tick taken off again is not a yes.
    private func holdMailYes() {
        MailConsent.shared.pending = mailShown && mailYes ? (where: "ios-signup", words: MailConsent.boxWords) : nil
    }

    /// The mail app to open from "Check your email": Gmail when it is on the
    /// phone, else Apple's Mail; nil when neither opens (back since 2026-12-30,
    /// first built 2026-10-14 after Slack, Notion and Medium).
    private static var mailApp: (label: LocalizedStringKey, url: URL)? {
        let app = UIApplication.shared
        if let g = URL(string: "googlegmail://"), app.canOpenURL(g) { return ("Open Gmail", g) }
        if let m = URL(string: "message://"), app.canOpenURL(m) { return ("Open Mail", m) }
        #if targetEnvironment(simulator)
        // The simulator has no Mail app; the step is still looked at there.
        if let m = URL(string: "message://") { return ("Open Mail", m) }
        #endif
        return nil
    }

    private func codeEntry(_ to: String) -> some View {
        VStack(spacing: 18) {
            // LESS IS MORE (Hidde, 2026-10-14: "way too crowded"): no mark
            // above the title (the main sheet lost its glyph on 10-09), one
            // short line, and no terms footer, which was agreed a step ago.
            // THE SAME HEADER AS THE FIRST STEP (Hidde, 2026-10-14: "completely
            // horrible", shipped unseen in system type, the title under the
            // cross, half the sheet empty). Icon tile, brand face and ink,
            // the side inset that keeps the title clear of the cross.
            VStack(spacing: 8) {
                SheetIconTile(symbol: "envelope.fill")
                    .padding(.bottom, 16)
                Text(codeOpen ? "Type the code" : "Check your email")
                    .font(.brand(26, .bold, relativeTo: .title2))
                    .foregroundStyle(Brand.ink)
                    .multilineTextAlignment(.center)
                // THE WHOLE ADDRESS (2026-11-16, CONVENTIONS.md "A mistyped
                // email address"): a typo before the @ no list can catch, but
                // the person can, if the step names where the mail went.
                (codeOpen
                    ? Text("It is in the email we sent to \(Text(to).bold()).")
                    : account.mailedAgain(to)
                    ? Text("We sent a new email to \(Text(to).bold()). Tap the magic link in the newest one.")
                    : Text("Tap the magic link in the email we sent to \(Text(to).bold())."))
                    .font(.subheadline).foregroundStyle(Brand.inkSoft)
                    .multilineTextAlignment(.center)
                    .fixedSize(horizontal: false, vertical: true)
            }
            .frame(maxWidth: .infinity)
            .padding(.horizontal, 22)
            .padding(.top, 6)

            // ONE WAY IN AT A TIME (Hidde, 2026-12-30: beside the button the empty
            // field still looked "alsof je dat moet"): the way to the mail stands
            // alone, and the code opens its own step from a line of text.
            if codeOpen { codeField(to) } else if let mail = Self.mailApp {
                Button(mail.label) {
                    step("open_mail")
                    UIApplication.shared.open(mail.url)
                }
                .buttonStyle(SheetButtonStyle(kind: .primary))
                .accessibilityIdentifier("signin-open-mail")
            }

            Button(codeOpen ? "Use the magic link instead" : "Use the code instead") {
                step(codeOpen ? "link_instead" : "code_instead")
                code = ""
                codeOpen.toggle()
                focus = codeOpen ? .code : nil
            }
            .font(.subheadline.weight(.semibold)).foregroundStyle(Brand.moss)
            .frame(minHeight: 44)
            .accessibilityIdentifier("signin-use-code")
            // A second mail that failed to go says so here; on the code's step under the field.
            if !codeOpen { problemLine }

            // For when nothing came: quiet, and together at the foot.
            VStack(spacing: 2) {
                // Where a link that is not in the inbox usually is (Hidde,
                // 2026-11-20, after Guardian-day sign-ups never got in).
                Text("Not there? Look in your spam folder.")
                    .font(.footnote).foregroundStyle(Brand.inkSoft)
                    .multilineTextAlignment(.center)
                    .padding(.bottom, 4)
                footLink("Send another email") {
                    step("mail_again")
                    code = ""
                    codeOpen = false
                    focus = nil
                    Task { await account.sendCode(to: to) }
                }
                .disabled(account.state == .working)
                // Back to the field, the address still in it, as the website's
                // "Use a different address" on the same step.
                footLink("Use a different address") {
                    step("different_address")
                    address = to
                    code = ""
                    codeOpen = false
                    mailedTo = nil
                    suggestionHeldFor = nil
                    emailOpen = true
                    account.useDifferentAddress()
                    focus = .email
                }
                .accessibilityIdentifier("signin-change-address")
            }
            .padding(.top, 20)
        }
        .onAppear { mailedTo = to }
    }

    private func footLink(_ text: LocalizedStringKey, _ go: @escaping () -> Void) -> some View {
        Button(action: go) {
            Text(text).font(.footnote.weight(.semibold)).foregroundStyle(Brand.inkSoft).underline()
                .frame(minHeight: 44).contentShape(.rect)
        }
        .buttonStyle(.plain)
    }

    @ViewBuilder private func codeField(_ to: String) -> some View {
        VStack(spacing: 10) {
            TextField(String("12345678".prefix(Account.codeLength)), text: $code)
                .keyboardType(.numberPad)
                .textContentType(.oneTimeCode)
                .multilineTextAlignment(.center)
                .font(.title2.monospacedDigit().weight(.semibold))
                .focused($focus, equals: .code)
                .padding(.vertical, 14)
                .background(Brand.surfaceMuted, in: .capsule)
                .accessibilityIdentifier("signin-code-field")
                .onChange(of: code) { old, new in
                    // Digits only and no ninth: a code pasted as "1234 5678" or
                    // with a stray space signs in. The eighth digit sends.
                    let digits = String(new.filter(\.isNumber).prefix(Account.codeLength))
                    if digits != new {
                        // A ninth digit put back is the same code: it sends nothing.
                        putBack = digits == old
                        code = digits
                        return
                    }
                    if putBack { putBack = false; return }
                    if digits.count == Account.codeLength { tryCode(to) }
                }
            // Under the field it is about, so the number pad never covers it.
            problemLine
        }
        // Only once there is something to send.
        if !code.isEmpty {
            Button {
                tryCode(to)
            } label: {
                HStack(spacing: 8) {
                    if account.state == .working { ProgressView().tint(.white) }
                    Text("Sign in")
                }
                // The first step's own send button.
                .font(.headline).foregroundStyle(.white)
                .frame(maxWidth: .infinity).frame(height: 52)
                .background(brand, in: .capsule)
            }
            .buttonStyle(.plain)
            .disabled(account.state == .working)
            .accessibilityIdentifier("signin-code-send")
        }
    }

    private func tryCode(_ to: String) {
        guard account.state != .working else { return }
        step("code_tried")
        let tried = code
        Task {
            await account.verify(code: tried, email: to)
            // A REFUSED CODE LEAVES THE FIELD EMPTY (2026-12-17, PostHog, Android: it
            // stayed, so every digit typed after it sent the same wrong code again,
            // nine times in twenty seconds). A short one stays, to be finished.
            if account.problemKind == "code_wrong", code == tried { code = "" }
            await finishIfSignedIn()
        }
    }

    // MARK: - done

    /// SIGNED IN MEANS DONE. No congratulation screen (Hidde, 2026-08-25: "i
    /// dont think this screen adds anything just skip it).
    ///
    /// It said "Your 8 trees are in your account. They are on the website too"
    /// over a button called "Back to the trees", which is a page whose only
    /// content is a claim about something that already happened and a way to
    /// leave. Every app people use closes the sheet and returns them to what
    /// they were doing; the trees being kept is what the sheet PROMISED, and
    /// delivering a promise does not need its own screen.
    ///
    /// The merge still runs, because that is the part that does something: it
    /// pulls back what the account already held. A brief spinner while it does,
    /// and then the sheet is gone.
    private var done: some View {
        VStack(spacing: 14) {
            ProgressView()
                .padding(.vertical, 30)
                .accessibilityLabel("Signing you in")
        }
        .task {
            await finishIfSignedIn()
            // AND THEN THE THING THEY CAME HERE TO DO. A gate turns a tap into
            // a sign-in, and until now it swallowed the tap: press the heart
            // signed out, sign in, and land back on the tree with it unsaved.
            nudge.settle(ranThrough: true)
            // The wall is not presented: it goes when the account is there.
            if !wall { dismiss() }
        }
    }

    // MARK: - shared pieces

    /// No glyph above the headline (Hidde, 2026-10-09: "maybe the tree should
    /// be next to the title or just gone ... it feels a mess"). The reference
    /// this sheet is read off, AllTrails' and Airbnb's, is a title, a line and
    /// the buttons; the oak mark was a leftover from an earlier shape and sat
    /// alone at the top left with nothing to belong to.
    /// CENTRED, like the website's sheet (the measured AllTrails reference in
    /// CONVENTIONS.md) and like the button labels under it. Leading-aligned,
    /// the headline sat beside the close cross and every button label was
    /// centred, so the eye zigzagged (Hidde, 2026-10-09: "vertically something
    /// feels off hierarchy wise between header, subheader, buttons"). The
    /// extra side inset keeps a long headline out from under the cross.
    private var header: some View {
        VStack(spacing: 8) {
            // THE APP'S OWN ICON above the headline, as the website's dialog
            // draws it (56, radius 14, a hairline so the cream tile has an
            // edge on white). Hidde, 2026-10-09, shown that dialog beside the
            // app's sheet: "this looks better ... maybe you can steal of it".
            AppIconTile()
                .padding(.bottom, 16)
            // The brand's display face and ink, as every other heading in the
            // app and the website's dialog (Hidde, 2026-10-08: "the design of
            // the overlay to login is a bit off"). It was the system bold in
            // system colours, the one heading in the app that did not look
            // like ours.
            Text(reason.headline)
                .font(.brand(26, .bold, relativeTo: .title2))
                .foregroundStyle(Brand.ink)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)
            Text(reason.detail)
                .font(.subheadline).foregroundStyle(Brand.inkSoft)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)
        }
        .frame(maxWidth: .infinity)
        .padding(.horizontal, 22)
        .padding(.top, 6)
        // 28 to the first button (the website's number), 24 stays under them.
        .padding(.bottom, 4)
    }

    @ViewBuilder private var problemLine: some View {
        if let p = account.problem {
            Text(p).font(.footnote).foregroundStyle(.red).multilineTextAlignment(.leading)
                .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    /// The privacy line is not small print here, it is part of the offer. The
    /// honest version of it converts better than a vague one, and it is the same
    /// sentence the website has carried since the account track opened.
    /// One line, links inline, which is what every reference sheet carries
    /// under its buttons. The paragraph about what we store went on
    /// 2026-10-01 (Hidde: "do we need this text underneath? less is more");
    /// the privacy notice the line links to says it in full.
    private var footer: some View {
        Text("By continuing you agree to the [Terms](https://ancienttrees.app/terms) and the [Privacy notice](https://ancienttrees.app/privacy).")
            .font(.footnote).foregroundStyle(.secondary)
            .tint(brand)
            .multilineTextAlignment(.center)
            // Takes the height its lines need at the largest text size; without
            // it the line is squeezed under the mail box above (sweep, 2026-12-17).
            .fixedSize(horizontal: false, vertical: true)
            .frame(maxWidth: .infinity)
    }

    private func finishIfSignedIn() async {
        guard account.isSignedIn, merged == nil else { return }
        // Once per sheet, before the merge: the button's own call and the
        // `done` view's call can both arrive while `merged` is still nil.
        if !reported {
            reported = true
            Measure.event("signin_done", ["reason": Self.kind(reason), "from": origin,
                                          "method": method ?? "email"])
        }
        merged = await CloudSync.merge(account: account, saved: saved)
    }

    /// The reason as one plain word for the events, never the tree's or the
    /// person's name it may carry.
    static func kind(_ r: SignInReason) -> String {
        switch r {
        case .general: "general"
        case .keepTree: "keep_tree"
        case .addTree: "add_tree"
        case .feedback: "feedback"
        case .ambassador: "ambassador"
        case .follow: "follow"
        }
    }

    // MARK: - Apple's nonce

    private static func nonce(_ length: Int = 32) -> String {
        let chars = Array("0123456789ABCDEFGHIJKLMNOPQRSTUVXYZabcdefghijklmnopqrstuvwxyz-._")
        var out = ""
        for _ in 0..<length {
            out.append(chars[Int.random(in: 0..<chars.count)])
        }
        return out
    }

    fileprivate static func sha256(_ input: String) -> String {
        SHA256.hash(data: Data(input.utf8)).map { String(format: "%02x", $0) }.joined()
    }
}


/// See the comment at its use in SignInSheet.body: on the floating sheet of
/// iOS 26 the bottom safe-area inset is empty space, on the edge-to-edge
/// sheet of iOS 18 it is where the home indicator lives.
private struct FlushBottomOnFloatingSheet: ViewModifier {
    func body(content: Content) -> some View {
        if #available(iOS 26, *) {
            content.ignoresSafeArea(.container, edges: .bottom)
        } else {
            content
        }
    }
}


/// The icon the home screen shows, read from the bundle so the sheet can never
/// carry a tile that resembles the app's icon without being it (the website's
/// rule for its own tile, CONVENTIONS.md, the app button). The asset catalog
/// only ships an icon set, so this asks Info.plist which file that became.
struct AppIconTile: View {
    /// 56 on the sheet; the wall draws it at 64 (SignInWall.swift).
    var size: CGFloat = 56
    var radius: CGFloat = 14
    private static var image: UIImage? {
        let icons = Bundle.main.infoDictionary?["CFBundleIcons"] as? [String: Any]
        let primary = icons?["CFBundlePrimaryIcon"] as? [String: Any]
        let name = (primary?["CFBundleIconFiles"] as? [String])?.last ?? "AppIcon"
        return UIImage(named: name) ?? UIImage(named: "AppIcon")
    }

    var body: some View {
        if let ui = Self.image {
            Image(uiImage: ui)
                .resizable()
                .frame(width: size, height: size)
                .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
                .overlay {
                    RoundedRectangle(cornerRadius: radius, style: .continuous)
                        .strokeBorder(Brand.ink.opacity(0.1), lineWidth: 1)
                }
                .accessibilityHidden(true)
        }
    }
}


/// ONE REQUEST TO APPLE AT A TIME, WITH ITS OWN NONCE (2026-12-25). Two taps
/// within a second made two requests: Apple refused the second with error 1000,
/// the first one's sheet went on, and its answer was checked against the
/// second one's nonce, so the server refused a person who had just used Face ID.
/// All four phones that did it since build 52 failed with Apple.
struct AppleAsk {
    struct Request: Equatable { let id: Int; let nonce: String; var auto: Bool; let at: Date }
    private(set) var current: Request?
    private var last = 0
    /// How long Apple's sheet may take to come up. After it a tap counts again:
    /// the sheet covers the button, so somebody who can tap it has no sheet,
    /// and a request Apple never answered must not leave a dead button.
    static let opening: TimeInterval = 2

    func isOpening(_ now: Date) -> Bool {
        current.map { now.timeIntervalSince($0.at) < Self.opening } ?? false
    }

    /// Takes the place of an older request, whose answer then counts for nothing.
    mutating func begin(nonce: String, auto: Bool, now: Date) -> Request {
        last += 1
        let r = Request(id: last, nonce: nonce, auto: auto, at: now)
        current = r
        return r
    }

    /// The person tapped, so a failure of the wall's own sheet is now said.
    mutating func wanted() { current?.auto = false }

    /// The request an answer belongs to, once; nil for one that was replaced.
    mutating func finish(_ id: Int) -> Request? {
        guard let r = current, r.id == id else { return nil }
        current = nil
        return r
    }
}

/// Runs Apple's own authorisation sheet for the custom button above. The
/// request is the one SignInWithAppleButton made: name and email, a hashed
/// nonce. A cancel or an error simply leaves the sheet where it was.
@MainActor
final class AppleSignIn: NSObject, ASAuthorizationControllerDelegate,
                         ASAuthorizationControllerPresentationContextProviding {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    var onCredential: ((ASAuthorizationAppleIDCredential, _ nonce: String) -> Void)?
    /// Apple's answer was not a credential. `code` is ASAuthorizationError's
    /// number (1001 is a cancel); `auto` says the wall raised the sheet by
    /// itself, so nobody tapped anything and nothing should be shown.
    var onFailure: ((_ code: Int, _ auto: Bool) -> Void)?
    /// Held until Apple answers: a controller nobody holds can be let go
    /// before its sheet appears, which looks like a button that does nothing.
    private var controller: ASAuthorizationController?
    private var ask = AppleAsk()

    /// True while Apple's sheet is still coming up, and then this tap counts
    /// as the person's own.
    func tappedWhileOpening() -> Bool {
        guard ask.isOpening(Date()) else { return false }
        ask.wanted()
        return true
    }

    /// `auto`: raised by the wall at the first start, not by the button.
    func start(auto: Bool = false, nonce: String) {
        guard !ask.isOpening(Date()) else { return }
        controller?.cancel()
        let id = ask.begin(nonce: nonce, auto: auto, now: Date()).id
        // -apple-fails: Apple answers with its error 1000 at once, as on a
        // phone with no Apple Account, for SignInWallWalk.
        if ProcessInfo.processInfo.arguments.contains("-apple-fails") {
            let code = ASAuthorizationError.unknown.rawValue
            Task { @MainActor in self.report(code, id) }
            return
        }
        let request = ASAuthorizationAppleIDProvider().createRequest()
        // The name as well, which Apple gives ONCE, on the first
        // authorisation, and only if asked (2026-10-02).
        request.requestedScopes = [.fullName, .email]
        request.nonce = SignInSheet.sha256(nonce)
        let controller = Controller(authorizationRequests: [request])
        controller.ask = id
        controller.delegate = self
        controller.presentationContextProvider = self
        self.controller = controller
        controller.performRequests()
    }

    /// Carries its request's number, so an answer finds its own nonce.
    private final class Controller: ASAuthorizationController {
        nonisolated deinit {}  // SheetDragClock in BottomSheet.swift says why
        nonisolated(unsafe) var ask = 0
    }

    nonisolated func authorizationController(controller: ASAuthorizationController,
                                             didCompleteWithAuthorization authorization: ASAuthorization) {
        guard let cred = authorization.credential as? ASAuthorizationAppleIDCredential else { return }
        let id = (controller as? Controller)?.ask ?? 0
        Task { @MainActor in
            guard let r = self.ask.finish(id) else { return }
            self.controller = nil
            self.onCredential?(cred, r.nonce)
        }
    }

    nonisolated func authorizationController(controller: ASAuthorizationController,
                                             didCompleteWithError error: Error) {
        let code = (error as? ASAuthorizationError)?.code.rawValue ?? -1
        let id = (controller as? Controller)?.ask ?? 0
        Task { @MainActor in self.report(code, id) }
    }

    /// A cancel is the person's answer. Anything else is counted (Measure, no
    /// personal data, the error's number only) and, after a TAP, also said
    /// on the screen (2026-12-14: build 51's two code-1000 phones saw a
    /// button that did nothing).
    private func report(_ code: Int, _ id: Int) {
        guard let r = ask.finish(id) else { return }
        controller = nil
        if code != ASAuthorizationError.canceled.rawValue {
            Measure.event("signin_apple_error", ["code": String(code), "auto": r.auto ? "yes" : "no"])
        }
        onFailure?(code, r.auto)
    }

    nonisolated func presentationAnchor(for controller: ASAuthorizationController) -> ASPresentationAnchor {
        MainActor.assumeIsolated {
            UIApplication.shared.connectedScenes
                .compactMap { ($0 as? UIWindowScene)?.keyWindow }
                .first ?? ASPresentationAnchor()
        }
    }
}

/// A box and its words, the whole row the target; still a switch to VoiceOver.
private struct TickRow: ToggleStyle {
    func makeBody(configuration: Configuration) -> some View {
        Button { configuration.isOn.toggle() } label: {
            HStack(spacing: 13) {
                Image(systemName: configuration.isOn ? "checkmark.square.fill" : "square")
                    .resizable().scaledToFit().fontWeight(.light)
                    .foregroundStyle(configuration.isOn ? Brand.moss : Brand.inkSoft.opacity(0.7))
                    .frame(width: 22, height: 22)
                configuration.label
                Spacer(minLength: 0)
            }
            .frame(minHeight: 44)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .accessibilityRepresentation { Toggle(isOn: configuration.$isOn) { configuration.label } }
    }
}
