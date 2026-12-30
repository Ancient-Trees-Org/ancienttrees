// A PHOTOGRAPH ON ITS WAY IS NOT A TREE WITHOUT ONE: a tree page said "No photograph
// yet" for as long as its photograph was loading (2026-12-29); the iPhone shows the
// species' mark alone (WalkFindingsTests, 2026-11-26). Every download is held here.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import app.ancienttrees.ui.ImageStore
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PhotoOnItsWayWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() {
        ImageStore.held = false
        scenario?.close()
    }

    @Test fun aLoadingPhotographIsNotCalledMissing() {
        ImageStore.held = true
        scenario = openApp(Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover", "-no-review-prompt",
                "-tab=0", "-open=tree:kyo_002")))
        // Inside the photograph's own button, so only the unmerged tree has it by name.
        rule.waitUntil(60_000) { rule.onAllNodes(hasTestTag("hero-loading"), useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty() }
        Thread.sleep(1_500)
        rule.waitForIdle()
        val ui = InstrumentationRegistry.getInstrumentation()
        ui.uiAutomation.executeShellCommand("mkdir -p /data/local/tmp/walk").close()
        android.os.ParcelFileDescriptor.AutoCloseInputStream(
            ui.uiAutomation.executeShellCommand("screencap -p /data/local/tmp/walk/photo-on-its-way.png")).use { it.readBytes() }
        val said = ui.targetContext.getString(R.string.no_photo_yet)
        assertTrue("says \"$said\" while the photograph is on its way", rule.onAllNodes(hasText(said), useUnmergedTree = true).fetchSemanticsNodes().isEmpty())
    }
}
