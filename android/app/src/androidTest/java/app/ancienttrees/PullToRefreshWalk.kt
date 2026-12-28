// A PULL SHOWS IT IS REFRESHING (Hidde on his Samsung, 2026-12-28: "bij android kan je de feed
// niet vernieuwen door naar beneden te trekken"). It did refresh; the spinner turned behind the
// header pinned over the list, so nothing was seen. The finger stays down here, so the spinner is
// measured where the pull put it: whole, under the header.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performTouchInput
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PullToRefreshWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun pull(tab: Int, header: String) {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover",
                "-no-review-prompt", "-tab=$tab"))
        scenario = openApp(intent)
        rule.waitUntil(60_000) {
            rule.onAllNodes(hasTestTag(header)).fetchSemanticsNodes().isNotEmpty() &&
                rule.onAllNodes(hasTestTag("pull-spinner")).fetchSemanticsNodes().isNotEmpty()
        }
        Thread.sleep(3_000)
        val foot = rule.onNode(hasTestTag(header)).fetchSemanticsNode().boundsInRoot.bottom
        rule.onRoot().performTouchInput {
            down(Offset(width / 2f, height * 0.45f))
            repeat(12) { moveBy(Offset(0f, height * 0.035f), delayMillis = 32) }
        }
        val spinner = rule.onNode(hasTestTag("pull-spinner")).fetchSemanticsNode().boundsInRoot
        rule.onRoot().performTouchInput { up() }
        assertTrue("the spinner (top ${spinner.top}) turns behind the header (foot $foot)", spinner.top >= foot)
    }

    @Test fun discoverShowsItsRefresh() = pull(1, "discover-header")
    @Test fun theFeedShowsItsRefresh() = pull(FEED, "feed-header")

    private companion object { const val FEED = 4 }
}
