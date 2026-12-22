// THE FIRST START ASKS FOR AN ACCOUNT, and nothing opens without one (Hidde,
// 2026-12-08: "Bouw maar de harde paywall", "als je toch al de app downloadt,
// is het niet heel gek om een accountje te maken"; one in ten phones signed in
// when it was optional, PostHog, installs since 2026-11-15).
//
// The convention, looked up the same day (CONVENTIONS.md, "Signing in at the
// first start of the app"): komoot, Polarsteps, Wikiloc and Outdooractive open
// on a photograph with the sign-in buttons and no way past them; only AllTrails
// keeps one tab open. The website stays open, as theirs do.
//
// THE SHAPE, option B of drafts/design-2026-12-08-first-launch/ontwerp.html
// (Hidde, 2026-12-08: "mijn voorkeur gaat naar optie B rustig voor nu"): the
// komoot and AllTrails screen. The app's icon and the promise in the middle of
// the ground, the sign-in sheet's own steps (SignInSheet, wall mode: buttons,
// email route, code step, events) at the foot. No photograph, no cross.
//
// Off without a release: data/app-switches.json `"signin_wall": false`
// (AppSwitches.signInWall), the way back if App Review holds 5.1.1(v).

import SwiftUI

struct SignInWall: View {
    @State private var emailShown = false
    @State private var codeShown = false

    private var promise: some View {
        VStack(spacing: 2) {
            Text("Trees worth the walk,")
                .foregroundStyle(Brand.ink)
            Text("wherever you are.")
                .foregroundStyle(Brand.moss)
        }
        .font(.brand(30, .bold, relativeTo: .title))
        .multilineTextAlignment(.center)
        .accessibilityElement(children: .combine)
        .accessibilityAddTraits(.isHeader)
    }

    var body: some View {
        VStack(spacing: 0) {
            if !codeShown {
            // WHEN THE SCREEN IS TOO SHORT, the top steps down, never the
            // buttons or the terms: at the largest text size on an iPhone SE
            // the wall stood 85 points taller than the screen, the icon cut
            // off at the top and the Privacy link at the foot (sweep,
            // 2026-12-18). The sign-in part is sized first (its priority
            // below); the top gets what is left, centred in it as the two
            // spacers did, and shows the most that fits: icon, promise and
            // line, icon and promise, the promise alone, or nothing. At ordinary sizes the first.
            ViewThatFits(in: .vertical) {
                VStack(spacing: 26) {
                    AppIconTile(size: 64, radius: 15)
                    VStack(spacing: 12) {
                        promise
                        // What it is for, adding included (Hidde, 2026-12-22).
                        Text("Find old trees nearby and add your own.")
                            .font(.callout).foregroundStyle(Brand.inkSoft)
                            .multilineTextAlignment(.center)
                    }
                }
                VStack(spacing: 26) {
                    AppIconTile(size: 64, radius: 15)
                    promise
                }
                promise
                Color.clear.frame(height: 0)
            }
            .padding(.horizontal, 28)
            .padding(.vertical, 24)
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            }
            SignInSheet(reason: .general, wall: true, emailShown: $emailShown, codeShown: $codeShown)
                .frame(maxWidth: .infinity)
                .layoutPriority(1)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        // THE EMAIL STEP'S WAY BACK, where iOS puts back on a full screen: the
        // chevron top left, as the navigation bar draws it (TreeDetail's draft
        // back). Brings Apple and Google again.
        .overlay(alignment: .topLeading) {
            if emailShown {
                Button {
                    SignInSheet.wallStep("email_back")
                    withAnimation(.snappy) { emailShown = false }
                } label: {
                    Image(systemName: "chevron.left")
                        .font(.system(size: 20, weight: .semibold))
                        .foregroundStyle(Brand.ink)
                        .frame(width: 44, height: 44)
                        .contentShape(.rect)
                }
                .buttonStyle(.plain)
                .padding(.leading, 8)
                .accessibilityLabel("Back")
                .accessibilityIdentifier("signin-email-back")
                .transition(.opacity)
            }
        }
        .brandGround()
    }
}
