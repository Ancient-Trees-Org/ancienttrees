// The routes between screens, walked with a finger on the emulator: the Android
// twin of ios AncientTreesUITests/FlowWalk.swift, flow for flow and identifier
// for identifier (review 2026-11-11: the iPhone walked 17 flows, Android 5).
// A screen that looks right but cannot be reached, or a gate that leaves you
// nowhere, only shows up here.
//
//   python3 scripts/android_walk.py          (takes the emulator lock)
//   cd android && ./gradlew connectedDebugAndroidTest
//
// Each flow is a list of steps. After every step the one invariant FlowWalk.swift
// asserts is checked: THERE IS ALWAYS A WAY BACK, a tab bar, a back control, or a
// sheet's own Cancel, Close or Done. Android's system back is not counted: the
// iPhone has none, and a screen whose only exit is a gesture the iPhone lacks is
// not the same screen. The frames go to the app's files (walk/), which
// scripts/android_walk.py pulls into out/android-walk/.

package app.ancienttrees

import android.content.Intent
import java.util.concurrent.TimeUnit
import android.net.Uri
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.SemanticsNodeInteraction
import androidx.compose.ui.test.click
import androidx.compose.ui.test.hasAnyAncestor
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.ComposeTestRule
import androidx.compose.ui.test.onAllNodesWithTag
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performImeAction
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.test.performTextInput
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipe
import androidx.compose.ui.test.swipeUp
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.Timeout
import org.junit.runner.RunWith

/** One thing a person does, and what to call the picture it leaves. */
class Step(val name: String, val act: Walker.() -> Unit)

/** The finger: taps by the iPhone's identifier or label, drags in fractions of the screen. */
@OptIn(ExperimentalTestApi::class)
class Walker(val rule: ComposeTestRule) {
    val slow = 45_000L

    /** A test tag, else the text a person reads, else what a screen reader says: the iPhone's identifier or label. */
    fun named(id: String): SemanticsMatcher = hasTestTag(id) or hasText(id) or reads(id) or hasContentDescription(id)

    /** Text() ties the last two words with a hard space when one would stand alone (Text.kt), so the same words read the same here. */
    private fun reads(words: String) = SemanticsMatcher("reads '$words' across a wrapped line") { n ->
        n.config.getOrElse(SemanticsProperties.Text) { emptyList() }.any { it.text.replace('\u00A0', ' ') == words }
    }

    fun exists(id: String): Boolean = rule.onAllNodes(named(id)).fetchSemanticsNodes().isNotEmpty()

    /** Tap ONCE IT IS THERE (FlowWalk.swift's tap: a sheet springs, a list fills, a push animates). */
    fun tap(id: String) {
        // There AND enabled: a button the screen is still unlocking (Delete waits for the word) is not there yet.
        rule.waitUntilAtLeastOneExists(named(id) and androidx.compose.ui.test.isEnabled(), slow)
        val node = rule.onAllNodes(named(id) and androidx.compose.ui.test.isEnabled()).onFirst()
        runCatching { node.performScrollTo() }
        node.performClick()
        rule.waitForIdle()
    }

    fun waitFor(id: String) = rule.waitUntilAtLeastOneExists(named(id), slow)

    fun type(id: String, text: String) {
        waitFor(id)
        rule.onAllNodes(named(id)).onFirst().performTextInput(text)
        // Then return, as FlowWalk.swift types "DELETE\n": the keyboard goes away and
        // the button under it can be reached (on CI it lay under the keyboard).
        runCatching { rule.onAllNodes(named(id)).onFirst().performImeAction() }
        // And wait for the keyboard to be gone and the sheet to settle: on CI a tap
        // made while it was still sliding away landed outside the sheet and closed it.
        runCatching { androidx.test.espresso.Espresso.closeSoftKeyboard() }
        Thread.sleep(1500)
        rule.waitForIdle()
    }

    /** A drag in fractions of the screen, so one number works on every phone. */
    fun drag(from: Float, to: Float) {
        rule.onRoot().performTouchInput {
            swipe(androidx.compose.ui.geometry.Offset(width / 2f, height * from), androidx.compose.ui.geometry.Offset(width / 2f, height * to), 400)
        }
        rule.waitForIdle()
    }

    fun swipeUp() {
        rule.onRoot().performTouchInput { swipeUp() }
        rule.waitForIdle()
    }

    /** The last rows under Getting there, clear of the three buttons that lie over the page's foot. */
    fun gettingThereRows() {
        waitFor("there-suggest")
        rule.onNodeWithTag("there-suggest").performScrollTo()
        drag(0.7f, 0.4f)
    }

    /** A tap at a point in fractions of the screen. */
    fun tapAt(x: Float, y: Float) {
        rule.onRoot().performTouchInput { click(androidx.compose.ui.geometry.Offset(width * x, height * y)) }
        rule.waitForIdle()
    }

    /**
     * The page's own back control, when there is one (FlowWalk.swift's back taps the
     * navigation bar's first button only if the bar has one). Whether a way back
     * exists is the invariant's question, asked after every step, not this one's.
     */
    fun back() {
        val m = hasContentDescription("Back") or hasContentDescription("Back to the map") or hasTestTag("back-to-map") or hasTestTag("draft-back")
        runCatching { rule.waitUntilAtLeastOneExists(m, 5_000) }
        if (rule.onAllNodes(m).fetchSemanticsNodes().isEmpty()) return
        rule.onAllNodes(m).onFirst().performClick()
        rule.waitForIdle()
    }

