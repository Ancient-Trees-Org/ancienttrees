// EVERY BUTTON ANSWERS A FINGER: the Android twin of ios AncientTreesUITests/
// ButtonWalk.swift (2026-11-08; review 2026-11-11: Android had none).
//
// Opens the iPhone's screens, signed out and signed in, finds every
// control a finger can reach on it (scrolling down a few times), and for each
// one: launches the screen fresh, waits for it to stand still, taps the
// control's centre as a finger does, and asserts that SOMETHING CHANGED: a new
// screen, a sheet, a different label, a snackbar, or the app handing over to
// the browser, a maps app or the share sheet. A control after which the screen
// reads exactly as before is a dead button, and every dead button on a screen
// is named in one failure.
//
// What is compared is the semantics tree's text, tags, states and bounds,
// rounded, once the screen has stood still (two equal readings a second
// apart), so a sheet that lowers counts as an answer and a map still drawing
// (MapLibre is not in the tree) does not. A control that rightly changes
// nothing goes in `quiet` with its reason; one that would do harm with the
// stand-in session (delete, sign out, block) is never tapped (`neverTap`).
//
// Slow (a fresh launch per control), so android.yml runs it in its own job,
// daily and on dispatch, as buttonwalk.yml does for the iPhone. A new screen
// joins `screens` here, as it joins the iPhone's list.
//
//   python3 scripts/android_walk.py --only ButtonWalk

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.semantics.SemanticsNode
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.semantics.getOrNull
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.click
import androidx.compose.ui.test.isRoot
import androidx.compose.ui.test.onAllNodesWithTag
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipe
import androidx.compose.ui.test.swipeUp
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.runner.lifecycle.ActivityLifecycleMonitorRegistry
import androidx.test.runner.lifecycle.Stage
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.Timeout
import org.junit.runner.RunWith
import java.util.concurrent.TimeUnit

@OptIn(ExperimentalTestApi::class, kotlinx.coroutines.ExperimentalCoroutinesApi::class)
@RunWith(AndroidJUnit4::class)
class ButtonWalk {
    // A HUNG WALK ENDS WITH ITS NAME, NEVER WITH THE JOB'S CLOCK (night QA, 2026-12-11):
    // CI's nightly run of 2026-12-10 sat 75 minutes with no output in the signed-out
    // walk until GitHub cancelled the job at 2 h 30, so neither the hang's stack nor the
    // dead taps' pictures came home. The watchdog's interrupt cannot free a test thread
    // waiting in runOnMainSync (Android's SyncRunnable swallows it). Each walk takes 40
    // to 52 minutes on CI; at 65 this fails with the stuck thread's stack, Gradle goes
    // on, and the job pulls the pictures (two walks, 130 minutes, inside the job's 150).
    @get:Rule(order = 0) val limit: Timeout = Timeout.builder().withTimeout(65, TimeUnit.MINUTES).withLookingForStuckThread(true).build()
    // THE TEST CLOCK RUNS ON THE MAIN THREAD ONLY (night QA, 2026-12-19). The rule's
    // own dispatcher is unconfined: work finishing on a background thread went on there,
    // drew a frame while the main thread was drawing one ("performMeasureAndLayout called
    // during measure layout"), and every screen after it failed (CI 2026-12-18, eleven in
    // a row from Discover in Cadiz). A standard dispatcher queues it for the main thread.
    @get:Rule(order = 1) val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { watchdog?.interrupt(); scenario?.close() }

    // A STEP THAT STANDS STILL IS NAMED, NEVER WAITED ON (2026-11-26: a local run
    // sat at 0 of 29 for two and a half hours on the launch screen, where CI's
    // walk takes 26 minutes). Every launch, tap and reading beats; when nothing
    // beats for STALL_MS the watchdog logs every thread's stack under the tag
    // ButtonWalkStall and interrupts the test thread, so the screen's step throws,
    // walkAll records it as a problem with the screen's name, and the walk goes on.
    @Volatile private var beat = System.currentTimeMillis()
    @Volatile private var step = "start"
    private var watchdog: Thread? = null

