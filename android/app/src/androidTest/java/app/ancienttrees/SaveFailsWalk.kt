package app.ancienttrees

// A SAVE THAT DID NOT ARRIVE SAYS SO (the small-phone walk on 16, 2026-12-16): without
// signal the bar said "Added to Want to visit" while the bookmark went back and the
// tree was kept nowhere. Here the server refuses a session that does not exist.

import android.content.Context
import android.content.Intent
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
@OptIn(ExperimentalTestApi::class)
class SaveFailsWalk {
    @get:Rule val rule = createEmptyComposeRule()

    @Test
    fun a_save_the_server_refused_is_not_called_added() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        val intent = Intent(context, MainActivity::class.java)
            .putExtra("args", arrayOf("-no-cover", "-no-wall", "-at=52.37,4.89", "-open=tree:ams_001"))
            .putExtra("AT_TEST_SESSION", "no-such-token|no-such-token|00000000-0000-0000-0000-000000000001|nobody@example.invalid")
        ActivityScenario.launch<MainActivity>(intent).use {
            rule.waitUntilAtLeastOneExists(hasTestTag("tree-save"), 60_000)
            rule.onNodeWithTag("tree-save").performClick()
            // The first words only: the last space is a no-break one when the line wraps (Text.kt).
            rule.waitUntilAtLeastOneExists(hasText(context.getString(R.string.note_failed).substringBefore('.'), substring = true), 30_000)
        }
    }
}
