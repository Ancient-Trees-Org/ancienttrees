// NOTIFICATIONS (Hidde, 2026-12-17: "Ja, via Google", "Ja, bewaar die").
// The design and every ruling: drafts/push-notifications-proposal-2026-12.md.
// The server's half: supabase/push.sql (tables, functions) and
// scripts/push_send.py (who is told what, the caps, the words).
//
// THE CONVENTION. Apple: ask in a context that makes the reason clear, never at
// launch. So our own sheet
// comes first, once somebody is signed in, and Apple's question only after
// a tap on its button: closing ours must not spend the one chance iOS gives. Three
// moments, each once per account and kept on the account (asked_why): the first tree
// page, a saved tree, a tree you added (Why below). One yes turns every kind on.
//
// NOTHING IS KEPT ON THE PHONE (hard rule 11). The switches live on the
// account; the phone's code (Apple's device token) is asked for again at every
// launch, as Apple advises, and handed to the server.
//
// Off everywhere until the feed says `"push": true`, and then for `push_share`
// accounts in a hundred, ours always (data/app-switches.json).
// -push draws it for the sweep; with -signed-in nothing is asked of the server.
import CoreLocation
import Foundation
import Observation
import SwiftUI
import UIKit
import UserNotifications

@MainActor @Observable
final class Push: NSObject {
    static let shared = Push()

    /// What the account keeps, a column each (supabase/push.sql).
    enum Kind: String, CaseIterable { case tree_live, saved_photo, nearby, reactions, followers, following }

    /// The switches on the page: four for the six columns (Hidde, 2026-12-22, "Ja, bouw
    /// het", on the calm version: Polarsteps' switch per kind was "ook heel rommelig").
    /// The columns stay apart, so a switch can be split later without asking anybody again.
    enum Topic: String, CaseIterable, Identifiable {
        case yours, saved, following, trees
        var id: String { rawValue }
        var kinds: [Kind] {
            switch self {
            case .yours: [.tree_live, .reactions]
            case .saved: [.saved_photo]
            case .following: [.followers, .following]
            case .trees: [.nearby]
            }
        }
        var title: String {
            switch self {
            case .yours: String(localized: "Your trees and photos", comment: "notification switch: your tree is on the map, somebody liked your photo or left a note")
            case .saved: String(localized: "Saved trees", comment: "notification switch: somebody photographed a tree you saved")
            case .following: String(localized: "push-switch.following", defaultValue: "Following", comment: "notification switch: new followers, and photos by people you follow")
            case .trees: String(localized: "Tree suggestions", comment: "notification switch: now and then a tree worth visiting")
            }
        }
        var symbol: String {
            switch self {
            case .yours: "heart"
            case .saved: "bookmark"
            case .following: "person.2"
            case .trees: "tree"
            }
        }
    }

    /// The switches this account sees: no switch for messages it never gets.
    var topics: [Topic] { Topic.allCases.filter { $0 != .trees || trees } }
    /// Does this account hear about trees to visit? The sender's own rule (push_send.py
    /// hears_trees, held_out, tree_langs). -push-trees draws it.
    var trees: Bool {
        if Self.faked { return ProcessInfo.processInfo.arguments.contains("-push-trees") }
        let s = AppSwitches.shared
        return Self.hearsTrees(bucket, held: held, share: s.pushTreesShare, langs: s.pushTreesLangs, lang: Self.lang)
    }
    nonisolated static func hearsTrees(_ bucket: Int, held: Bool, share: Int, langs: [String], lang: String) -> Bool {
        !held && within(bucket, share) && langs.contains(String(lang.prefix(2)).lowercased())
    }
    private static var lang: String { Bundle.main.preferredLocalizations.first ?? "en" }
    /// The one in ten that hears nothing about trees, so we can see whether they help.
    private var held = false

    /// A switch is on while anything under it is.
    func isOn(_ topic: Topic) -> Bool { on.map { on in topic.kinds.contains { on[$0] == true } } ?? true }

