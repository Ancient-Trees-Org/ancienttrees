// HOW EVERY WALK OPENS THE APP (2026-12-26). Two faults that were never the app's
// turned android.yml red on a different test each time:
//
//  1. ANDROID NEVER OPENED THE SCREEN. Launched straight after a close, the window
//     manager sometimes never creates the new activity, and ActivityScenario waits for
//     ever (ButtonWalk 2026-11-27; SignedInRoundTrip on CI 2026-12-25, four minutes in
//     startActivitySync with no onCreate in the log, and the next test fell with it).
//     So the old screen is gone before the next is asked for.
//  2. THE TEST CLOCK DREW OFF THE MAIN THREAD ("performMeasureAndLayout called during
//     measure layout": ButtonWalk 2026-12-18, SaveFailsWalk 2026-12-24). The rule's own
//     dispatcher is unconfined; a standard one queues the work for the main thread.
//
// A new walk uses both: walkRule() and openApp(). scripts/test_android_walk.py says so.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.junit4.ComposeTestRule
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.test.core.app.ActivityScenario
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.runner.lifecycle.ActivityLifecycleMonitorRegistry
import androidx.test.runner.lifecycle.Stage
import kotlinx.coroutines.test.StandardTestDispatcher

@OptIn(androidx.compose.ui.test.ExperimentalTestApi::class, kotlinx.coroutines.ExperimentalCoroutinesApi::class)
fun walkRule(): ComposeTestRule = createEmptyComposeRule(StandardTestDispatcher())

/** Until no MainActivity is alive, at most ten seconds. */
fun waitUntilClosed() {
    val alive = listOf(Stage.PRE_ON_CREATE, Stage.CREATED, Stage.STARTED, Stage.RESUMED, Stage.PAUSED, Stage.STOPPED)
    val end = System.currentTimeMillis() + 10_000
    while (System.currentTimeMillis() < end) {
        var any = false
        InstrumentationRegistry.getInstrumentation().runOnMainSync {
            val m = ActivityLifecycleMonitorRegistry.getInstance()
            any = alive.any { st -> m.getActivitiesInStage(st).any { it is MainActivity } }
        }
        if (!any) break
        Thread.sleep(100)
    }
    Thread.sleep(300)
}

fun openApp(intent: Intent): ActivityScenario<MainActivity> {
    waitUntilClosed()
    return ActivityScenario.launch(intent)
}
