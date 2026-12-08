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
    var body: some View {
        VStack(spacing: 0) {
            Spacer(minLength: 24)
            VStack(spacing: 26) {
                AppIconTile(size: 64, radius: 15)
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
            .padding(.horizontal, 28)
            Spacer(minLength: 24)
            SignInSheet(reason: .general, wall: true)
                .frame(maxWidth: .infinity)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .brandGround()
    }
}
