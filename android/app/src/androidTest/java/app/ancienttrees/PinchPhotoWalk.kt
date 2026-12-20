// PINCHING THE PHOTOGRAPH ON A TREE'S PAGE ZOOMS IT (a reader, 2026-12-18, who asked
// for zoomable photographs while the viewer had it behind a tap). The real gesture on
// the real page: the photograph sits in a pager inside a scrolling page, and either
// could swallow the second finger. The iPhone's PinchPhotoWalk is the same.
// Frames go to /data/local/tmp/walk/.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.test.SemanticsNodeInteraction
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.pinch
import androidx.compose.ui.test.click
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PinchPhotoWalk {
    @get:Rule val rule = createEmptyComposeRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun shoot(name: String) {
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("mkdir -p /data/local/tmp/walk").close()
        val done = ui.executeShellCommand("screencap -p /data/local/tmp/walk/pinch-$name.png")
        android.os.ParcelFileDescriptor.AutoCloseInputStream(done).use { it.readBytes() }
    }

    private fun photo(): SemanticsNodeInteraction = rule.onAllNodes(hasContentDescription("Open the photograph")).onFirst()
    private fun viewerOpen() = rule.onAllNodes(hasTestTag("photo-close")).fetchSemanticsNodes().isNotEmpty()

    @Test fun pinchOpensThePhotographAndATapStillDoes() {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover",
                "-no-review-prompt", "-tab=0", "-open=tree:ath_004"))
        scenario = ActivityScenario.launch(intent)
        rule.waitUntil(60_000) { rule.onAllNodes(hasContentDescription("Open the photograph")).fetchSemanticsNodes().isNotEmpty() }
        Thread.sleep(3_000)
        shoot("1-page")
        photo().performTouchInput {
            pinch(center + Offset(-40f, 0f), center + Offset(-200f, 0f), center + Offset(40f, 0f), center + Offset(200f, 0f), 400)
        }
        rule.waitUntil(5_000) { viewerOpen() }
        Thread.sleep(2_000)
        shoot("2-zoomed")
        // A landscape photograph: whole, it leaves black above it; magnified, it fills
        // the screen there. An open viewer alone passed on the iPhone while nothing was
        // zoomed (2026-12-20).
        assertTrue("the photograph opened, but not zoomed in", brightness(0.28f) > 0.05f)
        rule.onAllNodes(hasTestTag("photo-close")).onFirst().performTouchInput { click() }
        rule.waitUntil(5_000) { !viewerOpen() }
        photo().performTouchInput { click() }
        rule.waitUntil(5_000) { viewerOpen() }
        Thread.sleep(2_000)
        shoot("3-tapped")
        assertTrue("a tap should open the whole photograph", brightness(0.28f) < 0.05f)
    }

    /** The mean brightness of one row of the screen, 0 black to 1 white. */
    private fun brightness(y: Float): Float {
        val b = InstrumentationRegistry.getInstrumentation().uiAutomation.takeScreenshot()
            .copy(android.graphics.Bitmap.Config.ARGB_8888, false)
        val row = (b.height * y).toInt()
        return (0 until b.width step 8).map { x ->
            val c = b.getPixel(x, row)
            (android.graphics.Color.red(c) + android.graphics.Color.green(c) + android.graphics.Color.blue(c)) / 765f
        }.average().toFloat()
    }
}
