// SWITCHES FROM THE SERVER (Hidde, 2026-11-05: "kunnen we deze vragenlijst uit
// de app halen zonder een release"). Firebase's Remote Config does this; ours
// is one file, data/app-switches.json, sent in /api/version.json as
// `switches`, the call this app already makes on launch (EarlyAdopter reads
// the same feed). Asked again every time the app comes back to the front, so a
// switch turned off reaches a phone within one return.
//
// Nothing is kept on the device (hard rule 11 asks it for what a person does;
// a server's switch is not that, and keeping it would only add a way to be
// stale): until the feed answers, everything is ON, as the website is when the
// file has no key.
import Foundation
import Observation

@MainActor @Observable
public final class AppSwitches {
    public static let shared = AppSwitches()

    /// The Ancient Trees Plus question: the row on a city and in Settings.
    public private(set) var plusAsk = true

    /// THE SIGN-IN WALL at the first start (Hidde, 2026-12-08: "Bouw maar de
    /// harde paywall", read as the login wall; komoot, Polarsteps, Wikiloc and
    /// Outdooractive let nobody in without an account, CONVENTIONS.md
    /// "Signing in at the first start of the app"). On until the feed says
    /// `"signin_wall": false`, which is the way back without a release if
    /// App Review holds 5.1.1(v) against it. -no-wall draws the app without
    /// it, for the walks that test the signed-out controls.
    /// -wall shows it even then, for the sweep's own look at it.
    public private(set) var signInWall = AppSwitches.wallForced || !ProcessInfo.processInfo.arguments.contains("-no-wall")
    private static var wallForced: Bool { ProcessInfo.processInfo.arguments.contains("-wall") }

    /// APPLE'S SHEET RISING WITH THE WALL BY ITSELF: OFF (Hidde, 2026-12-15:
    /// "moeten we niet gewoon de conventie aanhouden", Apple only when somebody
    /// chooses it). Apple's sample raises it unasked only for people who already
    /// have an account. Built the day before and never in a store build; the feed
    /// can still turn it on with `"apple_sheet": true`. -apple-sheet shows it.
    public private(set) var appleSheet = AppSwitches.appleSheet(feed: nil, args: ProcessInfo.processInfo.arguments)
    static func appleSheet(feed: Any?, args: [String]) -> Bool {
        args.contains("-apple-sheet") || (!args.contains("-wall") && (feed as? Bool) ?? false)
    }

    /// THE MAIL BOX on the email sign-up step (Hidde, 2026-12-08, "Ja, bouw
    /// het"; MailConsent.swift). OFF until the feed says `"mail_consent": true`,
    /// the one switch that starts off: the box must never take a yes before the
    /// table that keeps it exists (supabase/mail-consent.sql). -mailbox shows it.
    public private(set) var mailConsent = ProcessInfo.processInfo.arguments.contains("-mailbox")

    /// NOTIFICATIONS (Kit/Push.swift): OFF until the feed says `"push": true`,
    /// because nobody may be asked before the table and Apple's key are there
    /// (supabase/push.sql). -push shows them.
    private(set) var push = Push.forced
    /// push_share: how many accounts in a hundred have them, 0 to 100 (Hidde, 2026-12-21:
    /// "kunnen we voor kleine percentages openzetten"). Which ones: Push.open.
    private(set) var pushShare = 0
    /// push_trees_share and push_trees_langs: who also hears about trees to visit, and so
    /// sees "Tree suggestions" (Hidde, 2026-12-22: "deze boom dingen eerst testen"; Push.trees).
    private(set) var pushTreesShare = 0
    private(set) var pushTreesLangs = ["en"]

    /// A 3000 PIXEL COPY of each photograph (Kit/LargePhotos.swift): OFF until the
    /// feed says so, then for this many accounts in a hundred, 0 being our own alone.
    /// -large-photos draws the switch on, for a test account before the feed says so.
    private static var largeForced: Bool { ProcessInfo.processInfo.arguments.contains("-large-photos") }
    private(set) var largePhotos = AppSwitches.largeForced
    private(set) var largePhotosShare = 0

    /// How many digits the code in the sign-in mail has ("code_length" in the feed):
    /// the one at which the field sends by itself. Eight until the feed says six.
    public private(set) var codeLength = 8
    static func codeLength(feed: Any?) -> Int {
        guard let n = feed as? Int, (6...8).contains(n) else { return 8 }
        return n
    }

    /// This install answered the Plus question, so its rows go (Hidde,
    /// 2026-11-05: "ja dit mag je wel lokkaal opslaan"; data/cross-device.json
    /// plus.answered.v1). The one flag here that is the device's, not the
    /// server's.
    public private(set) var plusAnswered = UserDefaults.standard.bool(forKey: "plus.answered.v1")

    /// Show the Plus question: switched on and not yet answered here.
    public var showPlus: Bool { plusAsk && !plusAnswered }

    public func markPlusAnswered() {
        plusAnswered = true
        UserDefaults.standard.set(true, forKey: "plus.answered.v1")
    }

    public func refresh() async {
        // -plusoff draws the app as a switched-off feed would, for a look
        // without touching the server.
        if ProcessInfo.processInfo.arguments.contains("-plusoff") { plusAsk = false; return }
        guard let (data, _) = try? await Net.data(from: Feed.version),
              let j = try? JSONSerialization.jsonObject(with: data) as? [String: Any],
              let s = j["switches"] as? [String: Any] else { return }
        plusAsk = (s["plus_ask"] as? Bool) ?? true
        mailConsent = ProcessInfo.processInfo.arguments.contains("-mailbox") || ((s["mail_consent"] as? Bool) ?? false)
        push = Push.forced || ((s["push"] as? Bool) ?? false)
        pushShare = (s["push_share"] as? Int) ?? 0
        pushTreesShare = (s["push_trees_share"] as? Int) ?? 0
        pushTreesLangs = (s["push_trees_langs"] as? [String]) ?? ["en"]
        largePhotos = Self.largeForced || ((s["large_photos"] as? Bool) ?? false)
        largePhotosShare = (s["large_photos_share"] as? Int) ?? 0
        codeLength = Self.codeLength(feed: s["code_length"])
        appleSheet = Self.appleSheet(feed: s["apple_sheet"], args: ProcessInfo.processInfo.arguments)
        if Self.wallForced {
            signInWall = true
        } else if !ProcessInfo.processInfo.arguments.contains("-no-wall") {
            signInWall = (s["signin_wall"] as? Bool) ?? true
        }
    }
}
