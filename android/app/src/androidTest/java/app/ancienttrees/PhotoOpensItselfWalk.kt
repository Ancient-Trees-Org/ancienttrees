// A PHOTOGRAPH OPENS AT ITSELF (Hidde, 2026-12-28, on the iPhone: tapped a photograph to
// enlarge it and got the first of the gallery). Android was right already; this keeps it
// so. The iPhone's PhotoOpensItselfWalk is the same.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.SemanticsNodeInteraction
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.click
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.swipeLeft
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PhotoOpensItselfWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun photo(): SemanticsNodeInteraction = rule.onAllNodes(hasContentDescription("Open the photograph")).onFirst()

    /** El Arbol del Tule: seven photographs. */
    @Test fun theSecondPhotographOpensOnTheSecond() {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover",
                "-no-review-prompt", "-tab=0", "-open=tree:tul_001"))
        scenario = openApp(intent)
        rule.waitUntil(60_000) { rule.onAllNodes(hasContentDescription("Open the photograph")).fetchSemanticsNodes().isNotEmpty() }
        Thread.sleep(2_000)
        photo().performTouchInput { swipeLeft() }
        Thread.sleep(1_500)
        photo().performTouchInput { click() }
        rule.waitUntil(5_000) { rule.onAllNodes(hasTestTag("photo-close")).fetchSemanticsNodes().isNotEmpty() }
        assertTrue("the second photograph was tapped, the viewer opened on another",
            rule.onAllNodes(hasText("2 of ", substring = true)).fetchSemanticsNodes().isNotEmpty())
    }
}
