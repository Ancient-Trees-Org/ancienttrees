// EVERY BUTTON ANSWERS A FINGER (2026-11-08).
//
// Hidde, after Discover's ambassador seat ignored his tap on build 40 and no
// test had noticed: "Hebben we überhaupt een test proces dat de app helemaal
// langs loopt of zitten we allemaal van dit soort gaten in", then "Ja" to a
// walk that taps every button. The website has had this since 2026-10-07
// (smoke.yml clicks every control on every page type); the app had walks that
// asked whether there was a way back (FlowWalk) and whether a gated control
// asked for an account (SignedOutWalk), and nothing that asked whether a
// control DOES anything.
//
// So this opens each screen, signed out and signed in, finds every button a
// finger can reach on it (scrolling down a few times), and for each one:
// launches the screen fresh, waits for it to stand still, taps the button the
// way a finger does (on its centre, no accessibility action), and
// asserts that SOMETHING CHANGED: a new screen, a sheet, a different label, a
// snackbar, or the app handing over to Safari, Maps or the share sheet. A
// button after which the screen reads exactly as before is a dead button, and
// every dead button is named in one failure per screen.
//
// What is compared is the element tree's text, frames rounded to whole points,
// once the screen has stood still, so a sheet that lowers counts as an answer
// and a map still drawing does not. The tap lands on the button's centre as a
// finger would, whatever lies on top of it. A button that rightly changes nothing a test
// can read goes in `quiet` with its reason; a button that would do harm with
// a fake session (delete, sign out, block) is never tapped (`neverTap`).
//
// It is slow (a fresh launch per button), so it does not run in ios.yml's
// suite: .github/workflows/buttonwalk.yml runs it once a day and on dispatch.
// A new screen joins `screens` here, as it joins SweepFrames' list.

import XCTest

final class ButtonWalk: XCTestCase {

    /// Amsterdam unless a screen names its own place: the app reads the FIRST
    /// -at=, so the default is added only when a screen has none.
    private static let base = ["-no-wall", "-no-location-ask", "-reset-collection", "-reset-blocks", "-no-cover"]
    private static let origin = "-at=52.3731,4.8922"
    /// How many buttons sharing one identifier are tapped per screen.
    private static let perIdentifier = 3

    /// name, launch arguments. Each is walked signed out and signed in.
    private static let screens: [(String, [String])] = [
        ("map",           ["-tab=0"]),
        ("map-full",      ["-tab=0", "-sheet=full"]),
        // The list down to its count bar, no tab bar (build 42).
        ("map-bar",       ["-tab=0", "-sheet=bar"]),
        ("map-pin",       ["-tab=0", "-select=ath_004"]),
        ("discover",      ["-tab=1"]),
        // Discover where a city has an open ambassador seat: Cadiz.
        ("discover-cadiz", ["-tab=1", "-at=36.5297,-6.2925"]),
        ("my-trees",      ["-tab=2"]),
        // The Feed tab (2026-11-26), tag 4.
        ("feed",          ["-tab=4"]),
        ("profile",       ["-tab=2", "-settings"]),
        ("tree",          ["-tab=0", "-open=tree:ath_004"]),
        ("tree-nophoto",  ["-tab=0", "-open=tree:vln_010"]),
        ("city",          ["-tab=0", "-open=city:cadiz"]),
        ("city-full",     ["-tab=0", "-open=city:cadiz", "-sheet=full"]),
        ("species",       ["-tab=0", "-open=species:Aleppo Pine"]),
        ("collection",    ["-tab=0", "-open=collection:ancient-oaks-of-europe"]),
        // Every photograph visitors sent, Discover's See all (2026-11-18).
        ("visitors",      ["-tab=1", "-open=visitors:all"]),
        // The numbers behind a profile's row (2026-12-22).
        ("stats",         ["-tab=2", "-people-demo", "-open=stats:00000000-0000-0000-0000-0000000000a1"]),
        // Four pages no button test opened until 2026-12-29 (Hidde: the tests grow with
        // the app). release_coverage.py refuses a new page that is not here.
        ("person",        ["-tab=1", "-people-demo", "-open=person:00000000-0000-0000-0000-0000000000a1"]),
        ("country",       ["-tab=0", "-open=country:Netherlands"]),
        ("activity",      ["-tab=1", "-activity-demo", "-open=activity:me"]),
        ("people",        ["-tab=1", "-people-demo", "-open=people:all"]),
        ("mine",          ["-tab=2", "-mine-demo", "-open=mine:00000000-0000-0000-0000-0000000000a1"]),
        ("mine-edit",     ["-tab=2", "-mine-demo", "-edittree", "-open=mine:00000000-0000-0000-0000-0000000000a1"]),
    ]

