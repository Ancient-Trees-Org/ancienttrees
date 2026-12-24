// Asking for an App Store review, the same restraint as Nudge.swift but for
// a different ask.
//
// Convention: Apple's own developer guidance says to use the native
// SKStoreReviewController prompt (never a homemade rating screen) and to ask
// once somebody has shown engagement, at a pause rather than mid-task. Never
// from a button and never on launch. No question of our own in front of it
// since 2026-12-24 (Hidde: "Haal hem weg"); see ReviewAsk below and
// CONVENTIONS.md.
//
// WHAT COUNTS AS ENGAGEMENT CHANGED ON 2026-09-04, on Hidde's ruling:
// "afgevinkte bomen is wel te lang - ik denk naar 3 bomen bekeken in de
// app". The first version counted trees TICKED OFF, which is the strongest
// signal there is and also the rarest: a tick means somebody stood in front
// of a trunk with a camera, so three of them is weeks of walking, and the
// ask would have reached almost nobody. Three trees LOOKED AT is a bar
// every interested person clears in one sitting, and it is still engagement
// rather than a launch counter.
//
// Two moments ask, because the counter and the moment are different things.
// Closing a tree page is the pause: the reader finished something and is
// back on a list. Ticking a tree off is the payoff, described in
// CollectSheet's own comment as "the app's job at that exact second".
// Whichever comes first wins, and both share one lifetime cap.
//
// Three escalating milestones, each asked at most once, at least a week
// apart, three asks in the phone's lifetime.

import Foundation
import Observation
import SwiftUI
import StoreKit

@MainActor
@Observable
public final class ReviewPrompt {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    private let defaults: UserDefaults
    // v2: the milestone numbers used to mean trees ticked and now mean trees
    // seen, so an early tester's fired set would silence an ask it never
    // actually made under the new rule.
    private let firedKey = "reviewPrompt.fired.v2"
    private let lastKey = "reviewPrompt.last.v2"
    private let seenKey = "reviewPrompt.seen.v1"
    private let yesKey = "reviewPrompt.yes.v1"
    private let maxAsks = 3
    private let quietDays = 7.0
    /// After a "Yes" to the question builds up to 1.0.8 asked first: silent
    /// until a NEWER version and this many days.
    static let yesQuietDays = 120.0
    private let version: String
    private let suppressedOverride: Bool?

    /// Set the moment a milestone is reached; the ROOT view watches this and
    /// performs the system ask. It lives there rather than in the screen that
    /// noticed, because the screen that notices is usually the one going
    /// away: a tree page asks on the way out, and a view that is leaving the
    /// hierarchy is a bad place from which to present anything.
    public var pending = false

    /// Ordered so the first unfired, met threshold wins. Named rather than
    /// indexed so a milestone stays stable if the list ever grows.
    static let milestones: [(name: String, count: Int)] = [
        ("first", 3), ("second", 10), ("third", 25),
    ]

    private var fired: Set<String> {
        get { Set(defaults.stringArray(forKey: firedKey) ?? []) }
        set { defaults.set(Array(newValue), forKey: firedKey) }
    }
    private var last: Date? {
        get { defaults.object(forKey: lastKey) as? Date }
        set { defaults.set(newValue, forKey: lastKey) }
    }

    /// The trees this phone has opened, by id. A SET rather than a tally
    /// because "three trees" means three different ones: opening the same
    /// yew three times is one tree looked at three times, and a counter
    /// cannot tell those apart.
    private var seen: Set<String> {
        get { Set(defaults.stringArray(forKey: seenKey) ?? []) }
        set { defaults.set(Array(newValue), forKey: seenKey) }
    }

    public var seenCount: Int { seen.count }

    /// The version and day somebody said "Yes" to the question older builds
    /// asked (up to 1.0.8), until the one ask after it. Nothing writes it any
    /// more; it is still read so those people are not asked again too soon.
    private var yes: (version: String, date: Date)? {
        get {
            guard let d = defaults.dictionary(forKey: yesKey),
                  let v = d["version"] as? String, let t = d["date"] as? Date else { return nil }
            return (v, t)
        }
    }

    public init(defaults: UserDefaults = .standard, suppressed: Bool? = nil, version: String? = nil) {
        self.defaults = defaults
        self.suppressedOverride = suppressed
        self.version = version
            ?? Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? ""
        if ProcessInfo.processInfo.arguments.contains("-reset-collection") {
            defaults.removeObject(forKey: firedKey)
            defaults.removeObject(forKey: lastKey)
            defaults.removeObject(forKey: seenKey)
            defaults.removeObject(forKey: yesKey)
        }
    }