    /// Nil until the server answered, so a switch never shows a guess.
    private(set) var on: [Kind: Bool]?
    /// This account's number, 0 to 99, always the same; -1 for our own accounts, so
    /// a share of 0 is us alone (supabase/push.sql push_state). 100: not known yet.
    private(set) var bucket = 100
    /// Has this account got notifications yet? The one question every screen asks.
    var open: Bool { AppSwitches.shared.push && (Self.forced || Self.within(bucket, AppSwitches.shared.pushShare)) }
    nonisolated static func within(_ bucket: Int, _ share: Int) -> Bool { bucket < share }
    /// The server's word on whether to ask this account at all.
    private(set) var mayAsk = false
    /// The moments this account was asked at. Nil: the server does not keep them yet
    /// (supabase/push.sql before 2026-12-28), and then only the general question comes.
    private(set) var askedWhy: Set<String>?
    /// What was just saved or added, waiting for its question. In memory only.
    private(set) var pending: Pending?
    struct Pending: Equatable { let why: Why; let tree: String; let place: String }

    /// WHEN WE ASK (Hidde, 2026-12-28: "ja en eventueel een derde kans", "na het uploaden
    /// van een boom"). Of 264 people 74% closed the one question and it never came back,
    /// while 5 of 16 who had already saved or added a tree said yes, against 25 of 239.
    enum Why: String { case first, saved, added }

    /// Which question may come now; what was just done goes before the general one.
    nonisolated static func due(ask: Bool, asked: Set<String>?, pending: Why?) -> Why? {
        if let pending, let asked, !asked.contains(pending.rawValue) { return pending }
        return ask ? .first : nil
    }
    var due: Why? { Self.due(ask: mayAsk, asked: askedWhy, pending: pending?.why) }

    /// A tree was saved or added by hand (never by a sync).
    func did(_ why: Why, _ tree: String, _ place: String = "") {
        guard askedWhy?.contains(why.rawValue) == false, status == .notDetermined else { return }
        // The test account's walk saves trees for real (SignedInRoundTrip): no question over it.
        guard ProcessInfo.processInfo.environment["AT_TEST_SESSION"] == nil else { return }
        pending = Pending(why: why, tree: tree, place: place)
    }
    /// -pushask=saved, -pushask=added: that question at once, for a picture of it.
    static let shows: Pending? = ProcessInfo.processInfo.arguments.lazy
        .compactMap { $0.hasPrefix("-pushask=") ? Why(rawValue: String($0.dropFirst(9))) : nil }.first
        .map { $0 == .saved ? .init(why: $0, tree: "The Totteridge Yew", place: "London") : .init(why: $0, tree: "Plane in Amsterdam", place: "") }
    /// The save was taken back before its question came.
    func undid(_ why: Why) { if pending?.why == why { pending = nil } }

    /// What iOS says about this app's notifications.
    private(set) var status: UNAuthorizationStatus = .notDetermined
    /// A tapped notification waiting for the catalogue (ContentView opens it).
    var tapped: String?

    private var token: String?
    /// Roughly where this phone is, for "Tree suggestions" and nothing else (Hidde,
    /// 2026-12-18). Rounded here, so the exact spot never leaves the phone; one
    /// per account, the last one. Location refused: what we had is wiped.
    private enum Spot: Equatable { case unknown, refused, at(Double, Double) }
    private var spot = Spot.unknown
    private var told = Spot.unknown
    private weak var account: Account?

    static var forced: Bool { ProcessInfo.processInfo.arguments.contains("-push") }
    private static var faked: Bool { forced && ProcessInfo.processInfo.arguments.contains("-signed-in") }
    /// -pushfirst: an account that was never asked, so the question comes by itself.
    private static var first: Bool { ProcessInfo.processInfo.arguments.contains("-pushfirst") }
    var allowed: Bool { [.authorized, .provisional, .ephemeral].contains(status) }

