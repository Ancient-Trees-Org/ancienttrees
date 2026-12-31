// What people actually do in this app.
//
// Written 2026-08-30 on Hidde's yes to a measurement tool, after the honest
// answer to "do we have analytics at all" turned out to be no. Crashes were
// covered (Diagnostics.swift) and behaviour was not, so nothing here could say
// whether anybody opens the map, taps Take me there, or ever comes back.
//
// Convention: PostHog, the tool the benchmark apps use a paid version of. See
// CONVENTIONS.md, "Measuring what people do in the app", for what AllTrails,
// Strava, Komoot, Polarsteps and iNaturalist actually ship and why this one
// won. EU cloud, so the rows sit in Frankfurt rather than the United States.
//
// NO SDK, AND THAT IS DELIBERATE. PostHog publishes a Swift package and this
// file does not use it, because the package brings its own networking and would
// go round Net.swift, which is the one door every call in this app goes through
// (netcheck.py fails the build on anything that does not). Losing that would
// mean the fault injection could no longer take the network away from it, on
// the one code path most likely to misbehave in a wood with no signal. What the
// package would buy us is session replay and feature flags, and we want neither
// today. What is left is one HTTP POST of a JSON object, which is what an
// analytics SDK is underneath.
//
// WHAT WE SEND: an event name, the app version and build number, the major OS version, the
// language the app is shown in (Hidde, 2026-12-31), how the
// copy was built (debug, testflight or appstore, see `build` below), and an
// install id that is a random UUID made on this phone, and, while somebody is
// signed in, their account id (`account`). No email, no name, no coordinates,
// no advertising identifier. `$process_person_profile: false` tells PostHog
// not to build a profile behind the id, which is both the private option and
// the cheap one.
//
// LINKED SINCE 2026-11-03, on purpose. Until then this was unlinked ("a
// different promise to the person and a different privacy label ... it can be
// added later on purpose"). Hidde added it after seven new accounts on 1 and
// 2 November could only be matched to their phones by guessing from the clock
// ("kunnen we dat wel in posthog gaan doen?", then "bouw"). The account id
// only, never the email or the name; the privacy page says so, and the App
// Store privacy label moves Usage Data to "linked to you" (his, in App Store
// Connect). Signed out, nothing account-shaped is sent.

import Foundation

public enum Measure {

    /// Write-only and public by design: it can send events in and cannot read
    /// anything out, which is why it sits in the repo like the Supabase
    /// publishable key and the Cloudflare token do.
    static let key = "phc_nSwWiqWesJZmLMypTZDaeR3MDpcpBwcMpWRy7eUSUpTm"
    private static let host = "https://eu.i.posthog.com/i/v0/e/"
    /// The same project's base address, for the crash reporter (Kit/CrashReporter.swift).
    static let projectHost = "https://eu.i.posthog.com"
    /// Whether this copy measures at all; the crash reporter follows the same line.
    static var isOn: Bool { enabled }
    /// The install id, so a crash can be read beside the events before it.
    static var install: String { installId }

    /// Only the real app measures, the same rule the website runs on: its
    /// beacon checks the hostname so the smoke test's headless Chrome is not
    /// counted as a visitor.
    ///
    /// THE LINE IS THE SIMULATOR, NOT THE BUILD, and the first version of this
    /// file got that wrong within the hour. It gated on DEBUG, which is right
    /// about CI and wrong about the one phone that matters: Xcode installs a
    /// Debug build on a real device, so Hidde walking around with the app in
    /// his hand would have sent nothing at all and it would have looked like a
    /// broken integration rather than a rule working as written.
    ///
    /// What actually needs excluding is the machine: every screenshot sweep, UI
    /// test and CI run happens on a simulator, and no real person is ever on
    /// one. So a simulator stays silent unless `-measure` says otherwise, and a
    /// real device measures whatever way it was built.
    private static var enabled: Bool {
        #if targetEnvironment(simulator)
        return ProcessInfo.processInfo.arguments.contains("-measure")
        #else
        return true
        #endif
    }

    /// HOW THIS COPY WAS BUILT, sent with every event, so the digest can tell
    /// our own phone from a stranger's without anybody hunting install ids.
    ///
    /// Added 2026-10-07 on Hidde's "yes plz", after asking whether his own app
    /// was in the digest's numbers. The first-seen rule in data/app-measure.json
    /// catches the testing before go-live and nothing after it: every reinstall
    /// and every Xcode install onto a new simulator or device makes a fresh
    /// install id that the digest counted as a new person, and the hand list
    /// for those ids had stayed empty for five weeks because finding an id in
    /// PostHog is work nobody does. The build is a fact the app already knows.
    ///
    /// `debug` is any Xcode install, which is how Hidde carries the app and how
    /// every development device gets it; `testflight` is the sandbox receipt;
    /// `appstore` is everything else, which is the only kind a stranger has.
    /// The digest cuts `debug` installs. It does NOT cut TestFlight on its own,
    /// because a tester who is not us is a person, and it still cannot tell an
    /// App Store reinstall on our own phone from anybody else's: that one stays
    /// the hand list's job.
    static var build: String {
        #if DEBUG
        return "debug"
        #else
        if Bundle.main.appStoreReceiptURL?.lastPathComponent == "sandboxReceipt" {
            return "testflight"
        }
        return "appstore"
        #endif
    }