    private fun beat(what: String) { step = what; beat = System.currentTimeMillis() }

    private fun startWatchdog() {
        val test = Thread.currentThread()
        watchdog = Thread {
            try {
                var asked = 0L // the beat this watchdog itself set with its last interrupt
                while (true) {
                    Thread.sleep(5_000)
                    if (System.currentTimeMillis() - beat > STALL_MS) {
                        val dump = StringBuilder("stalled ${STALL_MS / 1000}s at: $step\n")
                        for ((t, st) in Thread.getAllStackTraces()) {
                            dump.append("\"").append(t.name).append("\" ").append(t.state).append('\n')
                            for (f in st.take(30)) dump.append("    at ").append(f).append('\n')
                        }
                        dump.lines().chunked(40).forEach { android.util.Log.e("ButtonWalkStall", it.joinToString("\n")) }
                        // STUCK INSIDE ANDROID'S OWN LAUNCH OR CLOSE (CI, 2026-12-25): the interrupt
                        // cannot free it, and every screen after it hung too, 65 minutes each. The
                        // process ends here with the main thread's place in the log, and
                        // scripts/android_walk.py walks this screen once more in a fresh one.
                        // THE SAME WHEN THE EMULATOR'S GRAPHICS DRIVER NEVER ANSWERS (2026-12-28):
                        // the visitors screen sat its whole 20 minutes in a map being made.
                        // OR WHEN THE INTERRUPT FREED NOTHING (CI, 2026-12-28): no beat since the
                        // last one, so the test thread waits where no interrupt reaches it; the
                        // city screen sat its whole 20 minutes that way.
                        if (beat == asked || test.stackTrace.any { it.className.startsWith("androidx.test.core.app.") } || stuckInMapDriver()) {
                            val main = android.os.Looper.getMainLooper().thread.stackTrace.firstOrNull()
                            android.util.Log.e("ButtonWalkStall", "STUCK IN ANDROID at: $step | main thread at $main")
                            Thread.sleep(500)
                            android.os.Process.killProcess(android.os.Process.myPid())
                        }
                        stalls.add(step)
                        beat = System.currentTimeMillis()
                        asked = beat
                        test.interrupt()
                    }
                }
            } catch (_: InterruptedException) {}
        }.apply { isDaemon = true; name = "ButtonWalk watchdog"; start() }
    }

    private val stalls = java.util.Collections.synchronizedList(ArrayList<String>())

