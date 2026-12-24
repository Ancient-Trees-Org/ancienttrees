// SAVED FROM A PIN'S CARD (Hidde, 2026-12-24): the line "Added to Want to visit" lay
// over the card and the bookmark just tapped. It stands above the card, and Undo
// answers there. The iPhone's SnackOnCardWalk.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.hasAnyAncestor
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.waitUntilAtLeastOneExists
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class SnackOnCardWalk {
    @get:Rule val rule = createEmptyComposeRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun shoot(name: String) {
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("mkdir -p /data/local/tmp/walk").close()
        val done = ui.executeShellCommand("screencap -p /data/local/tmp/walk/snackcard-$name.png")
        android.os.ParcelFileDescriptor.AutoCloseInputStream(done).use { it.readBytes() }
    }

    private fun tapBookmark() =
        rule.onAllNodes(hasTestTag("save-heart") and hasAnyAncestor(hasTestTag("place-header"))).onFirst().performClick()

    private fun check(button: String, shot: String) {
        rule.waitUntilAtLeastOneExists(hasTestTag(button), 6_000)
        Thread.sleep(500)
        shoot(shot)
        val bar = rule.onAllNodes(hasTestTag("snack")).onFirst().fetchSemanticsNode().boundsInRoot
        val card = rule.onAllNodes(hasTestTag("place-card"), useUnmergedTree = true).onFirst().fetchSemanticsNode().boundsInRoot
        val dp = InstrumentationRegistry.getInstrumentation().targetContext.resources.displayMetrics.density
        val gap = (card.top - bar.bottom) / dp
        assertTrue("the line is $gap above the card, not 16: $bar, $card", gap in 14.5f..17.5f)
    }

    @Test fun theLineStandsAboveTheCard() {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-signed-in", "-reset-collection", "-at=52.3731,4.8922", "-AppleLocale=en_NL",
                "-no-location-ask", "-no-cover", "-no-review-prompt", "-no-nudge", "-no-push-ask", "-tab=0", "-select=ams_001"))
        scenario = ActivityScenario.launch(intent)
        rule.waitUntilAtLeastOneExists(hasTestTag("place-header"), 60_000)
        Thread.sleep(2_000)
        tapBookmark(); check("snack-view", "added")
        tapBookmark(); check("snack-undo", "removed")
        rule.onAllNodes(hasTestTag("snack-undo")).onFirst().performClick()
        Thread.sleep(500)
        tapBookmark(); check("snack-undo", "again")
    }
}