    /// Before the app has finished launching, or the tap that opened it is lost.
    func start() { UNUserNotificationCenter.current().delegate = self }

    /// WHO JUST SIGNED IN SEES A TREE FIRST (Hidde, 2026-12-23: "is dit slim ... veel
    /// vragen"). Since when, until they close their first tree page or come back an hour
    /// later. Nil for everybody else, so an account from before the update is asked at
    /// once. In memory only: a new start of the app is a second opening.
    private(set) var arrivedAt: Date? = faked && ProcessInfo.processInfo.arguments.contains("-pushnew") ? .now : nil
    func arrived() { arrivedAt = .now }
    func leftATree() { arrivedAt = nil }
    nonisolated static func stillNew(_ since: Date?, now: Date) -> Bool {
        since.map { now.timeIntervalSince($0) < 3600 } ?? false
    }

    /// At launch, on every return, and on a sign-in.
    func refresh(_ account: Account) async {
        if !Self.stillNew(arrivedAt, now: .now) { arrivedAt = nil }
        self.account = account
        guard AppSwitches.shared.push else { return }
        status = await UNUserNotificationCenter.current().notificationSettings().authorizationStatus
        if Self.faked && ProcessInfo.processInfo.arguments.contains("-pushdenied") { status = .denied }
        if Self.faked { if on == nil { on = Dictionary(uniqueKeysWithValues: Kind.allCases.map { ($0, true) }); mayAsk = Self.first; askedWhy = [] }; return }
        // Signed out, also when the session ended while the app was closed: quiet.
        guard account.isSignedIn else { on = nil; mayAsk = false; askedWhy = nil; pending = nil; bucket = 100; UIApplication.shared.unregisterForRemoteNotifications(); return }
        guard let access = await account.freshToken() else { return }
        if let got = await Self.state(access) { on = got.on; mayAsk = got.ask; bucket = got.bucket; held = got.held; askedWhy = got.asked }
        if allowed && open { UIApplication.shared.registerForRemoteNotifications() }
    }

    /// What the phone knows about where it is, while the app is open. No fix yet
    /// says nothing, so the last place stays.
    func here(_ at: (lat: Double, lng: Double)?, _ leave: CLAuthorizationStatus) {
        switch leave {
        case .authorizedWhenInUse, .authorizedAlways: if let at { let r = Self.rough(at); spot = .at(r.lat, r.lng) }
        default: spot = .refused
        }
        Task { await tellSpot() }
    }

    /// A tenth of a degree, about ten kilometres.
    nonisolated static func rough(_ at: (lat: Double, lng: Double)) -> (lat: Double, lng: Double) {
        ((at.lat * 10).rounded() / 10, (at.lng * 10).rounded() / 10)
    }

    /// Only once the account has this phone's code, and only for who hears about trees
    /// with the switch on: nobody else's place is kept.
    private func tellSpot() async {
        guard token != nil, spot != told, spot != .unknown, trees, on?[.nearby] == true else { return }
        let now = spot
        told = now
        let body: [String: Any] = if case .at(let lat, let lng) = now { ["p_lat": lat, "p_lng": lng] }
                                  else { ["p_lat": NSNull(), "p_lng": NSNull()] }
        if !(await call("set_push_place", body)) { told = .unknown }
    }

    private static func state(_ access: String) async -> (on: [Kind: Bool], ask: Bool, bucket: Int, held: Bool, asked: Set<String>?)? {
        let r = Supa.request("/rest/v1/rpc/push_state", token: access, body: [String: Any]())
        guard let (data, resp) = try? await Net.data(for: r),
              (resp as? HTTPURLResponse)?.statusCode == 200,
              let j = try? JSONSerialization.jsonObject(with: data) as? [String: Any] else { return nil }
        return parse(j)
    }