    /** The menu says this tab is the one in front. */
    fun onTab(tag: String): Boolean =
        rule.onAllNodes(hasTestTag(tag) and androidx.compose.ui.test.isSelected()).fetchSemanticsNodes().isNotEmpty()

    /** The phone's Back gesture or button, which the page's own arrow does not stand for. */
    fun systemBack() {
        androidx.test.platform.app.InstrumentationRegistry.getInstrumentation()
            .sendKeyDownUpSync(android.view.KeyEvent.KEYCODE_BACK)
        rule.waitForIdle()
    }

    /** The first tree card in whatever list is on screen; on the search screen a tree among the results. */
    fun firstCard(): SemanticsNodeInteraction {
        if (exists("Back to the map")) {
            // A lazy list composes only what is on screen, so the trees below the
            // places and species are not there to find: the Trees lane first.
            if (!exists("search-result-tree")) tap("Trees")
            waitFor("search-result-tree")
            return rule.onAllNodesWithTag("search-result-tree").onFirst()
        }
        // A tag on the map's rows and highlights, a description on Discover's tiles.
        // A feed scrolled past its shelves shows none: one more swipe, as a thumb would.
        repeat(3) { if (!exists("tree-card")) swipeUp() }
        waitFor("tree-card")
        return rule.onAllNodes(named("tree-card")).onFirst()
    }

