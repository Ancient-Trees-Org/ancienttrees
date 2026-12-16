package app.ancienttrees

// A CLOSED SHEET IS GONE (the user walk on 16, 2026-12-16). Two quick taps beside a
// sheet left its window behind, invisible and over the whole screen: no tap and no
// Back reached the app any more until it was ended (reader 2557, "dead taps"; in
// every build since 2026-11-10). The second tap interrupted the slide down that
// Lingering waits for, and an interrupted wait never let the sheet go.

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.size
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.test.click
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.unit.dp
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.ui.AppSheet
import app.ancienttrees.ui.LingeringIf
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class SheetGoesWalk {
    @get:Rule val rule = createComposeRule()

    private var show by mutableStateOf(false)

    @OptIn(ExperimentalMaterial3Api::class)
    private fun content() = rule.setContent {
        Box(Modifier.fillMaxSize().testTag("behind").clickable { })
        LingeringIf(show) {
            AppSheet(onDismissRequest = { show = false }) { Box(Modifier.size(200.dp).testTag("in-the-sheet")) }
        }
    }

    private fun there() = rule.onAllNodes(hasTestTag("in-the-sheet")).fetchSemanticsNodes().isNotEmpty()

    private fun tapBeside() {
        val scrim = rule.onAllNodes(hasContentDescription("Close sheet"))
        if (scrim.fetchSemanticsNodes().isNotEmpty()) runCatching { scrim.onFirst().performTouchInput { click(Offset(centerX, 200f)) } }
    }

    /** [close], then a tap beside the sheet [gap] ms into the slide down; the gaps that left it standing. */
    private fun leftBehind(close: () -> Unit): List<Int> {
        content()
        val stuck = mutableListOf<Int>()
        for (gap in 16..400 step 16) {
            rule.runOnIdle { show = true }
            rule.waitUntil(5_000) { there() }
            rule.waitForIdle()
            rule.mainClock.autoAdvance = false
            close()
            rule.mainClock.advanceTimeBy(gap.toLong())
            tapBeside()
            rule.mainClock.advanceTimeBy(3_000)
            rule.mainClock.autoAdvance = true
            rule.waitForIdle()
            if (there()) {
                stuck += gap
                // Shown and closed again in peace, so the next gap starts clean.
                rule.runOnIdle { show = true }
                rule.waitForIdle()
                rule.runOnIdle { show = false }
                rule.waitForIdle()
            }
        }
        return stuck
    }

    @Test
    fun a_second_tap_beside_a_sheet_never_leaves_it_behind() =
        assertEquals("left behind, the second tap this many ms later", emptyList<Int>(), leftBehind { tapBeside() })

    @Test
    fun a_tap_while_a_sheet_goes_by_itself_never_leaves_it_behind() =
        assertEquals("left behind, the tap this many ms later", emptyList<Int>(), leftBehind { rule.runOnUiThread { show = false } })
}