    companion object {
        private val base = listOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-reset-collection", "-reset-blocks", "-no-cover", "-no-review-prompt")
        private const val ORIGIN = "-at=52.3731,4.8922"
        /**
         * No beat for this long is a hang. Every reading of the screen beats, and a
         * reading needs the app's main thread, so a main thread stuck this long is
         * caught with its stack before Android's own 60 s ANR ends the run unexplained.
         */
        private const val STALL_MS = 30_000L

        /** name, launch arguments: ButtonWalk.swift's screens, each walked signed out and signed in. */
        val screens = listOf(
            "map" to listOf("-tab=0"),
            "map-full" to listOf("-tab=0", "-sheet=full"),
            "map-bar" to listOf("-tab=0", "-sheet=bar"),
            "map-pin" to listOf("-tab=0", "-select=ath_004"),
            "discover" to listOf("-tab=1"),
            "discover-cadiz" to listOf("-tab=1", "-at=36.5297,-6.2925"),
            "my-trees" to listOf("-tab=2"),
            // The Feed tab (ButtonWalk.swift "feed", missing here until 2026-11-26).
            "feed" to listOf("-tab=4"),
            "profile" to listOf("-tab=2", "-settings"),
            "tree" to listOf("-tab=0", "-open=tree:ath_004"),
            "tree-nophoto" to listOf("-tab=0", "-open=tree:vln_010"),
            "city" to listOf("-tab=0", "-open=city:cadiz"),
            "city-full" to listOf("-tab=0", "-open=city:cadiz", "-sheet=full"),
            "species" to listOf("-tab=0", "-open=species:Aleppo Pine"),
            "collection" to listOf("-tab=0", "-open=collection:ancient-oaks-of-europe"),
            // Every photograph visitors sent, Discover's See all (2026-11-18).
            "visitors" to listOf("-tab=1", "-open=visitors:all"),
            // Pages no button test opened until 2026-12-29 (ButtonWalk.swift the same day);
            // release_coverage.py refuses a new page that is not here.
            "person" to listOf("-tab=1", "-people-demo", "-open=person:00000000-0000-0000-0000-0000000000a1"),
            "stats" to listOf("-tab=2", "-people-demo", "-open=stats:00000000-0000-0000-0000-0000000000a1"),
            "people" to listOf("-tab=2", "-people-demo", "-people"),
            "privacy" to listOf("-tab=2", "-privacy"),
            "notifications" to listOf("-tab=2", "-notifications"),
            "mine" to listOf("-tab=2", "-mine-demo", "-open=mine:00000000-0000-0000-0000-0000000000a1"),
        )

        /** Pages that are only yours: signed out there is nothing on them to tap. */
        val signedInOnly = setOf("people", "privacy", "notifications", "mine")

        /**
         * Signed in only, "<screen>|<tag>": controls the stand-in session cannot answer.
         * The Feed sends a post's account id only to a real session (feed() in
         * supabase/feed-live.sql), and the stand-in has none, so a name has no profile to
         * open; SignedInRoundTrip opens one on the real test account (2026-11-29).
         */
        val quietSignedIn = mapOf(
            "feed|feed-author" to "the stand-in session gets no account ids from feed()",
            "feed|feed-tile-author" to "the stand-in session gets no account ids from feed()",
        )

        /** Words that mean a machine must not tap it, even with the stand-in session. */
        val neverTap = listOf("delete", "sign out", "signout", "log out", "logout", "block", "remove", "unfollow")

        /** "<screen>|<tag or label>": controls that rightly change nothing this walk can read, with why. */
        val quiet = mapOf(
            "map|tab-map" to "already on the map tab",
            "map-full|tab-map" to "already on the map tab",
            "map-pin|tab-map" to "already on the map tab",
            "map-bar|tab-map" to "already on the map tab",
            "city|tab-map" to "already on the map tab",
            "city-full|tab-map" to "already on the map tab",
            "discover|tab-discover" to "already on Discover, at the top",
            "discover-cadiz|tab-discover" to "already on Discover, at the top",
            "my-trees|tab-my-trees" to "already on My trees",
            "feed|tab-feed" to "already on the Feed, at the top",
            "feed|feed-filter-everyone" to "Everyone is the filter already on",
            "feed|Everyone" to "Everyone is the filter already on (the tag sits on the chip's box)",
            "feed|feed-layout-grid" to "the grid is the layout already on",
            "map|map-recentre" to "the camera already stands on the test's location",
            "map-bar|map-recentre" to "the camera already stands on the test's location",
            "my-trees|map-recentre" to "the camera already stands on the test's location",
            "my-trees|Collected" to "already on Collected, the lane My trees opens on",
            "person|person-lane-collected" to "already on Collected, the lane a profile opens on",
        )
    }

    private fun launch(args: List<String>) {
        beat("launch ${args.joinToString(" ")}")
        scenario?.close()
        // The old screen gone before the next: openApp (Launches.kt).
        // A FRESH LAUNCH IS A FRESH PROCESS (night QA, 2026-12-10): the iPhone's walk
        // starts a new app for every tap, so nothing a tap left in memory reaches the
        // next screen. Here every screen runs in one process, and the open "which maps
        // app" question (DirectionsAsk.pending, set by Take me there on map-pin) stood
        // over My trees and the Feed, where its Close and Google Maps read as dead
        // (CI's nightly ButtonWalk, red since 2026-12-04; reproduced locally with
        // map-pin,my-trees,feed in one instrument call). Cleared as a cold start does.
        InstrumentationRegistry.getInstrumentation().runOnMainSync { app.ancienttrees.ui.DirectionsAsk.pending = null }
        val at = if (args.any { it.startsWith("-at=") }) emptyList() else listOf(ORIGIN)
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", (base + at + args).toTypedArray())
        scenario = openApp(intent)
        // The catalogue is read before anything stands; a tab bar or a page means it has.
        rule.waitUntil(45_000) { buttons().isNotEmpty() }
        // PAST THE LOADING SCREEN (release check, 2026-12-07): the map composes under it
        // with no catalogue yet, so its "no trees here yet" card and Add a tree are in the
        // tree while the screen shows the spinner; tapped through the cover they read as
        // dead. On a fresh debug install the catalogue took 22 s on the medium phone.
        rule.waitUntil(90_000) {
            runCatching { rule.onAllNodesWithTag("launch-loading", useUnmergedTree = true).fetchSemanticsNodes().isEmpty() }
                .getOrDefault(false).also { beat = System.currentTimeMillis() }
        }
    }