    /** Somewhere to go that is not forward (FlowWalk.swift's hasAWayBack). */
    fun hasAWayBack(): Boolean {
        if (exists("tab-map")) return true
        // The map's list at its count bar hides the tab bar (build 42); the bar is the way back.
        if (exists("sheet-show-list") || exists("map-count")) return true
        // The camera's review: Retake is its way back to the viewfinder (UIImagePickerController's own).
        for (id in listOf("Back", "Back to the map", "back-to-map", "draft-back", "Cancel", "Close", "Done", "Not now", "camera-retake")) {
            if (exists(id)) return true
        }
        // A sheet you drag away: the grabber is the handle and the way out. On
        // Android a short sheet has no X (Sheet.kt, 2026-11-17): swipe, back, scrim.
        return listOf("spot-sheet", "signin-sheet", "people-sheet", "contribute-sheet", "brand-sheet").any { exists(it) }
    }
}

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class FlowWalk {
    // A HANG FAILS FAST, NAMING ITS TEST (2026-11-12: a CI walk sat 35 minutes after
    // test 1 until the job's 40 ran out, and said nothing). The stuck thread's
    // stack goes into the failure.
    @get:Rule(order = 0) val limit: Timeout = Timeout.builder().withTimeout(4, TimeUnit.MINUTES).withLookingForStuckThread(true).build()
    @get:Rule(order = 1) val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null
    private val walker by lazy { Walker(rule) }

    @After fun close() { scenario?.close() }

    /** The iPhone's launch: Amsterdam unless the flow names its own place, and the first -at wins. */
    private fun words(id: Int): String = ApplicationProvider.getApplicationContext<android.content.Context>().getString(id)

    private fun start(args: List<String>, data: Uri? = null) {
        val place = if (args.any { it.startsWith("-at=") }) emptyList() else listOf("-at=52.3731,4.8922")
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java).apply {
            putExtra("args", (place + listOf("-no-wall", "-AppleLocale=en_NL", "-reset-collection", "-reset-blocks", "-no-cover", "-no-review-prompt") + args).toTypedArray())
            if (data != null) { action = Intent.ACTION_VIEW; this.data = data }
        }
        scenario?.close()
        scenario = openApp(intent)
    }

    /** Walk one flow: launch, every step, a frame and the invariant after each. */
    private fun walk(flow: String, args: List<String>, vararg steps: Step) {
        start(args)
        // The catalogue is read before anything exists; the tab bar or a sheet means it is.
        // And the loading screen is gone: it lies over a tab bar that is already there, and
        // since 16 it keeps a tap to itself (a person cannot see that bar yet either).
        rule.waitUntil(walker.slow) { walker.hasAWayBack() && !walker.exists("launch-loading") }
        shoot(flow, 0, "launch")
        steps.forEachIndexed { i, step ->
            // A step that fails leaves its frame too: the picture says why.
            try { step.act(walker) } catch (e: Throwable) { shoot(flow, i + 1, step.name + "-FAILED"); throw e }
            // Long enough for a push, a sheet or a spring to land (FlowWalk.swift: 1.2 s).
            Thread.sleep(1200)
            rule.waitForIdle()
            shoot(flow, i + 1, step.name)
            assertTrue("$flow: after \"${step.name}\" there is no tab bar, no back control and nothing to dismiss", walker.hasAWayBack())
        }
    }

    /**
     * The frame, written by the shell to /data/local/tmp/walk/, which outlives the
     * app: gradle uninstalls it after the run, and android.yml pulls the folder
     * into the walk's artifact so a red step on CI comes with its picture.
     */
    private fun shoot(flow: String, n: Int, name: String) {
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        fun sh(cmd: String) = ui.executeShellCommand(cmd).close()
        sh("mkdir -p /data/local/tmp/walk")
        sh("screencap -p /data/local/tmp/walk/" + "%s__%02d-%s.png".format(flow, n, name))
        Thread.sleep(300)
    }

    // A signed-in account, because signed out is a different and much shorter app.
    private val signedIn = listOf("-signed-in", "-collected=ams_001,ams_002")

    // MARK: - the flows, in FlowWalk.swift's order

    // The one that was broken: two doors to the profile editor and a way back out of both.
    @Test fun settings() = walk("settings", listOf("-tab=2") + signedIn,
        Step("gear") { tap("mytrees-settings") },
        Step("your-own-card") { tap("profile-signin") },
        Step("cancel-the-editor") { tap("Cancel") },
        Step("back-to-my-trees") { back() },
    )

    // THE PHONE'S OWN BACK, not the arrow on the page (the user walk on 16, 2026-12-16):
    // with My trees fully up, the first Back on Activity or Settings lowered the hidden
    // sheet behind the page and the page stayed. The arrow always worked, so no walk saw it.
    @Test fun systemBackLeavesAPageOverAFullSheet() = walk("system-back-full-sheet", listOf("-tab=2", "-sheet=full") + signedIn,
        Step("open-settings") { tap("Settings"); waitFor("Back") },
        Step("the-phone-back-closes-it") {
            systemBack()
            rule.waitUntil(5_000) { !exists("Back") }
            waitFor("tab-map")
        },
    )

    // And a tab left with its sheet up or a card open keeps its Back to itself.
    @Test fun systemBackOnAnotherTabIsThatTabs() = walk("system-back-other-tab", listOf("-tab=2", "-sheet=full") + signedIn,
        Step("to-discover") { tap("tab-discover"); rule.waitUntil(5_000) { onTab("tab-discover") } },
        Step("back-goes-to-the-map") {
            systemBack()
            rule.waitUntil(5_000) { onTab("tab-map") }
        },
    )

    @Test fun systemBackWithACardOpenOnTheMap() = walk("system-back-map-card", listOf("-tab=0", "-select=ams_001", "-sheet=card", "-at=52.37,4.89") + signedIn,
        Step("to-discover") { tap("tab-discover"); rule.waitUntil(5_000) { onTab("tab-discover") } },
        Step("back-goes-to-the-map") {
            systemBack()
            rule.waitUntil(5_000) { onTab("tab-map") }
        },
    )

    // The sheet: raising it from the header moves the sheet rather than opening something.
    @Test fun myTreesSheet() = walk("my-trees-sheet", listOf("-tab=2") + signedIn,
        Step("drag-the-header-up") { drag(0.55f, 0.16f) },
        Step("scroll-the-list") { swipeUp() },
        Step("drag-back-down") { drag(0.22f, 0.75f) },
    )

    // The map's sheet and the page it leads to; a tree page from a tab keeps its back.
    @Test fun mapToATree() = walk("map-to-a-tree", listOf("-tab=0"),
        // A TAP: at peek the sheet takes no taps of its own and one anywhere raises it.
        Step("raise-the-sheet") { tap("map-count") },
        Step("open-the-first-tree") {
            drag(0.6f, 0.1f)
            Thread.sleep(1000)
            firstCard().performClick()
        },
        Step("back-to-the-map") { back() },
    )

    // TREES OPENED IN A ROW (the release check, 2026-12-06; iOS build 48 crashed on
    // the fifth or sixth tree opened from the map inside a minute, and every walk
    // opened one). Open, back, the next, at a person's pace, quicker, then as fast
    // as a thumb goes; after each step there is still a way back. The ledger row is
    // android-photo-list-shrank in data/crash-replays.json.
    @Test fun rapidTreeOpens() = walk("rapid-tree-opens", listOf("-tab=0", "-at=52.5200,13.4050") + signedIn,
        Step("raise-the-list") {
            tap("map-count")
            Thread.sleep(1000)
            drag(0.6f, 0.1f)
            Thread.sleep(1000)
            waitFor("tree-card")
        },
        Step("open-eighteen-trees") {
            for (pause in listOf(1200L, 500L, 150L)) {
                for (i in 0 until 6) {
                    val cards = rule.onAllNodes(named("tree-card"))
                    val n = cards.fetchSemanticsNodes().size
                    if (n == 0) break
                    cards[i % n].performClick()
                    Thread.sleep(pause)
                    back()
                    Thread.sleep(pause)
                    assertTrue("no way back after tree ${i + 1} at a $pause ms pace", hasAWayBack())
                }
            }
        },
    )

    // TAPS DURING A COLD START (build 9: one first launch froze about 37 s in on
    // Android 13, no trace). A person taps the map while it is still drawing; twelve
    // seconds of taps from the first frame, then the app must answer as usual.
    @Test fun coldStartTaps() {
        start(listOf("-tab=0"))
        val points = listOf(0.5f to 0.4f, 0.3f to 0.6f, 0.7f to 0.3f, 0.5f to 0.55f)
        val ends = System.currentTimeMillis() + 12_000
        var i = 0
        while (System.currentTimeMillis() < ends) {
            val (x, y) = points[i % points.size]
            runCatching { walker.tapAt(x, y) }
            Thread.sleep(250)
            i++
        }
        rule.waitUntil(walker.slow) { walker.hasAWayBack() && !walker.exists("launch-loading") }
        shoot("cold-start-taps", 1, "after-$i-taps")
    }

    // THE LIST MOVES THE SHEET THE WAY THE FINGER GOES (Hidde on his Samsung,
    // 2026-11-17: up from half the list "scrollt niet mee"; the sheet fell to peek
    // instead, the scroll connection's sign was turned round). Up from half on the
    // list itself, not the grabber, reaches the page, where the Map pill stands.
    @Test fun theListFollowsTheFinger() = walk("list-follows-the-finger", listOf("-tab=0"),
        Step("raise-the-sheet") { tap("map-count") },
        Step("drag-the-list-up") {
            Thread.sleep(1000)
            drag(0.8f, 0.3f)
            Thread.sleep(1000)
            assertTrue("dragging the list up from half did not take the sheet to the page", exists("map-pill"))
        },
    )

    // AIRBNB'S WAY DOWN AND BACK (build 42): the Map pill drops the list to its count
    // bar and the tab bar steps away; a tap on the bar brings both back.
    @Test fun mapPillAndBack() = walk("map-pill-and-back", listOf("-tab=0", "-sheet=full"),
        Step("tap-the-map-pill") {
            tap("map-pill")
            rule.waitUntilDoesNotExist(hasTestTag("tab-map"), slow)
            assertTrue("the Map pill did not bring the list down to its count bar", exists("map-count") || exists("sheet-show-list"))
        },
        Step("tap-the-count-bar") {
            tap(if (exists("sheet-show-list")) "sheet-show-list" else "map-count")
            waitFor("tab-map")
        },
    )

    // The camera in the bar is gated; a gate that leaves you nowhere is worse than none.
    @Test fun collectGate() = walk("collect-gate", listOf("-tab=0"),
        Step("tap-the-camera") { tap("tab-collect"); waitFor("signin-sheet") },
    )

    // Beside the Hortus and Wertheimpark, four of ours within 80 m, so the list leads (as the iPhone's walk).
    // WHICH ONE IS IT: compare, come back without committing, pick it, done.
    @Test fun whichOneIsIt() = walk("which-one-is-it", listOf("-collect", "-collect-identify", "-at=52.3666,4.9084") + signedIn,
        Step("compare-a-candidate") { tap("collect-candidate-0") },
        Step("back-to-the-list") { tap("Back to the list") },
        Step("compare-it-again") { tap("collect-candidate-0") },
        Step("say-it-is-the-one") { tap("collect-this-is-the-one") },
        Step("done") { tap("collect-done") },
    )

    // ADDING A TREE WE DO NOT MAP: back first and keep editing (a draft lost by one
    // tap is the fault to catch), then save, which leaves the page standing.
    @Test fun addATreeDraft() = walk("add-a-tree-draft", listOf("-collect", "-collect-describe") + signedIn,
        Step("try-to-leave") { tap("draft-back") },
        Step("keep-editing") { tap("Keep editing") },
        // Typed on the page itself, and Save straight from the field: the words
        // still being typed have to be on the tree (2026-12-23).
        Step("type-the-age") {
            waitFor("edit-tree-age")
            rule.onNode(hasSetTextAction() and hasAnyAncestor(hasTestTag("edit-tree-age")), useUnmergedTree = true).performTextInput("150 years")
        },
        Step("save-it") { tap("draft-save"); waitFor("saved-share") },
        Step("confirmed") {
            tap("saved-done")
            // Among your own trees, not on the page it was filled in on (2026-12-30).
            waitFor("mine-tile")
            tap("mine-tile")
            waitFor("own-age")
            assertTrue("the age still being typed was lost on Save", exists("150 years"))
        },
    )

    // "Add a new tree" from the list ends on the new tree's draft page, near and far.
    @Test fun addNewTreeFromTheList() = walk("add-new-tree-from-the-list", listOf("-collect", "-collect-identify") + signedIn,
        Step("it-is-none-of-these") { tap("collect-none-of-these") },
        Step("the-draft-page") { tap("draft-save") },
    )

    // Your own tree right here is the question, also with one of ours further on
    // (AddFlowWalk, 2026-12-30).
    @Test fun yourOwnTreeHereLeads() = walk("your-own-tree-here", listOf("-collect", "-collect-identify", "-mine-demo", "-mine-here", "-at=52.2110,5.2890") + signedIn,
        Step("yours-first") {
            waitFor("collect-yours-0")
            assertTrue("asks about a new tree with yours at 0 m", !exists(words(R.string.cf_new_tree_q)))
        },
    )

    // Search leaves its own way back to the tree you are adding (AddSearchWalk; Hidde, 2026-12-30).
    @Test fun theSearchLeavesTheWayToANewTree() = walk("add-search-and-back", listOf("-collect", "-collect-identify", "-at=52.3666,4.9084") + signedIn,
        Step("search") { type("collect-search", "lime") },
        Step("back") { tap("collect-search-back"); waitFor("collect-none-of-these") },
        Step("add") { tap("collect-none-of-these"); waitFor("draft-save") },
    )

    @Test fun addNewTreeFromTheFarList() = walk("add-new-tree-from-the-far-list",
        listOf("-collect", "-collect-identify", "-at=37.4260,-6.0080") + signedIn,
        Step("it-is-none-of-these") { tap("collect-none-of-these") },
        Step("the-draft-page") { tap("draft-save") },
    )

    // A WRONG PIN (Seville, 2026-10-15): the far list offers the closest trees, a tap asks once, it collects.
    @Test fun aTreeWhosePinIsWrong() = walk("a-tree-whose-pin-is-wrong",
        listOf("-collect", "-collect-identify", "-at=37.4260,-6.0080") + signedIn,
        Step("one-of-ours") { tap("collect-one-of-ours") },
        Step("pick-a-far-tree") { tap("collect-candidate-0") },
        Step("say-it-is-the-one") { tap("collect-this-is-the-one") },
        Step("done") { tap("collect-done") },
    )

    // The honest exit, which must never lose a photograph, and goes on to the tree
    // page with the shortlist on top (Hidde, 2026-12-01), then Send and the thanks.
    // In Florence's Giardino dei Semplici, five of ours within 70 m: the list leads
    // there and "I'm not sure which" is offered (it is only within 80 m).
    @Test fun notSureWhich() = walk("not-sure-which", listOf("-collect", "-collect-identify", "-at=43.77860,11.26140") + signedIn,
        Step("the-list-leads") { waitFor("collect-not-sure"); Thread.sleep(1_500) },
        Step("say-you-cannot-tell") { tap("collect-not-sure"); waitFor("unsure-card") },
        Step("send-it") { tap("draft-save"); waitFor("collect-unsure-done") },
        Step("done") { tap("collect-unsure-done") },
    )

    // FIND PEOPLE: the demo people have no account, so a tap only has to turn the button and stay.
    @Test fun findPeople() = walk("find-people", listOf("-tab=2", "-people", "-people-demo") + signedIn,
        Step("follow-the-first") { tap("person-follow") },
        Step("unfollow-again") { tap("person-follow") },
        Step("back") { back() },
    )

    // MODERATION: the sequence a store reviewer taps.
    @Test fun reportAndBlock() = walk("report-and-block", listOf("-tab=2", "-people", "-people-demo") + signedIn,
        Step("open-the-ellipsis") { tap("person-more") },
        Step("choose-report") { tap("Report this person") },
        Step("pick-a-reason") { tap("An offensive name or picture") },
        Step("close-the-thank-you") { tap("report-thanks-done") },
    )

    // The way in from a search.
    @Test fun searchToATree() = walk("search-to-a-tree", listOf("-search=lis"),
        Step("first-result") { firstCard().performClick() },
        Step("back") { back() },
    )

    // Discover, and the page under it.
    @Test fun discoverToACity() = walk("discover-to-a-city", listOf("-tab=1"),
        Step("scroll-the-feed") { swipeUp() },
        Step("open-something") { firstCard().performClick() },
        Step("back") { back() },
    )

    // A TAB KEEPS ITS STATE WHILE YOU ARE AWAY (Hidde on build 9, 2026-11-29: Feed,
    // Near you, another tab, back, and it said Everyone; Pages.kt BackOnlyWhen).
    @Test fun aTabKeepsItsFilter() = walk("a-tab-keeps-its-filter", listOf("-tab=4", "-at=52.3731,4.8922"),
        Step("near-you") { tap("feed-filter-near") },
        Step("to-discover") { tap("Discover") },
        Step("back-to-feed") {
            tap("Feed")
            val kept = rule.onAllNodes(
                androidx.compose.ui.test.hasAnyAncestor(hasTestTag("feed-filter-near")) and androidx.compose.ui.test.isSelected(),
            ).fetchSemanticsNodes().isNotEmpty() || rule.onAllNodes(
                hasTestTag("feed-filter-near") and androidx.compose.ui.test.isSelected(),
            ).fetchSemanticsNodes().isNotEmpty()
            assertTrue("back on the Feed tab, Near you is no longer chosen", kept)
        },
    )

    // THE MENU NEVER LEAVES ON A FIRST TAB SWITCH (Hidde's Samsung, 2026-12-13: just
    // after signing in, while the app still loaded, the bottom menu flickered away
    // between tabs). Frame by frame, with the clock held: every frame after a tap on
    // a tab not opened before still has the tab bar.
    @Test fun theMenuStaysOnAFirstTabSwitch() {
        // A fresh start for each tab: the paused clock leaves a tap's events behind,
        // and the next tap could not be injected.
        for (tab in listOf("tab-discover", "tab-feed", "tab-my-trees")) {
            start(emptyList())
            rule.waitUntil(walker.slow) { walker.exists("tab-map") }
            rule.waitForIdle()
            rule.mainClock.autoAdvance = false
            rule.onNodeWithTag(tab).performClick()
            repeat(6) { frame ->
                rule.mainClock.advanceTimeByFrame()
                val seen = listOf("tab-map", "tab-collect", tab).joinToString { t ->
                    t + "=" + rule.onAllNodesWithTag(t, useUnmergedTree = true).fetchSemanticsNodes().size
                }
                assertTrue("frame ${frame + 1} after the first tap on $tab: no tab bar ($seen)",
                    rule.onAllNodesWithTag("tab-map", useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty())
            }
            rule.mainClock.autoAdvance = true
            rule.waitForIdle()
        }
    }

    // PEOPLE YOU MAY KNOW (FeedPeople.swift; Hidde 2026-11-29 missed it on Android):
    // Following with nobody followed opens on the row, a card follows and goes.
    @Test fun peopleYouMayKnow() = walk("people-you-may-know", listOf("-tab=4", "-people-demo") + signedIn,
        Step("following") { tap("feed-filter-following") },
        Step("the-row") { waitFor("feed-people"); waitFor("feed-person") },
        Step("follow") { tap("feed-person-follow") },
        Step("not-now") { tap("feed-person-dismiss") },
    )

    // WANT TO VISIT FRAMES ITS TREES, EACH WITH THE BOOKMARK (build 45 pass 3, the
    // iPhone beside Android): opened on the lane and after a switch. Judged by frame.
    @Test fun wantToVisitFramesItsTrees() = walk("want-frames-its-trees",
        listOf("-tab=2", "-lane=want", "-signed-in", "-collected=ams_001,ams_002", "-saved=brn_001,brn_006,brn_004"),
        Step("opened-on-want") { Thread.sleep(2_500) },
        Step("collected") { tap("Collected"); Thread.sleep(2_500) },
        Step("want-again") { tap("Want to visit"); Thread.sleep(2_500) },
    )

    // BUILD 45 PASS 3's small differences, for the frames: the Feed's tiles (byline
    // right under the name) and its edge-to-edge switch line; Discover's Trending
    // peek and a place line with a distance. Judged by frame beside the iPhone.
    @Test fun passThreeFrames() = walk("pass-three", listOf("-tab=4", "-AppleLocale=en_NL"),
        Step("feed-grid") { waitFor("feed-tile-title"); Thread.sleep(2_000) },
        Step("discover") { tap("Discover"); Thread.sleep(3_000) },
        Step("discover-down") { drag(0.8f, 0.35f); Thread.sleep(1_500) },
        Step("discover-further") { drag(0.8f, 0.35f); Thread.sleep(1_500) },
    )

    // LARGE TEXT (build 45 walk 2 on the iPhone, carried to Android 2026-12-01): at
    // the phone's largest text the Feed's chips keep their whole words in a row that
    // scrolls, Trending's names wrap, Settings puts the value under the title.
    @Test fun largeTextFrames() {
        val ui = androidx.test.platform.app.InstrumentationRegistry.getInstrumentation().uiAutomation
        fun shell(cmd: String) = ui.executeShellCommand(cmd).close()
        shell("settings put system font_scale 2.0")
        try {
            walk("large-text", listOf("-tab=4", "-AppleLocale=en_NL"),
                Step("feed-chips") { waitFor("feed-filter-everyone"); Thread.sleep(2_000) },
                Step("discover") { tap("Discover"); Thread.sleep(3_000) },
                Step("discover-trending") { drag(0.8f, 0.35f); Thread.sleep(1_500) },
            )
            walk("large-text-settings", listOf("-tab=2", "-settings") + signedIn,
                Step("settings") { Thread.sleep(2_000) },
            )
        } finally {
            shell("settings put system font_scale 1.0")
        }
    }

    // The lane picker, reported dead three times on the iPhone before it was pinned.
    @Test fun myTreesLanes() = walk("my-trees-lanes", listOf("-tab=2") + signedIn,
        Step("raise-the-sheet") { drag(0.55f, 0.16f) },
        Step("favourites") { tap("Want to visit") },
        Step("back-to-my-trees") { tap("Collected") },
    )

    // THE ROUTE TO DELETING AN ACCOUNT (store rule): the tap is the assertion; it stops at Cancel.
    @Test fun deleteAccountRoute() = walk("delete-account-route", listOf("-tab=2", "-settings") + signedIn,
        Step("open-account") { tap("settings-account") },
        Step("type-the-word") { type("delete-confirm-field", "DELETE") },
        Step("delete-asks-first") { tap("delete-confirm-button") },
        Step("cancel") { tap("delete-cancel") },
    )

    // Settings all the way down: sign out asks first rather than acts.
    @Test fun settingsBottom() = walk("settings-bottom", listOf("-tab=2", "-settings") + signedIn,
        Step("scroll-to-the-bottom") { swipeUp(); swipeUp() },
        Step("sign-out-asks-first") { tap("settings-signout") },
        Step("cancel") { tap("signout-cancel") },
    )

    // MARK: - Android's own, kept from the first walk

    @Test fun keepingATreeAsksToSignInFirst() = walk("save-gate", listOf("-open=tree:ams_001"),
        Step("save") { tap("tree-save"); waitFor("signin-sheet") },
    )

    // Suggest an edit under Getting there, and "+ Add" in the facts row, both ask first
    // (SignedOutWalk.swift); cad_001 has no girth and no height.
    @Test fun suggestingAnEditAsksToSignInFirst() = walk("suggest-gate", listOf("-open=tree:cad_001"),
        Step("the-rows") { gettingThereRows() },
        Step("suggest") { tap("there-suggest"); waitFor("signin-sheet") },
    )

    @Test fun addingAFactAsksToSignInFirst() = walk("add-fact-gate", listOf("-open=tree:cad_001"),
        Step("add") { tap("tree-add-facts"); waitFor("signin-sheet") },
    )

    // Signed in, each opens its own form. Nothing is sent.
    @Test fun addingAFactOpensItsThreeFields() = walk("add-fact", listOf("-open=tree:cad_001", "-signed-in"),
        Step("add") { tap("tree-add-facts"); waitFor("facts-age"); waitFor("facts-girth"); waitFor("facts-height"); waitFor("facts-send") },
        Step("type-a-height") { 
            rule.onNode(androidx.compose.ui.test.hasSetTextAction() and androidx.compose.ui.test.hasAnyAncestor(hasTestTag("facts-height"))).performTextInput("21")
            waitFor("21")
         },
    )

    @Test fun suggestAnEditOpensFromGettingThere() = walk("suggest-edit", listOf("-open=tree:cad_001", "-signed-in"),
        Step("the-rows") { gettingThereRows() },
        Step("suggest") { tap("there-suggest"); waitFor("suggest-height") },
        Step("the-height") { rule.onNodeWithTag("suggest-height").performScrollTo() },
    )

    // The fake session acts signed in, as the iPhone's -signed-in does (Account.swift:207):
    // the bookmark fills instead of asking.
    @Test fun aSaveSignedInFillsTheBookmark() = walk("save-signed-in", listOf("-open=tree:ams_001", "-signed-in"),
        Step("save") {
            tap("tree-save")
            rule.waitUntilAtLeastOneExists(hasTestTag("tree-save") and SemanticsMatcher.expectValue(SemanticsProperties.Selected, true), slow)
            assertTrue("signed in, save still asked to sign in", !exists("signin-sheet"))
        },
    )

    // Signed in, the camera opens the collect intro, not the sign-in sheet (FlowWalk's signed-in camera).
    @Test fun theCameraSignedInOpensTheIntro() = walk("camera-signed-in", listOf("-tab=0", "-signed-in"),
        Step("tap-the-camera") {
            tap("tab-collect")
            waitFor("add-start")
            assertTrue("signed in, the camera still asked to sign in", !exists("signin-sheet"))
        },
    )

    // MARK: - the camera inside the app (ui/InAppCamera.kt; Hidde, 2026-12-02: "yes",
    // to a walk that keeps it from breaking unseen). The emulator's camera is a
    // drawn room; what is checked is that the photograph never leaves the app and
    // lands where it was asked for. A phone without a camera skips these.

    /** Camera allowed. Refusing it cannot be done here: Android ends the app's process, this test's with it. */
    private fun cameraAllowed() {
        val ctx = InstrumentationRegistry.getInstrumentation().targetContext
        org.junit.Assume.assumeTrue("no camera on this emulator", ctx.packageManager.hasSystemFeature(android.content.pm.PackageManager.FEATURE_CAMERA_ANY))
        InstrumentationRegistry.getInstrumentation().uiAutomation.grantRuntimePermission(ctx.packageName, android.Manifest.permission.CAMERA)
    }

    /** The shutter, once the viewfinder is live, then Use photo. */
    private fun Walker.shootAndUse() {
        waitFor("in-app-camera")
        tap("camera-shutter")
        waitFor("camera-retake")
        tap("camera-use")
        rule.waitUntilDoesNotExist(hasTestTag("in-app-camera"), slow)
    }

    // A photograph from the Collect tab, taken inside the app, opens the flow with it:
    // the shortlist near Amsterdam, or the page a new tree opens on, or where it stands.
    @Test fun theCameraTakesAPhotographInsideTheApp() {
        cameraAllowed()
        walk("camera-inside-the-app", listOf("-tab=0") + signedIn,
            Step("open-the-camera") { tap("tab-collect"); tap("add-start"); waitFor("camera-shutter") },
            // On a 16:9 phone (720x1280, the small-phone walk on 16) the picture lay over the X.
            Step("the-picture-leaves-the-buttons-free") {
                fun box(id: String) = rule.onAllNodes(hasTestTag(id), useUnmergedTree = true).onFirst().fetchSemanticsNode().let {
                    androidx.compose.ui.geometry.Rect(it.positionInWindow, androidx.compose.ui.geometry.Size(it.size.width.toFloat(), it.size.height.toFloat()))
                }
                val picture = box("camera-preview")
                for (id in listOf("camera-close", "camera-shutter")) {
                    org.junit.Assert.assertFalse("the picture lies over $id: $picture, ${box(id)}", picture.overlaps(box(id)))
                }
            },
            Step("shoot") { tap("camera-shutter"); waitFor("camera-retake") },
            Step("retake") { tap("camera-retake"); waitFor("camera-shutter") },
            Step("shoot-and-use") {
                shootAndUse()
                rule.waitUntil(slow) { listOf("draft-back", "collect-none-of-these", "Where does it stand?").any { exists(it) } }
            },
        )
    }

    // THE CASE IT WAS BUILT FOR: a tree being added lives in memory only, and a
    // further photograph through the phone's camera app lost all of it when Android
    // ended the app behind the camera. Far from any tree the photograph opens a new
    // tree's page; a further one comes back to the same page, the first still there.
    @Test fun aFurtherPhotographKeepsTheTreeBeingAdded() {
        cameraAllowed()
        walk("camera-further-photo", listOf("-tab=0", "-at=68.35,18.83") + signedIn,
            Step("first-photograph") {
                tap("tab-collect")
                tap("add-start")
                shootAndUse()
                waitFor("edit-tree-add-photo")
            },
            Step("a-further-one") {
                tap("edit-tree-add-photo")
                tap("Take a photograph")
                shootAndUse()
                rule.waitUntilAtLeastOneExists(hasTestTag("edit-tree-photo-1"), slow)
                assertTrue("the tree being added was lost after a further photograph", exists("draft-back"))
            },
        )
    }

    // Refused for good: the iPhone's sheet with Open Settings and a way on, never a dead button.
    // -camera-refused: the state after Android's second no (InAppCamera.cameraRefusedForTest).
    @Test fun aRefusedCameraShowsTheWayOn() {
        walk("camera-refused", listOf("-tab=0", "-camera-refused") + signedIn,
            Step("tap-the-camera") {
                tap("tab-collect")
                tap("add-start")
                waitFor("Open Settings")
                waitFor("Choose a photo instead")
                assertTrue("a refused camera still opened the viewfinder", !exists("in-app-camera"))
            },
        )
    }

    // A LIBRARY PHOTOGRAPH THAT DOES NOT SAY WHERE (LibraryPicker.swift, iNaturalist):
    // never refused, it asks where the tree stands. The system picker cannot be
    // driven from a test, so the walk starts on the step it leads to (-collect-place,
    // the sweep's frame) and places the pin.
    @Test fun aLibraryPhotoWithoutAPlaceAsksWhereItStands() = walk("library-photo-no-place",
        listOf("-collect", "-collect-place") + signedIn,
        Step("asks-where-it-stands") { waitFor("Where does it stand?"); waitFor("collect-place-confirm") },
        // The keyboard lifted the button over the suggestions on a small phone.
        Step("typing-clears-the-foot") {
            tap("pin-address")
            rule.waitUntil(slow) { !exists("collect-place-confirm") }
            androidx.test.espresso.Espresso.closeSoftKeyboard()
            waitFor("collect-place-confirm")
        },
        // It opens on the region (feedback 2423): the button zooms in first, then places.
        Step("zoom-in-first") { waitFor(words(R.string.cf_zoom_to_tree)); tap("collect-place-confirm") },
        // Where the phone is is not an answer: the pin waits until the map was moved.
        Step("move-the-map") {
            waitFor(words(R.string.cf_move_to_tree))
            // The system's own swipe: a Compose one does not reach the map's view.
            val ui = androidx.test.platform.app.InstrumentationRegistry.getInstrumentation()
            val m = ui.targetContext.resources.displayMetrics
            android.os.ParcelFileDescriptor.AutoCloseInputStream(ui.uiAutomation.executeShellCommand(
                "input swipe ${m.widthPixels / 2} ${m.heightPixels * 6 / 10} ${m.widthPixels * 3 / 10} ${m.heightPixels * 45 / 100} 400",
            )).use { it.readBytes() }
        },
        Step("the-tree-is-here") { waitFor(words(R.string.cf_tree_is_here)); tap("collect-place-confirm") },
    )

    @Test fun aLinkFromTheWebsiteOpensItsTree() {
        start(emptyList(), data = Uri.parse("https://ancienttrees.app/athens/transplanted-olive-of-megali-tou-genous-scholis"))
        walker.waitFor("tree-page")
    }

    // MARK: - two faults Hidde found on his Samsung that no step looked for (2026-11-17)

    /**
     * THE KEYBOARD MAKES ROOM; IT NEVER PUSHES THE SCREEN UP. Without
     * windowSoftInputMode="adjustResize" Android panned the whole window when a field
     * took focus, so the search field and "Recent" went off the top ("gaat helemaal
     * bad bij het inklikken van zoeken"). A pan moves the window, not the layout, so
     * the field's own bounds look fine to Compose: the test asks the window's mode,
     * and then that the focused field still stands on the screen.
     */
    @Test fun theKeyboardLeavesTheFieldInView() {
        start(listOf("-tab=1"))
        rule.waitUntil(walker.slow) { walker.hasAWayBack() && !walker.exists("launch-loading") }
        scenario!!.onActivity { a ->
            val adjust = a.window.attributes.softInputMode and android.view.WindowManager.LayoutParams.SOFT_INPUT_MASK_ADJUST
            assertTrue("the window must resize for the keyboard, not pan (AndroidManifest windowSoftInputMode)",
                adjust == android.view.WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE)
            // PORTRAIT ONLY, as the iPhone (UISupportedInterfaceOrientations_iPhone =
            // Portrait); Android turned the app sideways (Hidde, 2026-11-17).
            assertTrue("the app must stay upright (AndroidManifest screenOrientation)",
                a.requestedOrientation == android.content.pm.ActivityInfo.SCREEN_ORIENTATION_PORTRAIT)
        }
        walker.tap("explore-search")
        val field = androidx.compose.ui.test.hasSetTextAction()
        rule.waitUntilAtLeastOneExists(field, walker.slow)
        rule.onAllNodes(field).onFirst().performClick()
        Thread.sleep(1500)
        rule.waitForIdle()
        shoot("keyboard-field", 1, "focused")
        val top = rule.onAllNodes(field).onFirst().fetchSemanticsNode().positionOnScreen.y
        assertTrue("with the keyboard up the search field went off the top of the screen (y = $top)", top >= 0f)
    }

    /**
     * A SEARCH NEVER LEAVES A TAB WITHOUT ITS MENU. A place picked in Discover's
     * search goes to the map while Discover's search stays open behind it; the bar
     * was hidden for that search on every tab, so the map had no menu and no way to
     * another tab ("opeens geen menu meer"). hasAWayBack counted the map's count
     * bar as a way back, which is why no walk caught it.
     */
    @Test fun aPlaceFromDiscoverSearchKeepsTheMenu() {
        start(listOf("-tab=1"))
        rule.waitUntil(walker.slow) { walker.hasAWayBack() && !walker.exists("launch-loading") }
        walker.tap("explore-search")
        val field = androidx.compose.ui.test.hasSetTextAction()
        rule.waitUntilAtLeastOneExists(field, walker.slow)
        rule.onAllNodes(field).onFirst().performTextInput("Baarn")
        val place = hasText("Netherlands ·", substring = true)
        rule.waitUntilAtLeastOneExists(place, walker.slow)
        rule.onAllNodes(place).onFirst().performClick()
        Thread.sleep(2000)
        rule.waitForIdle()
        shoot("discover-search-place", 1, "on-the-map")
        assertTrue("a place from Discover's search opened the map without its tab bar", walker.exists("tab-map"))
    }
}
