// THE SIGN-IN FORM, TYPED AS A PERSON TYPES IT (2026-12-08): the Android twin of
// ios AncientTreesUITests/SignInFormWalk.swift. Hidde, after the website got its
// signed-in walk: "app en web dezelfde quality assurance". Continue with email,
// an address typed, Send, and the check-your-email step must come.
//
// No mail goes out: Supa.testAnswer answers /auth/v1/otp with Supabase's own
// 200 {} and lets every other request reach the network as usual.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.test.performTextClearance
import androidx.compose.ui.test.performTextInput
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.account.Supa
import java.util.concurrent.TimeUnit
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.Timeout
import org.junit.runner.RunWith

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class SignInFormWalk {
    @get:Rule(order = 0) val limit: Timeout = Timeout.builder().withTimeout(3, TimeUnit.MINUTES).withLookingForStuckThread(true).build()
    @get:Rule(order = 1) val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null
    private val slow = 45_000L
    private val asked = mutableListOf<String>()

    @After fun close() {
        Supa.testAnswer = null
        scenario?.close()
    }

    @Test fun theEmailFormReachesCheckYourEmail() {
        Supa.testAnswer = { path ->
            if (path.startsWith("/auth/v1/otp")) { synchronized(asked) { asked += path }; Supa.Reply(200, "{}") } else null
        }
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java).apply {
            putExtra("args", arrayOf("-no-wall", "-no-cover", "-at=52.3731,4.8922", "-tab=0", "-signin"))
        }
        scenario = openApp(intent)
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-sheet"), slow)

        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email"), slow)
        rule.onNodeWithTag("signin-email").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
        rule.onNodeWithTag("signin-email-field").performTextInput("walk@example.org")
        rule.waitForIdle()
        rule.tapInSight("signin-email-send", slow)

        runCatching { rule.waitUntilAtLeastOneExists(hasTestTag("signin-change-address"), slow) }.onFailure { throw AssertionError(standing(), it) }
        assertTrue("the send never asked /auth/v1/otp", synchronized(asked) { asked.isNotEmpty() })
    }

    private fun openCode() {
        rule.onNodeWithTag("signin-use-code").performScrollTo().performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-code-field"), slow)
    }

    private fun codeInField(): String = rule.onNodeWithTag("signin-code-field").fetchSemanticsNode()
        .config[androidx.compose.ui.semantics.SemanticsProperties.EditableText].text

    /** A frame for the eyes, where android_walk.py pulls them from. */
    private fun shot(name: String) {
        Thread.sleep(800)
        val ui = androidx.test.platform.app.InstrumentationRegistry.getInstrumentation().uiAutomation
        for (cmd in listOf("mkdir -p /data/local/tmp/walk", "screencap -p /data/local/tmp/walk/$name.png")) {
            android.os.ParcelFileDescriptor.AutoCloseInputStream(ui.executeShellCommand(cmd)).use { it.readBytes() }
        }
    }

    /** What was asked and what stands on the screen, for a step that never came (GitHub, 2026-12-16). */
    private fun standing(): String {
        val words = rule.onAllNodes(androidx.compose.ui.test.SemanticsMatcher("any") { true }, useUnmergedTree = true).fetchSemanticsNodes().mapNotNull { n ->
            val c = n.config
            fun <T> get(k: androidx.compose.ui.semantics.SemanticsPropertyKey<T>) = if (k in c) c[k].toString() else ""
            (get(androidx.compose.ui.semantics.SemanticsProperties.TestTag) + " " + get(androidx.compose.ui.semantics.SemanticsProperties.EditableText) + " " +
                get(androidx.compose.ui.semantics.SemanticsProperties.Text)).trim().ifEmpty { null }?.let { "$it @${n.boundsInWindow}" }
        }
        val ours = words.filter { "signin" in it || "@example" in it || "mail" in it.lowercase() }
        return "asked $asked; on screen: " + ours.ifEmpty { listOf("no sign-in at all") + words.take(25) }.joinToString(" | ")
    }

    /**
     * THE CODE FROM THE MAIL (two readers on launch day, 2026-12-12: "I get the
     * code but then there is nowhere to enter it"). Check your email has a field;
     * a wrong code keeps the step up, the eight right digits sign in.
     */
    @Test fun theCodeFromTheMailSignsIn() {
        var right = false
        Supa.testAnswer = { path ->
            when {
                path.startsWith("/auth/v1/otp") -> Supa.Reply(200, "{}")
                path.startsWith("/auth/v1/verify") -> {
                    synchronized(asked) { asked += path }
                    if (right) Supa.Reply(200, """{"access_token":"walk","refresh_token":"walk","expires_in":3600,"user":{"id":"00000000-0000-0000-0000-000000000000","email":"walk@example.org"}}""")
                    else Supa.Reply(403, """{"code":"otp_expired"}""")
                }
                else -> null
            }
        }
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java).apply {
            putExtra("args", arrayOf("-no-wall", "-no-cover", "-at=52.3731,4.8922", "-tab=0", "-signin"))
        }
        scenario = openApp(intent)
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email"), slow)
        rule.onNodeWithTag("signin-email").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
        rule.onNodeWithTag("signin-email-field").performTextInput("walk@example.org")
        rule.waitForIdle()
        rule.tapInSight("signin-email-send", slow)

        // ONE WAY IN AT A TIME (Hidde, 2026-12-30): the way to the mail stands alone, the
        // code opens from a line of text, and Sign in shows once there is something to send.
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-use-code"), slow)
        rule.onNode(androidx.compose.ui.test.hasText("Tap the magic link in the email", substring = true)).assertExists()
        rule.onNodeWithTag("signin-open-mail").assertExists()
        rule.onNodeWithTag("signin-code-field").assertDoesNotExist()
        shot("link-step")
        openCode()
        rule.onNodeWithTag("signin-open-mail").assertDoesNotExist()
        assertTrue("Sign in shows with nothing to send", rule.onAllNodes(hasTestTag("signin-code-send")).fetchSemanticsNodes().isEmpty())
        shot("code-step")
        rule.onNodeWithTag("signin-code-field").performTextInput("11111111")
        rule.waitUntil(slow) { synchronized(asked) { asked.isNotEmpty() } }
        // A REFUSED CODE LEAVES THE FIELD EMPTY (2026-12-17, PostHog: it stayed, and every
        // digit typed after it sent the same wrong code again, nine times on one phone).
        rule.waitUntil(slow) { codeInField().isEmpty() }
        rule.onNodeWithTag("signin-code-field").performTextInput("2222222")
        rule.waitForIdle()
        assertTrue("seven digits after a wrong code sent it again", synchronized(asked) { asked.size == 1 })
        rule.onNodeWithTag("signin-code-field").performTextClearance()

        // A second mail says which one to use.
        rule.onNode(androidx.compose.ui.test.hasText("Send another", substring = true)).performScrollTo().performClick()
        rule.waitUntilAtLeastOneExists(androidx.compose.ui.test.hasText("the newest one", substring = true), slow)
        rule.waitForIdle()
        shot("code-second-mail")
        openCode()

        right = true
        rule.onNodeWithTag("signin-code-field").performTextInput("12345678")
        rule.waitUntil(slow) { rule.onAllNodes(hasTestTag("signin-sheet")).fetchSemanticsNodes().isEmpty() }
        assertTrue("the code never reached /auth/v1/verify twice", synchronized(asked) { asked.size >= 2 })
    }
}

/**
 * ONLY WHAT STANDS STILL IN SIGHT IS TAPPED, as a finger does (2026-12-16, GitHub, then one
 * in eight first starts here): while the phone's real keyboard rises, the send button can
 * stand below the sheet's fold on a small phone. A node out of sight has its box at 0,0,
 * so performClick tapped the dimmed corner: the sheet closed, or nothing was sent. By hand
 * on the same phone the button stands above the keyboard.
 */
@OptIn(ExperimentalTestApi::class)
internal fun androidx.compose.ui.test.junit4.ComposeTestRule.tapInSight(tag: String, limit: Long) {
    var last: androidx.compose.ui.geometry.Rect? = null
    waitUntil(limit) {
        runCatching { onNodeWithTag(tag).performScrollTo() } // the wall has nothing to scroll
        Thread.sleep(150)
        val now = onAllNodes(hasTestTag(tag)).fetchSemanticsNodes().firstOrNull()?.boundsInWindow
        (now != null && now.width > 0f && now.height > 0f && now == last).also { last = now }
    }
    onNodeWithTag(tag).performClick()
}