    nonisolated static func parse(_ j: [String: Any]) -> (on: [Kind: Bool], ask: Bool, bucket: Int, held: Bool, asked: Set<String>?) {
        (Dictionary(uniqueKeysWithValues: Kind.allCases.map { ($0, (j[$0.rawValue] as? Bool) ?? true) }),
         (j["ask"] as? Bool) ?? false, (j["bucket"] as? Int) ?? 100, (j["held"] as? Bool) ?? false,
         (j["asked"] as? [String]).map(Set.init))
    }

    /// One switch: shown at once, put back when the account refuses.
    func set(_ topic: Topic, _ value: Bool) async {
        let before = on
        for k in topic.kinds { on?[k] = value }
        if Self.faked { return }
        guard await call("set_push", Dictionary(uniqueKeysWithValues: topic.kinds.map { ("p_\($0.rawValue)", value) })) else { on = before; return }
        Measure.event("push-switch", ["kind": topic.rawValue, "on": value ? "yes" : "no"])
        // Off: the account forgot the place (supabase/push.sql). On: it gets it again.
        if topic == .trees { told = .unknown; await tellSpot() }
    }

    /// What a yes brings, in our question and on the page: only what this account gets.
    var promise: String {
        trees ? String(localized: "Hear about a special tree near you, a new photo or a like.")
              : String(localized: "Hear when your tree is on the map, or when somebody likes your photo.", comment: "the question before iOS asks to allow notifications")
    }

    /// Our own question was on screen: this account is not asked for this reason again,
    /// and after any question the general one never comes.
    func asked(_ why: Why) async {
        mayAsk = false
        // A server that does not keep the moments yet takes no reason either.
        let keeps = askedWhy != nil
        askedWhy?.insert(why.rawValue)
        Measure.event("push-asked", ["why": why.rawValue])
        if !Self.faked { _ = await call("push_asked", keeps ? ["p_why": why.rawValue] : [:]) }
    }

    /// Apple's question. True when notifications are allowed afterwards.
    @discardableResult
    func allow(_ why: Why? = nil) async -> Bool {
        let yes = (try? await UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound])) ?? false
        status = await UNUserNotificationCenter.current().notificationSettings().authorizationStatus
        Measure.event("push-allowed", ["yes": yes ? "yes" : "no", "why": why?.rawValue ?? "settings"])
        if yes { UIApplication.shared.registerForRemoteNotifications() }
        return yes
    }

    /// Apple's code for this phone arrived: the account gets it.
    func registered(_ raw: Data) async {
        let t = raw.map { String(format: "%02x", $0) }.joined()
        token = t
        _ = await call("register_push", [
            "p_token": t, "p_platform": "ios",
            "p_lang": Self.lang,
            "p_tz": TimeZone.current.identifier])
        await tellSpot()
    }

    /// Signed out: this phone hears nothing more. The code is the proof, the
    /// session is gone by now; iOS itself stops delivering as well, so a phone
    /// without signal goes quiet too.
    func signedOut() {
        on = nil; mayAsk = false; askedWhy = nil; pending = nil; bucket = 100; held = false; tapped = nil; told = .unknown; arrivedAt = nil
        UIApplication.shared.unregisterForRemoteNotifications()
        guard let t = token else { return }
        token = nil
        Task { _ = await Supa.ok(Supa.request("/rest/v1/rpc/unregister_push", body: ["p_token": t])) }
    }

    private func call(_ name: String, _ body: [String: Any]) async -> Bool {
        guard let account, let access = await account.freshToken() else { return false }
        return await Supa.ok(Supa.request("/rest/v1/rpc/\(name)", token: access, body: body))
    }

    /// Where a notification goes: the tree, the visitors' photographs, or
    /// Activity; "/add" (adding a tree) is ContentView's PushTap. Nil when
    /// the app has not heard of the tree yet, never its city instead.
    /// Several new trees at once carry a "list" beside their link: Activity, where each
    /// has its row. Apps from before 2026-12-29 read only the link, the first tree.
    nonisolated static func link(_ info: [AnyHashable: Any]) -> String {
        info["list"] as? String ?? info["link"] as? String ?? "/activity"
    }

    nonisolated static func route(_ link: String, lookup: WebLink.Lookup) -> Route? {
        guard let c = URLComponents(string: link) else { return nil }
        if c.path == "/activity" { return .activity }
        if c.path == "/visitors" { return .visitors }
        // An app-only tree has no page: the city map with its card.
        if let f = c.fragment, f.hasPrefix("tree=") { return .tree(String(f.dropFirst(5))) }
        if case .route(let r) = WebLink.parse(c, lookup: lookup), case .tree = r { return r }
        if case .route(let r) = WebLink.parse(c, lookup: lookup), case .city = r,
           c.path.split(separator: "/").count == 1 { return r }
        return nil
    }
}

