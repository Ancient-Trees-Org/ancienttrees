package app.ancienttrees

// "NO TREES YET" IS NOT SAID ABOUT TREES THAT DID NOT LOAD (the small-phone walk on 16,
// 2026-12-16): opened without signal, Profile told an account with eight trees it had
// none, and kept saying so after the signal came back. Here the server answers nothing,
// then one tree.

import android.content.Context
import android.content.Intent
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createEmptyComposeRule
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.account.Supa
import org.junit.After
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
@OptIn(ExperimentalTestApi::class)
class NoSignalWalk {
    @get:Rule val rule = createEmptyComposeRule()

    @After fun off() { Supa.testAnswer = null }

    private fun launch() = Intent(ApplicationProvider.getApplicationContext<Context>(), MainActivity::class.java)
        .putExtra("args", arrayOf("-no-cover", "-no-wall", "-at=52.37,4.89", "-tab=2"))
        .putExtra("AT_TEST_SESSION", "no-such-token|no-such-token|00000000-0000-0000-0000-000000000001|nobody@example.invalid")

    private val one = """[{"id":"00000000-0000-0000-0000-0000000000aa","name":"The Walk Oak","lat":52.37,"lng":4.89,
        "taken_at":"2026-12-01T10:00:00Z","created_at":"2026-12-01T10:00:00Z","status":"mine"}]"""

    @Test fun your_trees_come_back_with_the_signal() {
        Supa.testAnswer = { Supa.Reply(0, "") }
        ActivityScenario.launch<MainActivity>(launch()).use {
            rule.waitUntilAtLeastOneExists(hasTestTag("mytrees-not-loaded"), 60_000)
            Supa.testAnswer = { path -> Supa.Reply(200, if ("sightings?select=*" in path) one else "[]") }
            rule.waitUntilAtLeastOneExists(hasText("The Walk Oak"), 40_000)
            rule.waitUntilDoesNotExist(hasTestTag("mytrees-not-loaded"), 5_000)
        }
    }

    @Test fun an_account_without_trees_still_reads_no_trees_yet() {
        Supa.testAnswer = { Supa.Reply(200, "[]") }
        val ctx = ApplicationProvider.getApplicationContext<Context>()
        ActivityScenario.launch<MainActivity>(launch()).use {
            rule.waitUntilAtLeastOneExists(hasText(ctx.getString(R.string.mt_no_trees)), 60_000)
        }
    }
}