    /** Our activity is no longer in front: a browser tab, a maps app or the share sheet took over. */
    private fun leftTheApp(): Boolean {
        var resumed = false
        InstrumentationRegistry.getInstrumentation().runOnMainSync {
            resumed = ActivityLifecycleMonitorRegistry.getInstance().getActivitiesInStage(Stage.RESUMED)
                .any { it is MainActivity }
        }
        return !resumed
    }

    private fun locationAllowed(): Boolean {
        val c = InstrumentationRegistry.getInstrumentation().targetContext
        return c.checkSelfPermission(android.Manifest.permission.ACCESS_FINE_LOCATION) == android.content.pm.PackageManager.PERMISSION_GRANTED ||
            c.checkSelfPermission(android.Manifest.permission.ACCESS_COARSE_LOCATION) == android.content.pm.PackageManager.PERMISSION_GRANTED
    }

    /**
     * READ THE TREE ON THE APP'S OWN THREAD (2026-11-27). A SemanticsNode's config,
     * bounds and children are read from the live layout; read from the test thread
     * while the app laid out the same tree, they threw "performMeasureAndLayout called
     * during measure layout" and a ConcurrentModificationException in the Feed, and
     * could leave the app's main thread stuck. Fetch as before, read here.
     */
    private fun <T> onMain(block: () -> T): T {
        var out: Result<T>? = null
        InstrumentationRegistry.getInstrumentation().runOnMainSync { out = runCatching(block) }
        return out!!.getOrThrow()
    }

    private fun roots(): List<SemanticsNode> =
        runCatching { rule.onAllNodes(isRoot(), useUnmergedTree = true).fetchSemanticsNodes() }.getOrDefault(emptyList())

    /** The screen as text: every node's tag, words, state and bounds (rounded to 4 px). */
    private fun signature(): String {
        if (leftTheApp()) return "<left the app>"
        val sb = StringBuilder()
        fun walk(n: SemanticsNode, depth: Int) {
            val c = n.config
            val b = n.boundsInRoot
            sb.append(depth).append(' ')
                .append(c.getOrNull(SemanticsProperties.TestTag) ?: "").append('|')
                .append(c.getOrNull(SemanticsProperties.Text)?.joinToString { it.text } ?: "").append('|')
                .append(c.getOrNull(SemanticsProperties.ContentDescription)?.joinToString() ?: "").append('|')
                .append(c.getOrNull(SemanticsProperties.EditableText)?.text ?: "").append('|')
                .append(c.getOrNull(SemanticsProperties.Selected) ?: "").append('|')
                .append(c.getOrNull(SemanticsProperties.ToggleableState) ?: "").append('|')
                .append((b.left / 4).toInt()).append(',').append((b.top / 4).toInt()).append(',')
                .append((b.right / 4).toInt()).append(',').append((b.bottom / 4).toInt()).append('\n')
            for (k in n.children) walk(k, depth + 1)
        }
        val rs = roots()
        onMain { for (r in rs) walk(r, 0) }
        return sb.toString()
    }

    /** Until two readings a second apart agree, at most eight seconds. */
    private fun settled(): String {
        beat("$step, settling")
        rule.waitForIdle()
        var last = signature()
        repeat(8) {
            Thread.sleep(1000)
            rule.waitForIdle()
            val now = signature()
            beat = System.currentTimeMillis()
            if (now == last) return now
            last = now
        }
        return last
    }