extension Push: UNUserNotificationCenterDelegate {
    /// The app is open: the banner still shows, as in every reference.
    nonisolated func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent n: UNNotification,
                                            withCompletionHandler done: @escaping (UNNotificationPresentationOptions) -> Void) {
        done([.banner, .list, .sound])
    }

    /// A tap.

    ///
    /// THE COMPLETION HANDLER, NEVER THE ASYNC FORM (2026-12-17): written async, Swift
    /// answers iOS from a background thread and UIKit ends the app ("_updateSnapshot...
    /// must be called on the main thread"), on every tap with the app closed.
    /// PushWalk.testATapOpensTheTreeFromClosed taps a real one.
    nonisolated func userNotificationCenter(_ center: UNUserNotificationCenter, didReceive r: UNNotificationResponse,
                                            withCompletionHandler done: @escaping () -> Void) {
        let info = r.notification.request.content.userInfo
        let link = Push.link(info)
        // Which message it was, so push_report.py can say what gets opened.
        let about = ["kind", "what", "lang", "tree", "form"].reduce(into: [String: String]()) { $0[$1] = info[$1] as? String }
        // iOS calls this on the main thread.
        MainActor.assumeIsolated {
            Measure.event("push-opened", about)
            Push.shared.tapped = link
        }
        done()
    }

    #if DEBUG
    /// -pushdemo: the same notification our server sends, made on the phone fifteen
    /// seconds from now, so a test can close the app and tap it.
    static func demo() {
        if ProcessInfo.processInfo.environment["PUSH_WHERE"] != nil {  // rounded as the server gets it; never written down
            Task { @MainActor in
                let manager = CLLocationManager()
                for _ in 0..<8 where manager.location == nil { try? await Task.sleep(for: .seconds(1)) }
                let r = manager.location.map { rough(($0.coordinate.latitude, $0.coordinate.longitude)) }
                print("PUSH_WHERE \(r.map { "\($0.lat),\($0.lng)" } ?? "none, permission \(manager.authorizationStatus.rawValue)")")
                fflush(stdout)  // not a terminal: without this it stays in the buffer
            }
        }
        if let text = ProcessInfo.processInfo.environment["PUSH_SERIES"] { return series(text) }
        guard ProcessInfo.processInfo.arguments.contains("-pushdemo") else { return }
        let c = UNMutableNotificationContent()
        c.title = String(localized: "Your tree is on the map")
        c.body = "The Athens olive"
        c.userInfo = ["link": "/athens#tree=ath_004", "kind": "tree", "what": "tree", "lang": "en"]
        // With a photograph, as PushPhoto adds it to a real one.
        if let hero = Bundle.main.urls(forResourcesWithExtension: "jpg", subdirectory: nil)?.first(where: { $0.lastPathComponent.hasPrefix("hero-") }) {
            let copy = FileManager.default.temporaryDirectory.appendingPathComponent("demo.jpg")
            try? FileManager.default.removeItem(at: copy)
            if (try? FileManager.default.copyItem(at: hero, to: copy)) != nil,
               let photo = try? UNNotificationAttachment(identifier: "tree", url: copy) { c.attachments = [photo] }
        }
        UNUserNotificationCenter.current().add(.init(identifier: "demo", content: c,
            trigger: UNTimeIntervalNotificationTrigger(timeInterval: 15, repeats: false)))
    }

    /// PUSH_SERIES: a list of the sender's own messages (scripts/push_phone.py), made on this
    /// phone twenty seconds apart. Nothing goes through Apple, our server or the database.
    private static func series(_ text: String) {
        guard let rows = try? JSONSerialization.jsonObject(with: Data(text.utf8)) as? [[String: String]] else { return }
        Task {
            let center = UNUserNotificationCenter.current()
            guard (try? await center.requestAuthorization(options: [.alert, .sound, .badge])) == true else { return }
            var made: [UNMutableNotificationContent] = []
            for (n, row) in rows.enumerated() {
                let c = UNMutableNotificationContent()
                c.title = row["title"] ?? ""
                c.body = row["body"] ?? ""
                c.sound = .default
                c.userInfo = row.filter { !["title", "body", "image"].contains($0.key) }
                do {  // the bytes, written by us: the async download's own file is gone too soon to attach
                    guard let image = row["image"].flatMap(URL.init(string:)) else { made.append(c); continue }
                    let (bytes, _) = try await Net.data(from: image)
                    let named = FileManager.default.temporaryDirectory.appendingPathComponent("series-\(n)-\(UUID().uuidString).jpg")
                    try bytes.write(to: named)
                    c.attachments = [try UNNotificationAttachment(identifier: "tree", url: named)]
                } catch { print("PUSH_SERIES photo \(n): \(error)") }
                made.append(c)
            }
            for (n, c) in made.enumerated() {
                try? await center.add(.init(identifier: "series-\(n)", content: c,
                    trigger: UNTimeIntervalNotificationTrigger(timeInterval: Double(20 * (n + 1)), repeats: false)))
            }
        }
    }
    #endif
}

