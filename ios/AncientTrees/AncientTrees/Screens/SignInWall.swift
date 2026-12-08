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
// THE SHAPE is the cover the app already opened on (HeroCover.swift): the same
// photograph and the same two lines, which now stay, with a white card under
// them holding the sign-in sheet's own steps (SignInSheet, wall mode), so the
// buttons, the email route, the code step and the events are one piece of code
// in two places. Design, side by side with the references:
// drafts/design-2026-12-08-first-launch/.
//
// Off without a release: data/app-switches.json `"signin_wall": false`
// (AppSwitches.signInWall), the way back if App Review holds 5.1.1(v).

import SwiftUI

struct SignInWall: View {
    let photo: UIImage?

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            Spacer(minLength: 0)
            // The cover's promise, the same face, size and colours.
            VStack(alignment: .leading, spacing: 2) {
                Text("Trees worth the walk,")
                    .foregroundStyle(.white)
                Text("wherever you are.")
                    .foregroundStyle(Brand.gold)
            }
            .font(.brand(30, .bold, relativeTo: .title))
            .shadow(color: .black.opacity(0.4), radius: 10, y: 2)
            .padding(.horizontal, 24)
            .padding(.bottom, 24)
            .accessibilityElement(children: .combine)
            .accessibilityAddTraits(.isHeader)

            SignInSheet(reason: .general, wall: true)
                .frame(maxWidth: .infinity)
                .background {
                    UnevenRoundedRectangle(topLeadingRadius: 28, topTrailingRadius: 28, style: .continuous)
                        .fill(Color(.systemBackground))
                        .ignoresSafeArea(edges: .bottom)
                }
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        // The photograph BEHIND the stack, so its size never sets the
        // stack's (a .fill image in the stack pushed the terms off screen).
        .background {
            GeometryReader { geo in
                Group {
                    if let photo {
                        Image(uiImage: photo)
                            .resizable()
                            .aspectRatio(contentMode: .fill)
                    } else {
                        Brand.canopy
                    }
                }
                .frame(width: geo.size.width, height: geo.size.height)
                .clipped()
                .overlay {
                    // Darkest where the words stand, just above the card
                    // (about two thirds down); the card covers the rest.
                    LinearGradient(stops: [
                        .init(color: .clear, location: 0),
                        .init(color: .black.opacity(0.5), location: 0.75),
                        .init(color: .black.opacity(0.6), location: 1),
                    ], startPoint: UnitPoint(x: 0.5, y: 0.3), endPoint: UnitPoint(x: 0.5, y: 0.7))
                }
            }
            .ignoresSafeArea()
            .accessibilityHidden(true)
        }
        .background(Color.black)
    }
}