    /// Pages that are only yours: signed out there is nothing on them to tap.
    private static let signedInOnly: Set<String> = ["activity", "people", "mine", "mine-edit"]

    /// Words in a button's identifier or label that mean it must not be
    /// tapped by a machine, even with the fake session.
    private static let neverTap = ["delete", "sign out", "signout", "log out", "logout",
                                   "block", "remove", "unfollow"]

    /// Buttons that rightly change nothing this walk can read, with why.
    /// Keyed "<screen>|<identifier or label>": the same button can be quiet on
    /// one screen and must answer on another. Every entry carries its reason;
    /// a new one needs a person to agree with it.
    private static let quiet: [String: String] = [
        // Your own tab, tapped while you are on it at the top, does nothing in
        // every app with a tab bar (first walk, 2026-11-08).
        "map|tab-map": "already on the map tab",
        "map-full|tab-map": "already on the map tab",
        "map-pin|tab-map": "already on the map tab",
        "map-bar|tab-map": "already on the map tab",
        "city|tab-map": "already on the map tab",
        "city-full|tab-map": "already on the map tab",
        "discover|tab-discover": "already on Discover, at the top",
        "discover-cadiz|tab-discover": "already on Discover, at the top",
        "my-trees|tab-my-trees": "already on My trees",
        "my-trees|lane-collected": "Collected is the lane already chosen",
        // Only there at full height: the walk raises the sheet to reach it, then
        // its drag back to the middle lowers the sheet the button sits on, so
        // the tap meets the grabber (release check, 2026-12-10). No walk taps
        // the chevron at full height yet: an open gap, named in that night's notes.
        "my-trees|sheet-page-close": "the walk's own drag lowers the sheet it stands on",
        "feed|tab-feed": "already on the Feed, at the top",
        "feed|feed-filter-everyone": "Everyone is the filter already on",
        "feed|feed-layout-grid": "the grid is the layout already on",
        // The test pins the location with -at=, and the camera opens on it:
        // re-centring on where it already stands moves nothing.
        "map|map-recentre": "the camera already stands on the test's location",
        "map-bar|map-recentre": "the camera already stands on the test's location",
        "my-trees|map-recentre": "the camera already stands on the test's location",
        // The walk's session is made up, so the server cannot put it on the
        // list and the button stays. The signed-out tap, which opens the
        // sign-in sheet, is SignedOutWalk's (night check, 2026-12-22).
        "stats|leaderboard-tellme": "a made-up session cannot join the list",
    ]

    override func setUpWithError() throws {
        continueAfterFailure = true
        XCUIDevice.shared.orientation = .portrait
    }

    private func launch(_ args: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        let at = args.contains { $0.hasPrefix("-at=") } ? [] : [Self.origin]
        app.launchArguments = Self.base + at + args
        app.launch()
        _ = app.staticTexts.firstMatch.waitForExistence(timeout: 30)
        return app
    }

