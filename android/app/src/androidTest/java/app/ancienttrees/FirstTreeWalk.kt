// The tree that opens by itself after the location question, and that it stays away
// once it is let go (feed/FirstTree.kt; FirstTreeWalk.swift is the iPhone's).

package app.ancienttrees

import android.content.Context
import android.content.Intent
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.isRoot
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipe
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.After
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import java.io.File

@RunWith(AndroidJUnit4::class)
class FirstTreeWalk {
    @get:Rule val rule = createEmptyComposeRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    /** The test writes its own list, so it says nothing about which tree is best. */
    private fun start(vararg more: String) {
        val context = ApplicationProvider.getApplicationContext<Context>()
        val file = File(context.filesDir, "first-tree-walk.json")
        val zone = java.util.TimeZone.getDefault().id
        file.writeText("""{"near":3,"far":30,"trees":{"ams_032":[2,"One sentence about it."],"ams_041":[1]},"zones":{"$zone":"ams_032"}}""")
        val intent = Intent(context, MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover", "-no-review-prompt", "-tab=0", "-first-file=${file.path}") + more)
        scenario = ActivityScenario.launch(intent)
    }

    private fun shows(tag: String) = rule.onAllNodes(hasTestTag(tag)).fetchSemanticsNodes().isNotEmpty()
    private fun opens() = rule.waitUntil(45_000) { shows("place-why") }
    private fun staysAway(ms: Long): Boolean {
        val end = System.currentTimeMillis() + ms
        while (System.currentTimeMillis() < end) { if (shows("place-why")) return false; Thread.sleep(250) }
        return true
    }

    @Test fun aTreeNearbyOpensOnceAndStaysAway() {
        start("-first=yes", "-at=52.3731,4.8922")
        opens()
        assertFalse("a tree round the corner asked for one closer by", shows("first-tree-add"))
        rule.onAllNodes(hasContentDescription("Close")).onFirst().performClick()
        rule.waitUntil(5_000) { !shows("place-why") }
        assertTrue("it came back by itself", staysAway(6_000))
    }

    /** The taller card, with its sentence and the ask, goes as every pin's card does. */
    @Test fun aSwipeDownLetsItGo() {
        start("-first=yes", "-at=51.35,3.55")
        opens()
        Thread.sleep(1_500)
        // From the card's own sentence: a share of the screen misses the card on a tall phone.
        val y = rule.onAllNodes(hasTestTag("place-why"), useUnmergedTree = true).onFirst().fetchSemanticsNode().boundsInRoot.top
        rule.onAllNodes(isRoot()).onFirst().performTouchInput {
            swipe(Offset(width / 2f, y), Offset(width / 2f, y + 90 * density), 500)
        }
        rule.waitUntil(5_000) { !shows("place-why") }
        assertTrue("it came back by itself", staysAway(3_000))
    }

    @Test fun aLocationKeptOpensTheClocksCountry() {
        start("-first=no")
        opens()
    }

    /** Nobody was asked anything: the map as it always was. */
    @Test fun noAnswerNoTree() {
        start("-at=52.3731,4.8922")
        rule.waitUntil(45_000) { shows("map-count") || rule.onAllNodes(hasTestTag("tree-card")).fetchSemanticsNodes().isNotEmpty() }
        assertTrue("a tree opened with no question answered", staysAway(8_000))
    }
}
