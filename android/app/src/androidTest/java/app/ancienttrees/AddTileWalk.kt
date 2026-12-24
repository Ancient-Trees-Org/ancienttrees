package app.ancienttrees

// ONE OR TWO COLLECTED TREES END IN "ADD A TREE" (Hidde, 2026-12-17: "Ja, bouw het";
// iOS AddTileWalk.swift). The tile opens the sheet the camera disc opens, with the
// camera and the photos; a full row of three carries none.

import android.content.Context
import android.content.Intent
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.onAllNodesWithTag
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
@OptIn(ExperimentalTestApi::class)
class AddTileWalk {
    @get:Rule val rule = createEmptyComposeRule()

    // THE LIST AT FULL HEIGHT (2026-12-24): at half, on a small phone, the tile's middle
    // stands behind the tab bar while the page opens, and the tap opened the Feed.
    private fun myTrees(collected: String, then: () -> Unit) {
        val context = ApplicationProvider.getApplicationContext<Context>()
        val intent = Intent(context, MainActivity::class.java)
            .putExtra("args", arrayOf("-no-cover", "-no-wall", "-signed-in", "-tab=2", "-sheet=full", "-at=51.5072,-0.1276", "-collected=$collected"))
        ActivityScenario.launch<MainActivity>(intent).use { then() }
    }

    @Test
    fun the_tile_opens_the_add_sheet() = myTrees("lon_001") {
        rule.waitUntilAtLeastOneExists(hasTestTag("mytrees-add-tile"), 60_000)
        rule.onNodeWithTag("mytrees-add-tile").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("add-start"), 15_000)
        rule.waitUntilAtLeastOneExists(hasTestTag("add-library"), 5_000)
    }

    @Test
    fun a_full_row_has_no_tile() = myTrees("lon_001,lon_002,lon_003") {
        // The three tiles' own city tags: the row is drawn.
        rule.waitUntil(60_000) { rule.onAllNodesWithText("London").fetchSemanticsNodes().size >= 3 }
        assertEquals(0, rule.onAllNodesWithTag("mytrees-add-tile").fetchSemanticsNodes().size)
    }
}
