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
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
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
    @get:Rule(order = 1) val rule = createEmptyComposeRule()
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
        scenario = ActivityScenario.launch(intent)
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-sheet"), slow)

        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email"), slow)
        rule.onNodeWithTag("signin-email").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
        rule.onNodeWithTag("signin-email-field").performTextInput("walk@example.org")
        rule.waitForIdle()
        rule.onNodeWithTag("signin-email-send").performClick()

        rule.waitUntilAtLeastOneExists(hasTestTag("signin-change-address"), slow)
        assertTrue("the send never asked /auth/v1/otp", synchronized(asked) { asked.isNotEmpty() })
    }
}
