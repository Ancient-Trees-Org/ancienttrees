// Signed in for real: the Android twin of ios AncientTreesUITests/SignedInRoundTrip.swift.
// A save goes to the server, survives closing the app, and comes off again, on the
// test account apptest@ancienttrees.app (scripts/test_session.py; ours, never a
// reader, so nothing here is counted). Hidde, 2026-11-10: "can you test with
// actual test accounts".
//
//   python3 scripts/android_walk.py      (makes the session and passes it as AT_SESSION)
//
// Without AT_SESSION the test is skipped, never faked: the fake signed-in state
// cannot write, so it proves nothing about the server.

package app.ancienttrees

import android.content.Intent
import java.util.concurrent.TimeUnit
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.isSelected
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.After
import org.junit.Assume.assumeTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.Timeout
import org.junit.runner.RunWith

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class SignedInRoundTrip {
    // A HANG FAILS FAST, NAMING ITS TEST (2026-11-12: a CI walk sat 35 minutes after
    // test 1 until the job's 40 ran out, and said nothing). The stuck thread's
    // stack goes into the failure.
    @get:Rule(order = 0) val limit: Timeout = Timeout.builder().withTimeout(4, TimeUnit.MINUTES).withLookingForStuckThread(true).build()
    @get:Rule(order = 1) val rule = createEmptyComposeRule()
    private var scenario: ActivityScenario<MainActivity>? = null
    private var session = ""
    private val slow = 45_000L

    /** A tree with a photograph in Athens, as the iPhone's round trip uses. */
    private val tree = "ath_004"

    @Before fun session() {
        session = InstrumentationRegistry.getArguments().getString("AT_SESSION").orEmpty()
        assumeTrue("no test-account session (AT_SESSION)", session.isNotEmpty())
    }

    @After fun close() { scenario?.close() }

    private fun open() {
        scenario?.close()
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java).apply {
            putExtra("args", arrayOf("-no-wall", "-no-cover", "-at=37.9715,23.7275", "-open=tree:$tree"))
            putExtra("AT_TEST_SESSION", session)
        }
        scenario = ActivityScenario.launch(intent)
        rule.waitUntilAtLeastOneExists(hasTestTag("tree-save"), slow)
    }

    /** The account's saves arrive a moment after the page: wait for the server's answer. */
    private fun waitSaved(saved: Boolean) {
        val m = hasTestTag("tree-save") and (if (saved) isSelected() else SemanticsMatcher("not selected") {
            it.config.getOrElseNullable(androidx.compose.ui.semantics.SemanticsProperties.Selected) { null } == false
        })
        rule.waitUntilAtLeastOneExists(m, slow)
    }

    @Test fun aSaveReachesTheServerAndComesBack() {
        open()
        // Start from not saved, whatever an earlier run left.
        rule.waitForIdle()
        Thread.sleep(4000)
        val already = rule.onNodeWithTag("tree-save").fetchSemanticsNode().config
            .getOrElseNullable(androidx.compose.ui.semantics.SemanticsProperties.Selected) { null } == true
        if (already) {
            rule.onNodeWithTag("tree-save").performClick()
            waitSaved(false)
            Thread.sleep(2000)
        }

        rule.onNodeWithTag("tree-save").performClick()
        waitSaved(true)
        Thread.sleep(2000)

        // Closed and opened again: the save came back from the server, not from memory.
        open()
        waitSaved(true)

        // And off again, the same way, which is also the clean-up.
        rule.onNodeWithTag("tree-save").performClick()
        waitSaved(false)
        Thread.sleep(2000)
        open()
        waitSaved(false)
    }

    /**
     * COLLECTED, REMOVED, UNDONE, REMOVED (2026-12-08, Hidde: "app en web dezelfde
     * quality assurance"; the website's signed_in walk does the same). Collecting
     * itself takes a photograph, which a test cannot take, so the tick is planted on
     * the server as the camera's upload would leave it; then the tree page's own
     * Remove from collected, its Undo, and Remove again, each read back from the
     * server. Ends with no tick, which is also the clean-up.
     */
    @Test fun aCollectedTreeComesOffAndUndoPutsItBack() {
        val parts = session.split("|")
        val access = parts[0]
        val uid = parts.getOrElse(2) { "" }
        val visited = "/rest/v1/visited?tree_id=eq.$tree&select=tree_id"
        fun onServer(): Boolean = kotlinx.coroutines.runBlocking { app.ancienttrees.account.Supa.rows(visited, access).isNotEmpty() }
        fun waitServer(want: Boolean) {
            val until = System.currentTimeMillis() + slow
            while (onServer() != want) {
                if (System.currentTimeMillis() > until) throw AssertionError("the server never said collected=$want")
                Thread.sleep(1000)
            }
        }
        val planted = kotlinx.coroutines.runBlocking {
            app.ancienttrees.account.Supa.upsert(
                "/rest/v1/visited?on_conflict=user_id,tree_id", access,
                org.json.JSONArray().put(org.json.JSONObject().put("user_id", uid).put("tree_id", tree).put("visited_at", "2026-12-01")),
            )
        }
        org.junit.Assert.assertTrue("could not plant the tick on the server", planted)
        try {
            val remove = ApplicationProvider.getApplicationContext<android.content.Context>().getString(R.string.uncollect)
            fun removeOnce() {
                open()
                rule.waitUntilAtLeastOneExists(hasTestTag("tree-collect"), slow)
                // The account's ticks arrive a moment after the page.
                Thread.sleep(4000)
                rule.onNodeWithTag("tree-collect").performClick()
                rule.waitUntilAtLeastOneExists(androidx.compose.ui.test.hasText(remove), slow)
                // The sheet springs in; a tap during the spring lands beside the button.
                Thread.sleep(1500)
                rule.waitForIdle()
                rule.onNode(androidx.compose.ui.test.hasText(remove)).performClick()
                rule.waitUntilAtLeastOneExists(hasTestTag("snack-undo"), slow)
            }
            removeOnce()
            waitServer(false)
            rule.onNodeWithTag("snack-undo").performClick()
            waitServer(true)
            // Closed and opened again: the tick is the server's, so Remove is offered again.
            removeOnce()
            waitServer(false)
        } finally {
            kotlinx.coroutines.runBlocking { app.ancienttrees.account.Supa.delete("/rest/v1/visited?tree_id=eq.$tree", access) }
        }
    }

    /**
     * A NAME IN THE FEED OPENS THAT PERSON (2026-11-29). The Feed sends a post's account
     * id only to a real session, so ButtonWalk's stand-in cannot reach a profile from a
     * name (ButtonWalk.quietSignedIn); this walks it on the test account. Reads only.
     */
    @Test fun aNameInTheFeedOpensTheirProfile() {
        scenario?.close()
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java).apply {
            putExtra("args", arrayOf("-no-wall", "-no-cover", "-at=52.3731,4.8922", "-tab=4"))
            putExtra("AT_TEST_SESSION", session)
        }
        scenario = ActivityScenario.launch(intent)
        rule.waitUntilAtLeastOneExists(hasTestTag("feed-tile-author"), slow)
        rule.waitForIdle()
        rule.onAllNodes(hasTestTag("feed-tile-author")).onFirst().performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("person-profile"), slow)
    }
}