/// SwiftUI has no door of its own for Apple's device token.
final class PushDelegate: NSObject, UIApplicationDelegate {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    func application(_ app: UIApplication,
                     didFinishLaunchingWithOptions o: [UIApplication.LaunchOptionsKey: Any]? = nil) -> Bool {
        Push.shared.start()
        #if DEBUG
        Push.demo()
        #endif
        return true
    }
    func application(_ app: UIApplication, didRegisterForRemoteNotificationsWithDeviceToken t: Data) {
        Task { await Push.shared.registered(t) }
    }
}

/// OUR QUESTION, on the root, when nothing else is up: right after a tree was saved or
/// added (Push.Why, each once per account), and in general once: for who just signed in
/// after the first tree page they close, else at their next opening, which is
/// also when an account from before is asked (Hidde, 2026-12-23; it came right after the
/// wall and the location question). Of new people 77% open a tree in their first hour and
/// 7% save, collect or add one. Ten of the thirteen apps we read ask in the first session; our own screen first is Strava's,
/// with its sample notification, Airbnb's cross, and komoot's "Continue" (CONVENTIONS.md
/// "Asking for notifications"). Lets go when iOS never showed the sheet, so no other sheet is blocked and the question is kept for next time.
struct PushAsk: ViewModifier {
    let busy: Bool
    let treeOpen: Bool
    @State private var asking = false
    @State private var shown = false
    /// How long the sheet gets to appear before the ask is given up.
    private static let mustAppearWithin: Duration = .milliseconds(1500)
    /// Which of the three it is, kept while it is up.
    @State private var now = Push.shows?.why ?? .first

    /// The question that may come now. After a save it comes over the tree's page; the
    /// general one waits until that page is closed.
    private var due: Push.Why? {
        guard !busy, Push.shared.open, Push.shared.status == .notDetermined, let why = Push.shared.due else { return nil }
        return why != .first || (!treeOpen && Push.shared.arrivedAt == nil) ? why : nil
    }