    /// The screen as text: every element's type, identifier, label and value,
    /// WITH its frame, rounded to whole points. The first walk took frames
    /// out so that motion would not count as an answer, and then flagged
    /// every control whose answer IS motion (a sheet that lowers, a list that
    /// jumps) as dead. Settling first (two equal readings a second apart)
    /// keeps a map that is still drawing from counting as an answer.
    private func signature(_ app: XCUIApplication) -> String {
        if app.state != .runningForeground { return "<left the app>" }
        var s = app.debugDescription
        s = s.replacingOccurrences(of: #"(\d+)\.\d+"#, with: "$1", options: .regularExpression)
        s = s.replacingOccurrences(of: #"0x[0-9a-fA-F]+"#, with: "", options: .regularExpression)
        s = s.replacingOccurrences(of: #"pid: \d+"#, with: "", options: .regularExpression)
        return s
    }

    /// Wait until two readings a second apart agree (the catalogue loading,
    /// a sheet arriving), at most eight seconds; return the last reading.
    private func settled(_ app: XCUIApplication) -> String {
        var last = signature(app)
        for _ in 0..<8 {
            sleep(1)
            let now = signature(app)
            if now == last { return now }
            last = now
        }
        return last
    }

    /// iOS's own question (location, photos) is up. It is drawn by SpringBoard,
    /// so it is nowhere in the app's element tree.
    private func systemAsks() -> Bool {
        XCUIApplication(bundleIdentifier: "com.apple.springboard").alerts.firstMatch.exists
    }

    /// AN ANSWER OUTSIDE THE APP (night QA, 2026-12-19). CI called four buttons
    /// dead whose own after-pictures showed the answer: the map's arrow with
    /// iOS's location question over it, and Terms and Rate the app with Safari
    /// open, which a slow runner brings up after two equal readings of our
    /// screen. So before a button is called dead: did the system ask something
    /// it was not asking before the tap, or did the app go to the background,
    /// within ten seconds? The app's own screen is not read again here.
    private func answeredOutside(_ app: XCUIApplication, askedBefore: Bool) -> Bool {
        for _ in 0..<10 {
            if app.state != .runningForeground { return true }
            if !askedBefore && systemAsks() { return true }
            sleep(1)
        }
        return false
    }

    private struct Target: Hashable { let id: String; let label: String }

    private func key(_ t: Target) -> String { t.id.isEmpty ? t.label : t.id }

    /// Every button in one snapshot of the screen, with its frame. A snapshot
    /// cannot fail halfway the way asking element by element did: the first
    /// walk died twice on a tree card that went away between two questions
    /// ("Failed to get matching snapshot", "Activation point invalid").
    private func buttons(_ app: XCUIApplication) -> [(Target, CGRect)] {
        guard let root = try? app.snapshot() else { return [] }
        var out: [(Target, CGRect)] = []
        var stack: [XCUIElementSnapshot] = [root]
        while let n = stack.popLast() {
            if n.elementType == .button, n.isEnabled, !n.frame.isEmpty {
                out.append((Target(id: n.identifier, label: n.label), n.frame))
            }
            stack.append(contentsOf: n.children)
        }
        return out
    }

    /// Where a finger would land on this button now, if its centre is on the
    /// screen. Tapping that point is exactly what a finger does, including
    /// meeting whatever lies on top of it (a sheet over a filter row).
    ///
    /// NOT UNDER THE TAB BAR (release check, 2026-12-09): on the SE's full map
    /// list the last row's save button had its centre on screen but under the
    /// floating tab bar, so the tap met the bar, nothing changed, and the
    /// heart was called dead. A finger scrolls such a row up first; so does
    /// the walk now (the caller swipes until a spot comes back). The tab bar's
    /// own buttons are of course still tapped where they are.
    private func spot(_ app: XCUIApplication, _ t: Target) -> CGPoint? {
        let screen = app.windows.firstMatch.frame
        let all = buttons(app)
        let isTab = t.id.hasPrefix("tab-")
        let bar = isTab ? .null : all.filter { $0.0.id.hasPrefix("tab-") }
            .reduce(CGRect.null) { $0.union($1.1) }
        for (b, f) in all where b == t {
            let c = CGPoint(x: f.midX, y: f.midY)
            guard screen.insetBy(dx: 1, dy: 1).contains(c) else { continue }
            // The bar's whole band, edge to edge: it floats with a gap and
            // the camera button beside it.
            if !bar.isNull, c.y >= bar.minY - 4 { continue }
            return c
        }
        return nil
    }

    private func tap(_ app: XCUIApplication, at p: CGPoint) {
        app.coordinate(withNormalizedOffset: .zero).withOffset(CGVector(dx: p.x, dy: p.y)).tap()
    }

    /// Every button whose centre is on screen, scrolling down a few times.
    private func targets(_ app: XCUIApplication) -> [Target] {
        var seen: [Target] = []
        let screen = app.windows.firstMatch.frame
        for pass in 0..<4 {
            for (t, f) in buttons(app) where screen.contains(CGPoint(x: f.midX, y: f.midY)) {
                if t.id.isEmpty && t.label.isEmpty { continue }
                if !seen.contains(t) { seen.append(t) }
            }
            if pass < 3 { app.swipeUp() }
        }
        return seen
    }

    private func walk(_ name: String, _ screen: String, _ args: [String]) {
        let first = launch(args)
        _ = settled(first)
        var list = targets(first).filter { t in
            let k = (t.id + " " + t.label).lowercased()
            return !Self.neverTap.contains { k.contains($0) } && Self.quiet["\(screen)|\(key(t))"] == nil
        }
        first.terminate()
        // THREE OF A KIND IS ENOUGH (release check, 2026-12-10): every save
        // heart, every list row and every photo in a strip is its own target
        // because its label carries the tree's name, so one list screen meant
        // forty fresh launches of the same control, and the walk outgrew the
        // release check's 40 minutes and buttonwalk.yml's three hours (every
        // daily run cancelled since 2026-12-08). Same identifier, same code:
        // the first three on a screen are tapped, the rest are counted.
        var seen: [String: Int] = [:]
        var skipped = 0
        list = list.filter { t in
            guard !t.id.isEmpty else { return true }
            seen[t.id, default: 0] += 1
            if seen[t.id]! <= Self.perIdentifier { return true }
            skipped += 1
            return false
        }
        if skipped > 0 { print("ButtonWalk \(name): \(skipped) more of the same identifier not tapped") }
        XCTAssertFalse(list.isEmpty, "\(name): no buttons found at all; did the screen open?")

        var dead: [String] = []
        var unreachable: [String] = []
        for t in list {
            let app = launch(args)
            // Reach it first (scrolling is not the answer we are looking for),
            // then read the screen, then tap where a finger would.
            var p = spot(app, t)
            var tries = 0
            while p == nil && tries < 5 { app.swipeUp(); tries += 1; p = spot(app, t) }
            // NOT UNDER THE PINNED SEARCH FIELD EITHER (release check,
            // 2026-12-09): a swipe can carry a row up under what stays at the
            // top, and on the SE's full map list the walk tapped a save heart
            // at y = 22, behind the status bar and the search field, and
            // called it dead (screenshot in that night's run folder). A button
            // the walk scrolled to and left in the top quarter of the screen
            // is dragged back towards the middle first, as a finger would; a
            // button that stands there at launch (a back arrow, the search
            // field itself) is tapped where it is.
            let height = app.windows.firstMatch.frame.height
            if tries > 0, let q = p, q.y < height * 0.25 {
                let mid = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5))
                mid.press(forDuration: 0.05, thenDragTo: mid.withOffset(CGVector(dx: 0, dy: 200)))
                p = spot(app, t)
            }
            guard p != nil else { unreachable.append(key(t)); app.terminate(); continue }
            var before = settled(app)
            // THE SWIPE GLIDES ON (night QA, 2026-12-19): the check above reads the
            // page while it still moves, and it came to rest with the story's
            // "more" under the top bar, where the tap met the bar. Looked at once
            // more when it stands still.
            if tries > 0, let q = spot(app, t), q.y < height * 0.25 {
                let mid = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5))
                mid.press(forDuration: 0.05, thenDragTo: mid.withOffset(CGVector(dx: 0, dy: 200)))
                before = settled(app)
            }
            guard let at = spot(app, t) else { unreachable.append(key(t)); app.terminate(); continue }
            let askedBefore = systemAsks()
            let shotBefore = app.screenshot()
            tap(app, at: at)
            let after = settled(app)
            if after == before, !answeredOutside(app, askedBefore: askedBefore) {
                dead.append(key(t))
                // WHICH ONE AND WHERE (release check, 2026-12-09): many buttons
                // share an identifier (every save-heart), so the name alone
                // could not say which row or where the finger landed.
                print("ButtonWalk \(name): dead \(key(t)) '\(t.label)' tapped at (\(Int(at.x)), \(Int(at.y)))")
                for (label, shot) in [("before", shotBefore), ("after", app.screenshot())] {
                    let a = XCTAttachment(screenshot: shot)
                    a.name = "\(name) dead \(key(t)) \(label)"
                    a.lifetime = .keepAlways
                    add(a)
                }
            }
            app.terminate()
        }
        XCTAssertTrue(dead.isEmpty,
                      "\(name): \(dead.count) button(s) changed nothing when tapped: \(dead.joined(separator: ", "))")
        if !unreachable.isEmpty {
            // Found once and then not again is a flaky screen, not a dead
            // button: said, not failed.
            print("ButtonWalk \(name): could not reach again: \(unreachable.joined(separator: ", "))")
        }
    }

    /// Every screen, unless BUTTONWALK_SCREENS names some (comma separated),
    /// for checking one screen in minutes instead of hours: pass it to
    /// xcodebuild as TEST_RUNNER_BUTTONWALK_SCREENS. The daily walk and the
    /// release check never set it.
    private static var chosen: [(String, [String])] {
        let raw = ProcessInfo.processInfo.environment["BUTTONWALK_SCREENS"] ?? ""
        let names = Set(raw.split(separator: ",").map { $0.trimmingCharacters(in: .whitespaces) })
        return names.isEmpty ? screens : screens.filter { names.contains($0.0) }
    }

    func testEveryButtonAnswersSignedOut() {
        for (name, args) in Self.chosen where !Self.signedInOnly.contains(name) { walk(name + " (signed out)", name, args) }
    }

    func testEveryButtonAnswersSignedIn() {
        for (name, args) in Self.chosen { walk(name + " (signed in)", name, args + ["-signed-in"]) }
    }
}
