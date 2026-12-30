package app.ancienttrees

// THE PAYOFF SAYS WHERE THE PHOTOGRAPH IS (iOS 2026-12-03, a reader who tapped Save again
// because nothing said his photograph had left the phone; Android 2026-12-27). A tree of
// ours is collected while the server answers nothing: the photograph waits, and it goes by
// itself when the app comes back in front and the server answers. Nothing real is sent.

import android.content.Context
import android.content.Intent
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import androidx.lifecycle.Lifecycle
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.account.Supa
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import java.util.Collections

@RunWith(AndroidJUnit4::class)
@OptIn(ExperimentalTestApi::class)
class SendWaitsWalk {
    @get:Rule val rule = walkRule()

    @After fun off() { Supa.testAnswer = null }

    private fun launch() = Intent(ApplicationProvider.getApplicationContext<Context>(), MainActivity::class.java)
        .putExtra("args", arrayOf("-no-cover", "-no-wall", "-collect", "-collect-identify", "-at=52.3666,4.9084"))
        .putExtra("AT_TEST_SESSION", "no-such-token|no-such-token|00000000-0000-0000-0000-000000000001|nobody@example.invalid")

    private fun shoot(name: String) {
        val ui = androidx.test.platform.app.InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("mkdir -p /data/local/tmp/walk").close()
        val done = ui.executeShellCommand("screencap -p /data/local/tmp/walk/sendwaits-$name.png")
        android.os.ParcelFileDescriptor.AutoCloseInputStream(done).use { it.readBytes() }
    }

    /** The line under the photographs, its first words: the app joins the last ones so none stands alone. */
    private fun says(line: String) = hasTestTag("collect-send-state") and hasText(line.take(20), substring = true)

    private fun tap(tag: String) {
        rule.waitUntilAtLeastOneExists(hasTestTag(tag), 60_000)
        val node = rule.onAllNodes(hasTestTag(tag)).onFirst()
        // Scrolled to first, as a finger does (FlowWalk.tap): on CI's 320 by 640 phone "This
        // is the one" stands under the fold and the tap reached nothing (run 52237031101).
        runCatching { node.performScrollTo() }
        node.performClick()
    }

    @Test fun it_waits_and_goes_by_itself() {
        val ctx = ApplicationProvider.getApplicationContext<Context>()
        val rows = Collections.synchronizedList(mutableListOf<String>())
        Supa.testAnswer = { Supa.Reply(0, "") }
        openApp(launch()).use { app ->
            tap("collect-candidate-0")
            tap("collect-this-is-the-one")
            rule.waitUntilAtLeastOneExists(hasTestTag("collect-send-state"), 30_000)
            rule.waitUntilAtLeastOneExists(says(ctx.getString(R.string.cf_waiting)), 30_000)
            shoot("waiting")
            Supa.testAnswer = { path ->
                if ("/sightings/" in path || "sightings?on_conflict" in path) rows += path
                Supa.Reply(200, "[]")
            }
            app.moveToState(Lifecycle.State.STARTED)
            app.moveToState(Lifecycle.State.RESUMED)
            rule.waitUntilAtLeastOneExists(says(ctx.getString(R.string.cf_sent)), 30_000)
            shoot("sent")
            assertEquals("one photograph, one row: $rows", 1, rows.count { "on_conflict" in it })
        }
    }
}