    /// A random id per install. Not a device id: it is made here, it is ours
    /// alone, it goes when the app does, and it identifies nobody. Renaming
    /// this key costs no data, only a discontinuity in the numbers, which is
    /// why it is not in UpgradeTests beside the keys that do lose things.
    private static let idKey = "measure.install.v1"
    private static var installId: String {
        if let s = UserDefaults.standard.string(forKey: idKey) { return s }
        let s = UUID().uuidString
        UserDefaults.standard.set(s, forKey: idKey)
        return s
    }

    /// Events that could not be sent, kept for the next launch. THE REASON THIS
    /// EXISTS, and it is not tidiness: this app is used outdoors, so the moment
    /// somebody is most likely to tap Take me there is the moment they are least
    /// likely to have signal. Dropping those would not make the data thinner, it
    /// would make it WRONG, biased towards people standing in city centres with
    /// four bars, which is the opposite of the audience. Capped, because a queue
    /// that grows without limit on a phone that never comes back online is a bug.
    private static let queueKey = "measure.queue.v1"
    private static let queueCap = 50

    /// WHETHER AN ACCOUNT WAS SIGNED IN when the event happened, yes or no and
    /// nothing else: never which account (Hidde, 2026-10-10, after three ticks
    /// reached PostHog and none reached the visited table, and nothing could
    /// say whether the person was signed out or the write had failed). Set by
    /// ContentView, which is the one place that knows about the account.
    public static var signedIn = false

    /// WHICH ACCOUNT, while one is signed in, and nil otherwise (2026-11-03,
    /// see the top of this file). Set beside `signedIn` by ContentView.
    public static var account: String?

    /// WHICH TAB IS IN FRONT, so the sign-in sheet can say where it was asked
    /// from (Hidde, 2026-12-03, on 10% of phones signed in: nobody could say
    /// how many people met the sign-in and how many went through). In memory
    /// only, never kept; set by ContentView beside the "tab" event. The app
    /// opens on the map.
    public static var tab = "Map"

    /// THE LANGUAGE THE APP IS SHOWN IN ("es"), never the phone's own wish list:
    /// a Swedish phone reads English here and says "en" (Hidde, 2026-12-31, on
    /// whether every language is used: nothing could say). `app_lang`, because
    /// "push-opened" already carries the notification's own `lang`.
    static func language(_ shown: [String] = Bundle.main.preferredLocalizations) -> String {
        String((shown.first ?? "en").prefix(2)).lowercased()
    }

    /// Record one thing somebody did. Never blocks, never retries in the moment,
    /// never surfaces an error: a measurement that costs somebody a spinner has
    /// cost more than it is worth.
    public static func event(_ name: String, _ props: [String: String] = [:]) {
        // Where the app was, in case it ends on screen (Kit/ExitWatch.swift).
        if name != "app_exit_abnormal", name != "app_hang" { ExitWatch.note(name, tree: props["tree"]) }
        guard enabled else { return }
        let version = Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? "?"
        // THE BUILD NUMBER (CFBundleVersion, "42"), beside the marketing
        // version that stays "1.0.4" across several builds. Hidde, 2026-11-18,
        // after the quick-relaunch rate could not be split by build: without it
        // nobody can say whether a fix in build 43 made the app die less often.
        let buildNumber = Bundle.main.infoDictionary?["CFBundleVersion"] as? String ?? "?"
        var p: [String: Any] = props
        p["$process_person_profile"] = false
        p["app_version"] = version
        p["build_number"] = buildNumber
        p["os"] = "iOS \(ProcessInfo.processInfo.operatingSystemVersion.majorVersion)"
        p["app_lang"] = language()
        p["build"] = build
        p["signed_in"] = signedIn ? "yes" : "no"
        if signedIn, let account { p["account"] = account }
        let body: [String: Any] = [
            "api_key": key,
            "event": name,
            "distinct_id": installId,
            // Sent explicitly so an event that waited in the queue overnight is
            // filed under the moment it happened rather than the moment it
            // finally got through.
            "timestamp": ISO8601DateFormatter().string(from: Date()),
            "properties": p,
        ]
        guard let data = try? JSONSerialization.data(withJSONObject: body) else { return }
        send(data)
    }

    private static func send(_ data: Data) {
        guard let url = URL(string: host) else { return }
        var r = URLRequest(url: url)
        r.httpMethod = "POST"
        r.timeoutInterval = 20
        r.setValue("application/json", forHTTPHeaderField: "Content-Type")
        r.httpBody = data
        Net.session.uploadTask(with: r, from: data) { _, response, error in
            let ok = (response as? HTTPURLResponse).map { (200..<300).contains($0.statusCode) } ?? false
            if !ok || error != nil { enqueue(data) }
        }.resume()
    }

    private static func enqueue(_ data: Data) {
        guard let s = String(data: data, encoding: .utf8) else { return }
        var q = UserDefaults.standard.stringArray(forKey: queueKey) ?? []
        q.append(s)
        // The OLDEST go first when the cap is reached. A phone that has been
        // offline for a week should keep this morning rather than last Tuesday.
        if q.count > queueCap { q = Array(q.suffix(queueCap)) }
        UserDefaults.standard.set(q, forKey: queueKey)
    }

    /// Called once at launch. Empties the queue before anything is added to it,
    /// so a failure now simply queues again rather than looping.
    public static func flush() {
        guard enabled else { return }
        let q = UserDefaults.standard.stringArray(forKey: queueKey) ?? []
        guard !q.isEmpty else { return }
        UserDefaults.standard.removeObject(forKey: queueKey)
        for s in q {
            if let d = s.data(using: .utf8) { send(d) }
        }
    }
}