    data class Target(val tag: String, val label: String) {
        val key get() = tag.ifEmpty { label }
    }

    private fun target(n: SemanticsNode): Target {
        val c = n.config
        val tag = c.getOrNull(SemanticsProperties.TestTag).orEmpty()
        val label = c.getOrNull(SemanticsProperties.ContentDescription)?.firstOrNull()
            ?: c.getOrNull(SemanticsProperties.Text)?.joinToString(" ") { it.text }
            ?: n.children.firstNotNullOfOrNull { k -> k.config.getOrNull(SemanticsProperties.Text)?.joinToString(" ") { it.text } }
            ?: ""
        return Target(tag, label)
    }

    /** What the last [buttons] found behind the Feed's pinned header; the next swipe down brings it back. */
    @Volatile private var underHeader: Set<Target> = emptySet()

    /** Every enabled control in the merged tree, with where it stands. */
    private fun buttons(): List<Pair<Target, Rect>> =
        runCatching {
            beat = System.currentTimeMillis()
            rule.onAllNodes(SemanticsMatcher.keyIsDefined(SemanticsActions.OnClick)).fetchSemanticsNodes()
        }.getOrDefault(emptyList()).let { nodes ->
            runCatching {
                onMain {
                    // ONLY WHAT IS ON THE PAGE (2026-12-15): a lazy list makes its next row
                    // before it is scrolled to, and such a tile stands in this tree at 0,0 with
                    // its full size, placed nowhere. Discover's "More trees near you" in Cadiz
                    // read as a dead tree-card most nights since 12-08; the tap fell where no
                    // tile is drawn. android.yml's walk on 320 dp showed the box.
                    // NOR UNDER THE FEED'S PINNED HEADER (CI, 2026-12-28): the posts scroll on
                    // behind it, and a heart count at y 175 under a header down to 185 read as
                    // dead; the header had the finger, as it would on a phone.
                    val header = nodes.filter { (it.config.getOrNull(SemanticsProperties.TestTag) ?: "").startsWith("feed-layout-") }
                        .maxOfOrNull { it.boundsInWindow.bottom } ?: 0f
                    val (hidden, open) = nodes
                        .filter { SemanticsProperties.Disabled !in it.config && it.boundsInRoot.width > 0f && it.layoutInfo.isPlaced }
                        .partition { n -> n.boundsInWindow.center.y < header &&
                            generateSequence(n.parent) { it.parent }.any { it.config.getOrNull(SemanticsProperties.TestTag) == "feed" } }
                    underHeader = hidden.map { target(it) }.toSet()
                    open.map { target(it) to it.boundsInWindow }
                }
            }.getOrDefault(emptyList())
        }

    private fun screen(): Rect {
        val m = InstrumentationRegistry.getInstrumentation().targetContext.resources.displayMetrics
        return Rect(0f, 0f, m.widthPixels.toFloat(), m.heightPixels.toFloat())
    }

    private fun onScreen(r: Rect) = screen().deflate(1f).contains(r.center)

    /**
     * ONLY WHAT A FINGER CAN REACH (release check, 2026-12-07): a tile's save button whose
     * centre sat under the tab bar was "on screen", the tap landed on the Feed tab already
     * open, and the save read as dead. A control below the bar's top is scrolled up first.
     */
    private fun reachable(all: List<Pair<Target, Rect>>): List<Pair<Target, Rect>> {
        val barTop = all.filter { it.first.tag.startsWith("tab-") }.minOfOrNull { it.second.top } ?: Float.MAX_VALUE
        return all.filter { (t, r) -> onScreen(r) && r.center.y > statusBar() && (t.tag.startsWith("tab-") || r.center.y < barTop) }
    }

    /**
     * NOR UNDER THE STATUS BAR (2026-12-14): CI's nightly walk on the small phone
     * tapped save marks at y 74 and tiles at y 6, scrolled up under the status bar
     * (0 to 81): the system took the finger, as it would on a phone, and five
     * Discover controls read as dead. The bottom edge has had this since 2026-12-07.
     */
    private fun statusBar(): Float {
        val res = InstrumentationRegistry.getInstrumentation().targetContext.resources
        val id = res.getIdentifier("status_bar_height", "dimen", "android")
        return if (id > 0) res.getDimensionPixelSize(id).toFloat() else 0f
    }