    func body(content: Content) -> some View {
        content
            .onChange(of: treeOpen) { was, now in if was && !now { Push.shared.leftATree() } }
            .task(id: due) {
                guard let why = due, !asking else { return }
                // The map, or the save itself, first; a sheet opened meanwhile cancels this.
                try? await Task.sleep(for: .seconds(1.5))
                guard !Task.isCancelled else { return }
                now = why
                shown = false
                asking = true
                try? await Task.sleep(for: Self.mustAppearWithin)
                if asking && !shown { asking = false }
            }
            .launchSheet("-pushask", isPresented: $asking)
            .sheet(isPresented: $asking) {
                BrandSheet(
                    icon: "bell",
                    title: title,
                    message: message,
                    buttons: [
                        .primary(now == .first ? String(localized: "Continue", comment: "button: go on to iOS's own question")
                                 : String(localized: "Notify me", comment: "button: yes, turn on notifications; iOS's own question follows"), id: "push-yes") {
                            asking = false
                            Task { await Push.shared.allow(now) }
                        },
                    ], extra: { PushSample(about: now == .first ? nil : Push.shared.pending ?? Push.shows) })
                .onAppear { shown = true; Task { await Push.shared.asked(now) } }
            }
    }

    private var title: String {
        switch now {
        case .first: String(localized: "News about your trees", comment: "title of the question before iOS asks to allow notifications")
        case .saved: String(localized: "Hear when somebody photographs this tree", comment: "title of the question about notifications, right after saving a tree")
        case .added: String(localized: "Hear when your tree is on the map", comment: "title of the question about notifications, right after adding a tree")
        }
    }
    private var message: String {
        if now == .first { return Push.shared.promise }
        return now == .saved && Push.shared.trees
            ? String(localized: "You can also hear about likes and special trees near you.")
            : String(localized: "You can also hear when somebody likes your photo.")
    }
}

/// What one looks like, as iOS draws it (Strava's own question shows one). The words are
/// the sender's: push_trees.py's about a real tree for who hears about trees, push_send.py's
/// "tree" for everybody else.
private struct PushSample: View {
    /// The tree just saved or added, or nil for the general question.
    var about: Push.Pending?
    private var title: String {
        if about?.why == .saved { return String(localized: "New photo of a tree you saved", comment: "sample notification, as scripts/push_send.py writes it") }
        if about != nil { return String(localized: "Your tree is on the map", comment: "sample notification, as scripts/push_send.py writes it") }
        return general
    }
    private var general: String {
        Push.shared.trees
            ? String(localized: "Near you: the Totteridge Yew", comment: "sample notification; a real tree of ours in your own country, as scripts/push_trees.py writes it")
            : String(localized: "Your tree is on the map", comment: "sample notification, as scripts/push_send.py writes it")
    }
    private var line: String {
        if let a = about { return a.place.isEmpty ? a.tree : "\(a.tree), \(PlaceShown.name(a.place))" }
        return sample
    }
    private var sample: String {
        Push.shared.trees
            ? String(localized: "It is thought to be the oldest tree in London.", comment: "sample notification; that same tree's line in data/push-trees.json")
            : String(localized: "The old oak by the church", comment: "sample notification: the tree somebody added")
    }

    var body: some View {
        HStack(spacing: 12) {
            AppIconTile(size: 38, radius: 9)
            VStack(alignment: .leading, spacing: 2) {
                HStack(alignment: .firstTextBaseline) {
                    Text(title)
                        .font(.system(size: 15, weight: .semibold)).foregroundStyle(Brand.ink)
                    Spacer(minLength: 8)
                    Text("now", comment: "sample notification: it just arrived")
                        .font(.system(size: 12)).foregroundStyle(Brand.inkSoft)
                }
                Text(line)
                    .font(.system(size: 14)).foregroundStyle(Brand.ink)
            }
            .fixedSize(horizontal: false, vertical: true)
        }
        .padding(12)
        .background(Brand.creamDark, in: .rect(cornerRadius: 18))
        .padding(.top, 18)
        .accessibilityElement(children: .combine)
        .accessibilityIdentifier("push-sample")
    }
}
