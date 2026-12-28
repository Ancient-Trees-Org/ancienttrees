// ONE COPY OF THE APP (2026-12-28, PostHog, build 16): the sign-in link, opened from a
// mail app, made a second copy that was signed in while the first still asked for the
// code (OneWindow.kt). Here a stand-in mail app opens a link while the app is open.
package app.ancienttrees

import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.ui.test.hasText
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.runner.lifecycle.ActivityLifecycleMonitorRegistry
import androidx.test.runner.lifecycle.Stage
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class OneWindowWalk {
    @get:Rule val rule = walkRule()
    private val context = ApplicationProvider.getApplicationContext<Context>()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun copies(): List<MainActivity> {
        var out = emptyList<MainActivity>()
        InstrumentationRegistry.getInstrumentation().runOnMainSync {
            val m = ActivityLifecycleMonitorRegistry.getInstance()
            out = listOf(Stage.CREATED, Stage.STARTED, Stage.RESUMED, Stage.PAUSED, Stage.STOPPED, Stage.RESTARTED)
                .flatMap { m.getActivitiesInStage(it) }.filterIsInstance<MainActivity>().filter { !it.isFinishing }
        }
        return out
    }

    @Test fun a_link_from_the_mail_app_reaches_the_app_that_is_open() = linkFromMail(closes = false)

    @Test fun a_link_from_an_app_that_closes_itself_reaches_it_too() = linkFromMail(closes = true)

    private fun linkFromMail(closes: Boolean) {
        scenario = openApp(Intent(context, MainActivity::class.java)
            .putExtra("args", arrayOf("-no-cover", "-no-location-ask", "-no-review-prompt")))
        val first = copies().single()
        // A used link: it says so on screen without asking the server anything.
        val link = Uri.parse("ancienttrees://auth-callback#error=access_denied&error_code=otp_expired")
        context.startActivity(Intent(Intent.ACTION_VIEW, link)
            .setClassName(InstrumentationRegistry.getInstrumentation().context.packageName, "app.ancienttrees.MailAppStandIn")
            .putExtra("closes", closes)
            .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_MULTIPLE_TASK))
        // Asked softly: while the mail app is in front there is no screen of ours to look at.
        val said = hasText(context.getString(R.string.problem_link), substring = true)
        rule.waitUntil("the used link says so", 30_000) {
            runCatching { rule.onAllNodes(said).fetchSemanticsNodes().isNotEmpty() }.getOrDefault(false)
        }
        val open = copies()
        assertEquals("copies of the app", 1, open.size)
        assertEquals("the copy that was open took the link", first, open.single())
    }
}
