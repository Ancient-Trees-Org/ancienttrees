// YOU ARE AT A TREE: the banner that drops in within 50 metres of one opens that tree,
// and its cross sends it away (NearbyBanner.kt). Walked by nothing until 2026-12-29, when
// Hidde asked that the tests grow with the app. The iPhone's twin has the same name.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.After
import org.junit.Assert.assertFalse
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class NearbyBannerWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    /** Beside the Totteridge Yew, which stands alone and whose pin is confirmed. */
    private fun beside() {
        open("-reset-collection", "-tab=1", "-at=51.6323,-0.2002")
        rule.waitUntil(90_000) { there(hasTestTag("nearby-open")) }
    }

    @Test fun itsTapOpensTheTree() {
        beside()
        tap(hasTestTag("nearby-open"))
        rule.waitUntil(15_000) { there(TREE) }
    }

    /** Sooner than the eight seconds after which it leaves by itself. */
    @Test fun itsCrossSendsItAway() {
        beside()
        tap(hasTestTag("nearby-dismiss"))
        rule.waitUntil(4_000) { !there(hasTestTag("nearby-open")) }
        assertFalse("the cross opened the tree", there(TREE))
    }

    private companion object { val TREE = hasTestTag("tree-take-me-there") }

    private fun open(vararg args: String) {
        scenario = openApp(Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover", "-no-review-prompt") + args))
    }

    private fun there(m: SemanticsMatcher) = rule.onAllNodes(m).fetchSemanticsNodes().isNotEmpty()
    private fun tap(m: SemanticsMatcher) = rule.onAllNodes(m).onFirst().performClick()
}
