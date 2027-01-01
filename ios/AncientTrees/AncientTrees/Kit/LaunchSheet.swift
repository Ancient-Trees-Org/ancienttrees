// A sheet a launch argument opens (-people, -contribute, -feedback ...), raised
// once the screen is actually up rather than on its first frame.
//
// Debug scaffolding only, the same family as -tab= and -at=: the screenshot
// sweep and the UI tests cannot tap, so these arguments open the sheet for
// them. They used to do it by starting the sheet's @State at true, which asks
// UIKit to present during the very first layout, while the tab is still being
// built or the page that owns the sheet is still being pushed. UIKit drops a
// presentation made mid-transition without a word, so the sheet simply never
// came. On a quiet desk the transition is over before the request lands; on a
// busy CI runner it is not, and the iOS 18 floor went red twice on 2026-10-13
// (FlowWalk's find-people flows: no "person-follow"; SignedOutWalk: no
// sign-in sheet after -contribute). Reproduced on 2026-10-14 by loading the
// Mac's CPU: the Settings page pushed and on screen, no sheet over it.
//
// So: ask after the screen has appeared, then LOOK whether something is
// presented, and ask again if the request was dropped. A wider timeout in the
// test would not help; the sheet was never coming.
//
// A PAGE COUNTS AS WELL AS A SHEET (2026-12-26). -notifications and -privacy push
// a page, which is never "presented", so this looked, saw nothing, closed the page
// and tried again, eight times, and left it closed: PushWalk.testAfterANoItSaysHow
// tapped a button that was gone (red since 2026-12-22 on every slow runner). A
// stack that grew is an answer too.
//
// NEVER TAKEN BACK WHILE SOMETHING IS STILL MOVING (2027-01-01). Settings itself
// was still sliding in when this asked, and 0.6 s was too short on a busy runner:
// the request was withdrawn halfway through the page's own push, and the stack
// kept a page with nothing on it (PushWalk "no switch for saved", the iOS 18 floor,
// two scheduled runs on 2026-12-31). So it first lets a running transition end,
// and after asking it looks every tenth of a second and only gives up once
// nothing moves.

import SwiftUI
import UIKit

extension View {
    /// Raises `isPresented` when the app was launched with `argument`.
    func launchSheet(_ argument: String, isPresented: Binding<Bool>) -> some View {
        modifier(LaunchSheet(argument: argument, isPresented: isPresented))
    }
}

private struct LaunchSheet: ViewModifier {
    let argument: String
    @Binding var isPresented: Bool

    func body(content: Content) -> some View {
        content.task {
            guard ProcessInfo.processInfo.arguments.contains(argument) else { return }
            await Self.untilStill()
            let pages = Self.pushedPages
            for _ in 0..<8 {
                isPresented = true
                for _ in 0..<15 {
                    try? await Task.sleep(for: .seconds(0.1))
                    if Self.somethingIsPresented || Self.pushedPages > pages || Task.isCancelled { return }
                }
                await Self.untilStill()
                if Self.somethingIsPresented || Self.pushedPages > pages || Task.isCancelled { return }
                // Dropped: the binding still says true and nothing is up.
                // Put it back so the next true is a new request.
                isPresented = false
                try? await Task.sleep(for: .seconds(0.3))
            }
        }
    }

    /// Waits for a push, pop or sheet on its way to finish, ten seconds at most.
    @MainActor private static func untilStill() async {
        func moves(_ vc: UIViewController) -> Bool {
            vc.transitionCoordinator != nil || vc.children.contains(where: moves)
                || (vc.presentedViewController.map(moves) ?? false)
        }
        for _ in 0..<100 {
            try? await Task.sleep(for: .seconds(0.1))
            let busy = UIApplication.shared.connectedScenes
                .compactMap { ($0 as? UIWindowScene)?.keyWindow?.rootViewController }
                .contains(where: moves)
            if !busy || Task.isCancelled { return }
        }
    }

    /// How many pages every navigation stack in the window holds together.
    @MainActor private static var pushedPages: Int {
        func count(_ vc: UIViewController) -> Int {
            ((vc as? UINavigationController)?.viewControllers.count ?? 0) + vc.children.map(count).reduce(0, +)
        }
        return UIApplication.shared.connectedScenes
            .compactMap { ($0 as? UIWindowScene)?.keyWindow?.rootViewController }
            .map(count).reduce(0, +)
    }

    /// Whether any view controller in the window presents something: the
    /// sheet, or the dialog, this argument asked for. Walked down the children
    /// because a tab's or a stack's own controller may be the presenter.
    @MainActor private static var somethingIsPresented: Bool {
        func presents(_ vc: UIViewController) -> Bool {
            vc.presentedViewController != nil || vc.children.contains(where: presents)
        }
        return UIApplication.shared.connectedScenes
            .compactMap { ($0 as? UIWindowScene)?.keyWindow?.rootViewController }
            .contains(where: presents)
    }
}
