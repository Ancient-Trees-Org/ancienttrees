// THE SIGN-IN WALL, WALKED (2026-12-09): the Android twin of ios
// AncientTreesUITests/SignInWallWalk.swift. Hidde: "de harde inlogwall zit er bij
// beide in?"; every other walk launches with -no-wall, so until now nothing
// walked the first screen every new person meets. -wall holds the wall whatever
// the server's switch says, so the walk does not depend on the feed.
//
// No mail goes out: Supa.testAnswer answers /auth/v1/otp with Supabase's own
// 200 {} and lets every other request reach the network as usual.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.assertIsOff
import androidx.compose.ui.test.assertIsOn
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextInput
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.account.Supa
import java.util.concurrent.TimeUnit
import org.junit.After
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.Timeout
import org.junit.runner.RunWith

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class SignInWallWalk {
    @get:Rule(order = 0) val limit: Timeout = Timeout.builder().withTimeout(3, TimeUnit.MINUTES).withLookingForStuckThread(true).build()
    @get:Rule(order = 1) val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null
    private val slow = 45_000L
    private val asked = mutableListOf<String>()

    @After fun close() {
        Supa.testAnswer = null
        scenario?.close()
    }

    private fun launch(vararg extra: String) {
        val intent = Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java).apply {
            putExtra("args", arrayOf("-wall", "-no-cover", "-at=52.3731,4.8922") + extra)
        }
        scenario = openApp(intent)
    }

    private fun exists(tag: String): Boolean =
        rule.onAllNodes(hasTestTag(tag)).fetchSemanticsNodes().isNotEmpty()

    @Test fun signedOutMeetsOnlyTheWallAndReachesCheckYourEmail() {
        Supa.testAnswer = { path ->
            if (path.startsWith("/auth/v1/otp")) { synchronized(asked) { asked += path }; Supa.Reply(200, "{}") } else null
        }
        launch()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-wall"), slow)
        // The tabs behind it are not there to reach.
        assertFalse("a tab shows behind the wall", exists("tab-collect"))

        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email"), slow)
        rule.onNodeWithTag("signin-email").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
        assertTrue("the email step left the wall", exists("signin-wall"))
        rule.onNodeWithTag("signin-email-field").performTextInput("walk@example.org")
        rule.waitForIdle()
        rule.tapInSight("signin-email-send", slow)

        rule.waitUntilAtLeastOneExists(hasTestTag("signin-change-address"), slow)
        assertTrue("the send never asked /auth/v1/otp", synchronized(asked) { asked.isNotEmpty() })
        assertTrue("the check-your-email step left the wall", exists("signin-wall"))
    }

    // Hidde, build 13 (2026-12-09): after Continue with email there was no way back to
    // Apple. Email is a step of its own (AllTrails): only the field, and a back arrow
    // that brings the three choices again; Android's back does the same.
    @Test fun theEmailStepStandsAloneAndGoesBack() {
        launch()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email"), slow)
        rule.onNodeWithTag("signin-email").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
        assertFalse("Google stayed beside the email step", exists("signin-google"))
        assertFalse("Apple stayed beside the email step", exists("signin-apple"))
        rule.onNodeWithTag("signin-email-back").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-apple"), slow)
        assertTrue("the back arrow did not bring Google back", exists("signin-google"))
        assertFalse("the back arrow left the email field", exists("signin-email-field"))

        rule.onNodeWithTag("signin-email").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
        scenario?.onActivity { it.onBackPressedDispatcher.onBackPressed() }
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-apple"), slow)
        assertTrue("Android's back left the wall", exists("signin-wall"))
    }

    // THE MAIL BOX STANDS UNDER EVERY WAY IN, EMPTY (Hidde, 2026-12-17: "bouw het
    // vakje"; SignInWallWalk.swift): Google and Apple never saw it while it sat on
    // the email step alone. A tick is held for the session whichever way is taken.
    @Test fun theMailBoxStandsUnderEveryWayInAndStartsEmpty() {
        app.ancienttrees.account.MailConsent.pending = null
        launch("-mailbox")
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-mail"), slow)
        assertTrue("the box is not beside Google", exists("signin-google"))
        rule.onNodeWithTag("signin-mail").assertIsDisplayed().assertIsOff()
        rule.onNodeWithTag("signin-mail").performClick()
        rule.onNodeWithTag("signin-mail").assertIsOn()
        rule.onNodeWithTag("signin-apple").performClick()
        rule.waitUntil(slow) { app.ancienttrees.account.MailConsent.pending?.first == "android-signup" }
        app.ancienttrees.account.MailConsent.pending = null
    }

    // Hidde, 2026-12-31: "de uitlijning en balans van het loginscherm op ios is beter". The line
    // under the promise was pulled up and left its room behind, so the top stood 7 too high.
    @Test fun thePromiseStandsInTheMiddleOfItsRoom() {
        launch()
        // The wall takes every touch and so folds its texts into itself: read them unmerged.
        rule.waitUntil(slow) { rule.onAllNodes(hasTestTag("wall-line"), useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty() }
        rule.waitForIdle()
        fun box(tag: String) = rule.onNodeWithTag(tag, useUnmergedTree = true).fetchSemanticsNode().boundsInRoot
        val room = box("wall-room")
        val above = box("wall-icon").top - room.top
        val under = room.bottom - box("wall-line").bottom
        assertTrue("$above above the icon, $under under the line", kotlin.math.abs(above - under) <= 3f)
    }

    @Test fun signedInNeverSeesTheWall() {
        launch("-signed-in", "-tab=0")
        rule.waitUntilAtLeastOneExists(hasTestTag("tab-collect"), slow)
        assertFalse("the wall showed to a signed-in phone", exists("signin-wall"))
    }

    // NO MAP UNDER THE WALL, AND ONE BEHIND IT (2026-12-23): the map was built out of
    // sight under the wall and held a new phone's screen for seconds (app_hang, build 16).
    // The way through is a code sign-in Supabase never sees: every request is answered here.
    @Test fun theMapWaitsBehindTheWallAndComesOnceThrough() {
        val session = """{"access_token":"walk","refresh_token":"walk","expires_in":3600,"user":{"id":"00000000-0000-4000-8000-000000000001","email":"walk@example.org"}}"""
        Supa.testAnswer = { path ->
            when {
                path.startsWith("/auth/v1/otp") -> Supa.Reply(200, "{}")
                path.startsWith("/auth/v1/verify") -> Supa.Reply(200, session)
                else -> Supa.Reply(0, "")
            }
        }
        try {
            launch()
            rule.waitUntilAtLeastOneExists(hasTestTag("signin-email"), slow)
            Thread.sleep(3_000)
            assertTrue("a map was built under the wall", maps() == 0)
            rule.onNodeWithTag("signin-email").performClick()
            rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
            rule.onNodeWithTag("signin-email-field").performTextInput("walk@example.org")
            rule.waitForIdle()
            rule.tapInSight("signin-email-send", slow)
            rule.waitUntilAtLeastOneExists(hasTestTag("signin-use-code"), slow)
            rule.onNodeWithTag("signin-use-code").performClick()
            rule.waitUntilAtLeastOneExists(hasTestTag("signin-code-field"), slow)
            rule.onNodeWithTag("signin-code-field").performTextInput("12345678")
            rule.waitUntil(slow) { !exists("signin-wall") }
            rule.waitUntil(slow) { maps() == 1 }
            rule.waitUntilAtLeastOneExists(hasTestTag("tab-collect"), slow)
        } finally {
            scenario?.close()
            scenario = null
            ApplicationProvider.getApplicationContext<android.content.Context>()
                .getSharedPreferences("auth", android.content.Context.MODE_PRIVATE).edit().remove("session.refresh").commit()
        }
    }

    // SIGNING OUT STARTS OVER (Hidde, 2026-12-30, on his iPhone): he signed out in Settings,
    // signed in with a new account and stood in Settings again. His own path, both sign-ins
    // answered here.
    @Test fun signingOutAndInAgainStartsOnTheMap() {
        val session = """{"access_token":"walk","refresh_token":"walk","expires_in":3600,"user":{"id":"00000000-0000-4000-8000-000000000001","email":"walk@example.org"}}"""
        Supa.testAnswer = { path ->
            when {
                path.startsWith("/auth/v1/otp") -> Supa.Reply(200, "{}")
                path.startsWith("/auth/v1/verify") -> Supa.Reply(200, session)
                path.startsWith("/auth/v1/logout") -> { synchronized(asked) { asked += path }; Supa.Reply(204, "") }
                else -> Supa.Reply(0, "")
            }
        }
        try {
            launch("-tab=2", "-settings")
            throughTheCode()
            rule.waitUntilAtLeastOneExists(hasTestTag("settings-signout"), slow)
            rule.tapInSight("settings-signout", slow)
            rule.waitUntilAtLeastOneExists(hasTestTag("signout-confirm"), slow)
            rule.onNodeWithTag("signout-confirm").performClick()
            rule.waitUntil(slow) { synchronized(asked) { asked.any { it.startsWith("/auth/v1/logout") } } }
            throughTheCode()
            // Collected has a map of its own, so the tab says where they stand, not the count.
            rule.waitUntilAtLeastOneExists(hasTestTag("tab-map") and androidx.compose.ui.test.isSelected(), slow)
            assertFalse("the next account lands in Settings", exists("settings-signout"))
        } finally {
            scenario?.close()
            scenario = null
            ApplicationProvider.getApplicationContext<android.content.Context>()
                .getSharedPreferences("auth", android.content.Context.MODE_PRIVATE).edit().remove("session.refresh").commit()
        }
    }

    /** Email, Send, the code: through the wall as a person goes. */
    private fun throughTheCode() {
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email"), slow)
        rule.onNodeWithTag("signin-email").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-email-field"), slow)
        rule.onNodeWithTag("signin-email-field").performTextInput("walk@example.org")
        rule.waitForIdle()
        rule.tapInSight("signin-email-send", slow)
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-use-code"), slow)
        rule.onNodeWithTag("signin-use-code").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("signin-code-field"), slow)
        rule.onNodeWithTag("signin-code-field").performTextInput("12345678")
        rule.waitUntil(slow) { !exists("signin-wall") }
    }

    private fun maps(): Int {
        var n = -1
        scenario?.onActivity { n = app.ancienttrees.map.LiveMaps.count }
        return n
    }
}
