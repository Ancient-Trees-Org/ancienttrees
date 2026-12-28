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

    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun start() {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-at=52.3731,4.8922", "-AppleLocale=en_NL", "-no-location-ask",
                "-no-cover", "-no-review-prompt", "-tab=0", "-select=ams_001"))
        scenario = openApp(intent)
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

    /** The rising page's bounds on screen, or null while it waits hidden (TreeRise.kt). */
    private fun risen(): androidx.compose.ui.geometry.Rect? {
        rule.waitForIdle()
        return rule.onAllNodes(hasTestTag("tree-rise"), useUnmergedTree = true)
            .fetchSemanticsNodes().firstOrNull()?.boundsInRoot
    }

    private fun cardBack(waitMs: Long): Boolean {
        val end = System.currentTimeMillis() + waitMs
        do {
            if (risen() == null && rule.onAllNodes(hasText(NAME)).fetchSemanticsNodes().isNotEmpty()) return true
            Thread.sleep(250)
        } while (System.currentTimeMillis() < end)
        return false
    }

    // ONE SHEET, NO PUSH (Jill, a tester on build 13, 2026-12-12: the card "looks like
    // a sheet you can scroll", but the page "slides in from the right"). Build 13 pushed
    // the page sideways; TreeRise.kt (2026-12-10) grows it out of the card as the
    // iPhone and Google Maps do. The test above passed both, since it only looks at the
    // end. This one holds the finger halfway and checks the page rides it straight up
    // over the map, then that a pull down and the system back each put the card back.
    @Test fun aPinsCardRisesIntoItsPageAndFallsBackIntoIt() {
        start()
        val root = rule.onAllNodes(isRoot()).onFirst()
        // Down on the card, up a quarter of the screen, and held there.
        root.performTouchInput {
            down(Offset(width / 2f, height * 0.80f))
            for (i in 1..10) moveTo(Offset(width / 2f, height * (0.80f - 0.025f * i)))
        }
        val mid = risen()
        shoot("rise-held")
        root.performTouchInput {
            moveTo(Offset(width / 2f, height * 0.40f))
            up()
        }
        assertTrue("held halfway, no page rode the finger: it was pushed, not risen", mid != null)
        assertTrue("held halfway, the page stood at ${mid!!.top}, not between the card and the top", mid.top > 1f)
        assertTrue("held halfway, the page stood ${mid.left} to the side: it came in sideways", kotlin.math.abs(mid.left) < 1f)
        assertTrue("let go, the page did not reach the top", treePage(8_000))
        val top = risen()
        assertTrue("the open page is not the risen one over the map", top != null && top.top <= 1f && kotlin.math.abs(top.left) < 1f)
        shoot("rise-top")
        barClearsTheSystem("risen")

        // A pull down from the page's top takes it back into the card, same tree.
        Thread.sleep(800)
        root.performTouchInput { swipe(Offset(width * 0.35f, height * 0.55f), Offset(width * 0.35f, height * 0.90f), 300) }
        assertTrue("a pull down on the page did not bring the tree's card back", cardBack(6_000))
        shoot("rise-pulled-back")

        // And the phone's own back, from the page standing again.
        swipeOnCard(0.80f, 0.45f)
        assertTrue("a second swipe up did not open the page", treePage(8_000))
        Thread.sleep(500)
        scenario!!.onActivity { it.onBackPressedDispatcher.onBackPressed() }
        assertTrue("the system back did not bring the tree's card back", cardBack(6_000))
    }

    /** The page's three buttons end 6 dp above the phone's own navigation, not over it. On the
     *  iPhone the page from a pin had lost that room (Hidde, 2026-12-28; ios TreeBarStaysWalk). */
    private fun barClearsTheSystem(how: String) {
        rule.waitForIdle()
        val bar = rule.onAllNodes(hasTestTag("tree-take-me-there"), useUnmergedTree = true).fetchSemanticsNodes()
            .first { it.boundsInWindow.height > 0f }.boundsInWindow
        var floor = 0f; var inset = 0; var dp = 1f
        scenario!!.onActivity {
            val v = it.window.decorView
            inset = androidx.core.view.ViewCompat.getRootWindowInsets(v)!!
                .getInsets(androidx.core.view.WindowInsetsCompat.Type.navigationBars()).bottom
            floor = (v.height - inset).toFloat(); dp = v.resources.displayMetrics.density
        }
        android.util.Log.i("AncientTrees", "BAR $how: ${(floor - bar.bottom) / dp} dp above the navigation (${inset / dp} dp)")
        assertTrue("$how: the buttons end ${(floor - bar.bottom) / dp} dp above the navigation, not 6",
            kotlin.math.abs((floor - bar.bottom) / dp - 6f) < 1f)
    }

    // The same page opened on its own, as from a list or a link.
    @Test fun thePagesButtonsStandAboveTheNavigation() {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-at=52.3731,4.8922", "-AppleLocale=en_NL", "-no-location-ask",
                "-no-cover", "-no-review-prompt", "-open=tree:ams_001"))
        scenario = openApp(intent)
        rule.waitUntil(60_000) { rule.onAllNodes(hasTestTag("tree-take-me-there")).fetchSemanticsNodes().isNotEmpty() }
        Thread.sleep(1_000)
        shoot("page")
        barClearsTheSystem("page")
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