    /** On screen but under the status bar: the next swipe up would only hide it further. */
    private fun underStatusBar(t: Target): Boolean =
        buttons().any { (k, r) -> k == t && r.right > 0f && r.left < screen().right && r.center.y in 0f..statusBar() } || t in underHeader

    /** A short drag down, bringing back what the last swipe up left under the status bar. */
    private fun nudgeDown() {
        runCatching {
            rule.onAllNodes(isRoot()).onFirst().performTouchInput {
                swipe(androidx.compose.ui.geometry.Offset(centerX, height * 0.4f), androidx.compose.ui.geometry.Offset(centerX, height * 0.6f), 300)
            }
        }
        rule.waitForIdle()
    }

    private fun spot(t: Target): Rect? = reachable(buttons()).firstOrNull { it.first == t }?.second

    private fun swipeUp() {
        runCatching { rule.onAllNodes(isRoot()).onFirst().performTouchInput { swipeUp() } }
        rule.waitForIdle()
    }

    /** A finger on that point of the window: whatever lies on top of the control gets it, as on a phone. */
    private fun tapAt(r: Rect) {
        val root = rule.onAllNodes(isRoot()).onFirst()
        val node = root.fetchSemanticsNode()
        val rootBounds = onMain { node.boundsInWindow }
        root.performTouchInput { click(r.center - rootBounds.topLeft) }
        // PAST THE DOUBLE-TAP WINDOW (2026-11-27): a photo that likes on a double tap
        // (doubleTapHeart) fires its single tap only after the 300 ms wait for a
        // second one, and under the test clock that wait moves only while frames are
        // asked for; on a still Feed it never ended and every tile read as dead.
        rule.mainClock.advanceTimeBy(500)
    }

    /** Every node of every window whose box holds [p], deepest last: what a finger there meets. */
    private fun underFinger(p: androidx.compose.ui.geometry.Offset): String {
        val hits = ArrayList<String>()
        fun walk(n: SemanticsNode, depth: Int) {
            val b = n.boundsInWindow
            if (b.contains(p)) {
                val c = n.config
                hits.add("$depth:" + (c.getOrNull(SemanticsProperties.TestTag) ?: "") + "/" +
                    (c.getOrNull(SemanticsProperties.ContentDescription)?.firstOrNull() ?: c.getOrNull(SemanticsProperties.Text)?.firstOrNull()?.text ?: "").take(30) +
                    (if (SemanticsActions.OnClick in c) "[click]" else "") + "@" + b.top.toInt() + "-" + b.bottom.toInt())
            }
            for (k in n.children) walk(k, depth + 1)
        }
        val rs = roots()
        return runCatching { onMain { rs.forEachIndexed { i, r -> hits.add("root$i ${r.boundsInWindow}"); walk(r, 0) } }; hits.joinToString(" ; ") }
            .getOrDefault("?")
    }

    private fun sh(cmd: String) = InstrumentationRegistry.getInstrumentation().uiAutomation.executeShellCommand(cmd).close()

    private fun frame(name: String) {
        sh("mkdir -p /data/local/tmp/walk")
        sh("screencap -p /data/local/tmp/walk/" + (if (name == "before") "buttonwalk-before" else name) + ".png")
        Thread.sleep(300)
    }

    /** Every control whose centre is on screen, scrolling down a few times. */
    private fun targets(): List<Target> {
        val seen = LinkedHashSet<Target>()
        for (pass in 0 until 4) {
            for ((t, _) in reachable(buttons())) if (t.tag.isNotEmpty() || t.label.isNotEmpty()) seen.add(t)
            if (pass < 3) swipeUp()
        }
        return seen.toList()
    }

