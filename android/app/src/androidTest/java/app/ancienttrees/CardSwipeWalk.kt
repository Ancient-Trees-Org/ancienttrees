// A SWIPE UP ON A TAPPED PIN'S CARD OPENS THE TREE (Hidde, 2026-12-04, "Ja, bouw
// het"; Google Maps opens a place's page this way). CardSwipeTest holds the numbers;
// this one holds the real gesture on the real map, which no walk did (Hidde asked
// whether it was tested, 2026-12-08). A short swipe down still closes the card, so
// the test also checks that a swipe up is not read as a close. Frames go to
// /data/local/tmp/walk/.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.isRoot
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipe
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.After
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class CardSwipeWalk {
    private val NAME = "The Heimanseik"

    @get:Rule val rule = createEmptyComposeRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun start() {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-at=52.3731,4.8922", "-AppleLocale=en_NL", "-no-location-ask",
                "-no-cover", "-no-review-prompt", "-tab=0", "-select=ams_001"))
        scenario = ActivityScenario.launch(intent)
        // The tapped pin's card, by its tree's name (ams_001): the map's tab is there
        // under the loading screen already, so it says nothing about the card (the
        // first run swiped the loading screen, 2026-12-09).
        rule.waitUntil(60_000) { rule.onAllNodes(hasText(NAME)).fetchSemanticsNodes().isNotEmpty() }
        // The card springs to its stop; let it land before the finger arrives.
        Thread.sleep(2_000)
        rule.waitForIdle()
    }

    private fun shoot(name: String) {
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("mkdir -p /data/local/tmp/walk").close()
        // Read the command's output to its end, so the frame is taken now, not later.
        val done = ui.executeShellCommand("screencap -p /data/local/tmp/walk/cardswipe-$name.png")
        android.os.ParcelFileDescriptor.AutoCloseInputStream(done).use { it.readBytes() }
    }

    private fun treePage(waitMs: Long): Boolean {
        val end = System.currentTimeMillis() + waitMs
        do {
            rule.waitForIdle()
            if (rule.onAllNodes(hasTestTag("tree-page")).fetchSemanticsNodes().any { it.boundsInRoot.top <= 1f && it.boundsInRoot.height > 0f }) return true
            Thread.sleep(250)
        } while (System.currentTimeMillis() < end)
        return false
    }

    /** A thumb's swipe on the card, in fractions of the screen's height. */
    private fun swipeOnCard(from: Float, to: Float) {
        rule.onAllNodes(isRoot()).onFirst().performTouchInput {
            swipe(Offset(width / 2f, height * from), Offset(width / 2f, height * to), 250)
        }
    }

    @Test fun aSwipeUpOnAPinsCardOpensItsTree() {
        start()
        shoot("before")
        assertFalse("the tree page was open before any swipe", treePage(0))
        // From the card's upper half (above the floating tab bar) a third of the screen up.
        swipeOnCard(0.80f, 0.45f)
        val ok = treePage(8_000)
        shoot("after")
        assertTrue("a swipe up on the tapped pin's card opened no tree page", ok)
    }
}
