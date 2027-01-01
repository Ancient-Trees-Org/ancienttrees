// A SECOND TAP ON MAP DOES WHAT THE LOCATE ARROW DOES (Hidde, 2026-11-22), also when the
// app may not know where you are: then it asks, or says location is off. It answered with
// nothing until 2027-01-01 (the iPhone's twin is RefusedWalk's
// testASecondTapOnMapAnswersAsTheArrowDoes). A permission cannot be taken back inside a
// test without Android killing it, so this runs on a phone that has not allowed location:
//   python3 scripts/android_walk.py --no-location --only SecondTapWalk

package app.ancienttrees

import android.Manifest
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.After
import org.junit.Assume.assumeTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class SecondTapWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    @Test fun mapAnswersWithoutLocation() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        assumeTrue("location is allowed on this phone", listOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION)
            .none { context.checkSelfPermission(it) == PackageManager.PERMISSION_GRANTED })
        scenario = openApp(Intent(context, MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover", "-no-review-prompt", "-tab=0")))
        rule.waitUntil(60_000) { there("tab-map") && there("map-count") }
        rule.onAllNodes(hasTestTag("tab-map")).onFirst().performClick()
        // Android's own question, or our sheet once it no longer asks. Its question is
        // another app's window, so it is read from the system and not from our screen.
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        fun asks() = ui.rootInActiveWindow?.packageName?.contains("permissioncontroller") == true
        try {
            // While Android's question is in front our screen has nothing to read, and Compose throws.
            rule.waitUntil(15_000) { asks() || runCatching { there("permission-open-settings") }.getOrDefault(false) }
        } catch (e: androidx.compose.ui.test.ComposeTimeoutException) {
            throw AssertionError("a second tap on Map answered nothing without location", e)
        }
        // Left up, the question would stand over the next test.
        ui.performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_BACK)
    }

    private fun there(tag: String) = rule.onAllNodes(hasTestTag(tag)).fetchSemanticsNodes().isNotEmpty()
}