    private fun walk(name: String, screen: String, args: List<String>, problems: MutableList<String>) {
        launch(args)
        settled()
        val list = targets().filter { t ->
            val k = (t.tag + " " + t.label).lowercase()
            neverTap.none { it in k } && quiet["$screen|${t.key}"] == null &&
                !(name.endsWith("(signed in)") && quietSignedIn["$screen|${t.key}"] != null) &&
                // WITH LOCATION ALLOWED the arrow only moves MapLibre's camera, which is
                // not in the tree this walk reads (the iPhone's pins are); without it
                // (CI's emulators) the arrow asks, and that is walked. 2026-11-27.
                !(t.key == "map-recentre" && locationAllowed())
        }
        if (list.isEmpty()) { problems.add("$name: no buttons found at all; did the screen open?"); return }
        val dead = ArrayList<String>()
        val unreachable = ArrayList<String>()
        for (t in list) {
            launch(args)
            // Reach it first (scrolling is not the answer looked for), read, then tap.
            var tries = 0
            while (spot(t) == null && tries < 6) { if (underStatusBar(t)) nudgeDown() else swipeUp(); tries++ }
            if (spot(t) == null) { unreachable.add(t.key); continue }
            val before = settled()
            val at = spot(t) ?: run { unreachable.add(t.key); null } ?: continue
            beat("$name: tap ${t.key}")
            frame("before")
            tapAt(at)
            if (settled() == before) {
                dead.add("${t.key} (${t.label.take(40)}) at ${at.center.x.toInt()},${at.center.y.toInt()}")
                // WHERE IT TAPPED AND WHAT LAY THERE (2026-12-14): a dead tap on CI's
                // small phone said only its name; this says what took the finger.
                android.util.Log.w("ButtonWalk", "$name dead ${t.key} at ${at.center} | roots ${roots().size} | " + underFinger(at.center))
                // A DEAD BUTTON LEAVES ITS PICTURE (2026-11-28): the screen before and
                // after the tap, so a dead tap on a stranger's emulator can be looked at.
                val safe = (name + "-" + t.key).replace(Regex("[^A-Za-z0-9]+"), "_").take(60)
                frame("dead-$safe-after")
                sh("mv /data/local/tmp/walk/buttonwalk-before.png /data/local/tmp/walk/dead-$safe-before.png")
            }
        }
        if (dead.isNotEmpty()) problems.add("$name: ${dead.size} button(s) changed nothing when tapped: ${dead.joinToString()}")
        // Found once and then not again is a flaky screen, not a dead button: said, not failed.
        if (unreachable.isNotEmpty()) println("ButtonWalk $name: could not reach again: ${unreachable.joinToString()}")
    }

    private fun walkAll(signedIn: Boolean) {
        val problems = ArrayList<String>()
        startWatchdog()
        // -e screens map,tree: only those (python3 scripts/android_walk.py --only ButtonWalk --screens map,tree).
        val only = InstrumentationRegistry.getArguments().getString("screens")?.split(",")?.filter { it.isNotBlank() }
        for ((name, args) in screens.filter { (only.isNullOrEmpty() || it.first in only) && (signedIn || it.first !in signedInOnly) }) {
            val label = name + if (signedIn) " (signed in)" else " (signed out)"
            runCatching { walk(label, name, if (signedIn) args + "-signed-in" else args, problems) }
                .onFailure { e ->
                    // The root cause too (2026-11-27: a coroutine failure was cut before its cause).
                    var root: Throwable = e
                    while (root.cause != null && root.cause !== root) root = root.cause!!
                    android.util.Log.e("ButtonWalk", "$label failed", e)
                    problems.add("$label: ${e.message?.take(200)}" + if (root !== e) " | cause: ${root.javaClass.name}: ${root.message?.take(200)} at ${root.stackTrace.take(4).joinToString(" < ")}" else "")
                }
            Thread.interrupted() // a stall's interrupt belongs to the screen it stopped
        }
        if (stalls.isNotEmpty()) problems.add("stood still ${STALL_MS / 1000}s (stacks in logcat, tag ButtonWalkStall): ${stalls.joinToString()}")
        assertTrue(problems.joinToString("\n"), problems.isEmpty())
    }

    @Test fun everyButtonAnswersSignedOut() = walkAll(signedIn = false)

    @Test fun everyButtonAnswersSignedIn() = walkAll(signedIn = true)
}