    /// Off whenever a test runner is attached, so no UI test can forget to
    /// suppress a real system dialog, plus an explicit flag for symmetry
    /// with Nudge's `-no-nudge`.
    private var suppressed: Bool {
        if let suppressedOverride { return suppressedOverride }
        return ProcessInfo.processInfo.environment["XCTestConfigurationFilePath"] != nil
            || ProcessInfo.processInfo.arguments.contains("-no-review-prompt")
    }

    /// Record that a tree page was opened. Stops recording once the last
    /// milestone is behind us, so this never grows past ~25 ids in defaults:
    /// nothing above the highest threshold can change any decision.
    public func saw(_ treeId: String) {
        guard let ceiling = Self.milestones.last?.count, seen.count < ceiling else { return }
        var s = seen
        s.insert(treeId)
        seen = s
    }

    /// The pure decision, kept apart from `suppressed` so its milestone,
    /// quiet-period and lifetime-cap logic can be unit tested without the
    /// XCTest guard silencing every call.
    static func milestone(for total: Int, fired: Set<String>, last: Date?, now: Date,
                           maxAsks: Int, quietDays: Double) -> String? {
        guard fired.count < maxAsks else { return nil }
        if let last, now.timeIntervalSince(last) < quietDays * 86_400 { return nil }
        return milestones.first { total >= $0.count && !fired.contains($0.name) }?.name
    }

    /// After a "Yes", the one later ask: a different version than the one
    /// they said yes on, and at least `yesQuietDays` since.
    static func asksAgainAfterYes(yesVersion: String, yesDate: Date, version: String, now: Date,
                                  quietDays: Double = yesQuietDays) -> Bool {
        version != yesVersion && now.timeIntervalSince(yesDate) >= quietDays * 86_400
    }

    /// Called at a pause: a tree page closing, or a tree just ticked off.
    /// Sets `pending` when a new milestone is reached and conditions allow
    /// it, which is the root's cue to make the system ask. Returns the same
    /// answer for a caller that wants to know.
    @discardableResult
    public func consider(now: Date = Date()) -> Bool {
        guard !suppressed else { return false }
        if let yes {
            guard Self.asksAgainAfterYes(yesVersion: yes.version, yesDate: yes.date,
                                         version: version, now: now) else { return false }
            defaults.removeObject(forKey: yesKey)
            last = now
            pending = true
            return true
        }
        guard let name = Self.milestone(for: seen.count, fired: fired, last: last, now: now,
                                         maxAsks: maxAsks, quietDays: quietDays) else {
            return false
        }
        var f = fired
        f.insert(name)
        fired = f
        last = now
        pending = true
        return true
    }
}

/// THE ONE PLACE THE SYSTEM DIALOG IS ASKED FOR. The screens that notice a
/// milestone only raise `pending`, because the screen that notices is
/// usually the one going away: a tree page asks on the way out, and a view
/// leaving the hierarchy is a bad place to present anything from. This sits
/// on the root, which is always on screen, so the ask always lands.
///
/// A ViewModifier rather than an `onChange` written inline on the root:
/// ContentView's body is already at the edge of what the Swift type checker
/// will take, and adding one generic closure to that chain tipped it into
/// "unable to type-check this expression in reasonable time".
///
/// NO QUESTION FIRST, since 2026-12-24 (Hidde: "Haal hem weg"). From 2026-10-06
/// our own "Are you enjoying Ancient Trees?" came before Apple's dialog, and
/// only a Yes reached it. Apple's rules name "filtered" feedback among the ways
/// to be expelled (section 3), Google's in-app review guide asks for no question
/// at all, and it brought next to no feedback. Feedback has its own row in
/// Settings.
struct ReviewAsk: ViewModifier {
    let prompt: ReviewPrompt
    @Environment(\.requestReview) private var requestReview

    /// How long after a pause the ask waits, so the page that noticed has
    /// finished leaving: asked while a tree page is still sliding away, iOS
    /// may drop it (release walk 2026-11-26).
    static let settle: Duration = .milliseconds(800)

    func body(content: Content) -> some View {
        content
            .onChange(of: prompt.pending) { _, now in
                guard now else { return }
                prompt.pending = false
                Task { @MainActor in
                    try? await Task.sleep(for: Self.settle)
                    requestReview()
                }
            }
    }
}

extension View {
    func reviewAsk(_ prompt: ReviewPrompt) -> some View { modifier(ReviewAsk(prompt: prompt)) }
}
