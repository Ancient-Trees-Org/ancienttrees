// The way back, after somebody has already said no.
//
// Convention: Apple Maps, driven with location revoked rather than read about,
// and AllTrails' own dialog from Hidde's phone. CONVENTIONS.md carries the
// entry, the screenshots and the sources. The shape, in four parts:
//
// 1. The title says what the app CANNOT DO WELL and names the feature. Never
//    "you denied permission" and never the name of the permission itself.
//    Apple: "Maps works best with Location Services turned on." AllTrails:
//    "tijdens het navigeren".
// 2. The body lists what they are missing, in features rather than plumbing.
// 3. Two buttons, and the second one is a real choice with a name. Apple's is
//    "Keep Location Services Off" rather than "Cancel", so declining twice is
//    a decision somebody makes instead of a dialog they escape.
// 4. THE PATH, in one line under the buttons, which is the half neither
//    reference does and the half Hidde asked for.
//
// Why the path line exists at all, since openSettingsURLString is supposed to
// land on our own page in Settings: measured on 2026-08-30 it did not. Somebody
// tapping "Don't Allow" and then our chip landed on the ROOT of Settings, and
// the toggle lives four steps away at Settings > Apps > Ancient Trees >
// Location, under an "Apps" row most of a screen down. A real App Store install
// may well behave better, and we cannot tell which phone will do which, so the
// line costs one row of small type and removes the whole question.
//
// It is deliberately ONE LINE and not a numbered tutorial with pictures. Apple
// moves these screens (apps moved under "Apps" in iOS 26), and an illustrated
// walkthrough is wrong the day that happens while a single line still reads as
// roughly where to look.

import SwiftUI
import UIKit

/// Which permission, and everything the sheet says about it.
///
/// One type rather than three sheets, because the difference between them is
/// four strings and the shape is the part that must not drift.
enum Permission: String, Identifiable {
    case location
    /// Location refused, met at the camera while adding a tree (Hidde, 2026-12-28):
    /// the same switch, said for this task, with placing it by hand as the way on.
    case treePlace
    case camera
    case photos
    case notifications

    var id: String { rawValue }

    /// What the app cannot do well. Never the name of the permission.
    var title: String {
        switch self {
        case .location: return String(localized: "Ancient Trees works best with your location turned on")
        case .treePlace: return String(localized: "Put the tree in the right place")
        case .camera:   return String(localized: "Ancient Trees needs the camera to photograph a tree")
        case .photos:   return String(localized: "Ancient Trees needs your photos to place a tree on the map")
        case .notifications: return String(localized: "Turn on notifications in Settings")
        }
    }

    /// The features, not the plumbing.
    var body: String {
        switch self {
        case .location:
            return String(localized: "You will see the old trees nearest you and how far each one is, and the map opens where you are standing.")
        case .treePlace:
            return String(localized: "With your location on, the tree lands on the map where you take the photo.")
        case .camera:
            return String(localized: "You can photograph the tree in front of you and add it to your collection. You can still pick a photograph you already took.")
        case .photos:
            return String(localized: "We can read where and when a photograph was taken, so the tree lands in the right place. You can still place the pin yourself.")
        // iOS's own words for the switch (Signal names it too, CONVENTIONS.md "After a no").
        case .notifications:
            return String(localized: "Open Settings and turn on “Allow Notifications”.", comment: "Allow Notifications: exactly as iOS names the switch in your language")
        }
    }

    /// Named, so declining is a decision rather than an escape.
    ///
    /// The camera's is not a decline at all, it is the way on. Hidde,
    /// 2026-08-30: the camera button must raise this message rather than
    /// silently opening the gallery, and once it does, the gallery is the
    /// obvious second button. Apple's rule that the second button is a real
    /// named choice is better served by naming the route than by naming the
    /// refusal.
    /// None for notifications: the cross closes it, as our question does (Hidde,
    /// 2026-12-18, on "Keep notifications off": "deze titel begrijp ik niet").
    var decline: String? {
        switch self {
        case .location: return String(localized: "Keep location off")
        case .treePlace: return String(localized: "Place it on the map myself")
        case .camera:   return String(localized: "Choose a photo instead")
        case .photos:   return String(localized: "Keep photos off")
        case .notifications: return nil
        }
    }

    /// The row to look for once Settings opens.
    var path: String {
        switch self {
        case .location, .treePlace: return String(localized: "Settings › Apps › Ancient Trees › Location")
        case .camera:   return String(localized: "Settings › Apps › Ancient Trees › Camera")
        case .photos:   return String(localized: "Settings › Apps › Ancient Trees › Photos")
        case .notifications: return String(localized: "Settings › Apps › Ancient Trees › Notifications")
        }
    }

    var identifier: String {
        switch self {
        case .location: return "permission-recovery-location"
        case .treePlace: return "permission-recovery-tree-place"
        case .camera:   return "permission-recovery-camera"
        case .photos:   return "permission-recovery-photos"
        case .notifications: return "permission-recovery-notifications"
        }
    }
}

extension Permission {
    /// The step before the camera when a new tree's place would be lost: location
    /// refused, and nothing else says where it stands. Apple's guideline 5.1.1(iv)
    /// forbids making it a wall, so its second button places the tree by hand. A
    /// photo from the library never gets it: that phone may be at home by now.
    static func treePlaceStep(denied: Bool, placeKnown: Bool) -> Bool { denied && !placeKnown }
}

struct PermissionRecovery: View {
    let permission: Permission
    /// Run when the second button is tapped, for the case where that button is
    /// a route on rather than a refusal. Nil means it only dismisses.
    var onDecline: (() -> Void)? = nil
    /// Run as Settings opens, so the screen can carry on once they are back.
    var onSettings: (() -> Void)? = nil
    @Environment(\.dismiss) private var dismiss

    /// The one sheet (Kit/BrandSheet.swift, 2026-10-10): it had its own
    /// title weight, a fourth green button and a fixed height of 340.
    private var icon: String {
        switch permission {
        case .location, .treePlace: "location"
        case .camera: "camera"
        case .photos: "photo.on.rectangle"
        case .notifications: "bell"
        }
    }

    var body: some View {
        BrandSheet(
            icon: icon,
            title: permission.title,
            message: permission.body,
            buttons: [
                .primary(permission == .treePlace ? String(localized: "Turn on location") : String(localized: "Open Settings"), id: "permission-open-settings") {
                    if let u = URL(string: permission == .notifications
                        ? UIApplication.openNotificationSettingsURLString : UIApplication.openSettingsURLString) {
                        UIApplication.shared.open(u)
                    }
                    onSettings?()
                    dismiss()
                },
            ] + (permission.decline.map { [.quiet($0, id: "permission-decline") { dismiss(); onDecline?() }] } ?? []),
            // The path, under the buttons. Small, secondary, and present
            // whether or not Settings happens to land on our page.
            footnote: permission.path)
        .accessibilityIdentifier(permission.identifier)
    }
}
