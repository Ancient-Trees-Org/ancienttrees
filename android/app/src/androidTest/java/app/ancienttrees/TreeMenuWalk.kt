// THE THREE DOTS OFFER TWO CHOICES (Hidde, 2026-12-28: "suggest an edit", "somethings wrong").
// The iPhone's TreeMenuWalk is the same.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.assertCountEquals
import androidx.compose.ui.test.hasAnyAncestor
import androidx.compose.ui.test.hasClickAction
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.isPopup
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.After
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class TreeMenuWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    @Test fun twoChoicesAndTheSecondOpensTheReport() {
        scenario = openApp(Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-signed-in", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover",
                "-no-review-prompt", "-tab=0", "-open=tree:tul_001")))
        val dots = hasContentDescription("Report a problem")
        rule.waitUntil(60_000) { rule.onAllNodes(dots).fetchSemanticsNodes().isNotEmpty() }
        rule.onAllNodes(dots).onFirst().performClick()
        rule.waitUntil(10_000) { rule.onAllNodes(hasTestTag("ours-menu-suggest")).fetchSemanticsNodes().isNotEmpty() }
        rule.onAllNodes(hasClickAction() and hasAnyAncestor(isPopup())).assertCountEquals(2)
        rule.onNode(hasTestTag("ours-menu-wrong")).performClick()
        rule.waitUntil(10_000) { rule.onAllNodes(REPORT).fetchSemanticsNodes().isNotEmpty() }
    }

    private companion object { val REPORT = androidx.compose.ui.test.hasText("Something here is wrong:", substring = true) }
}
