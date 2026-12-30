// MOVING THE PIN OF YOUR OWN TREE MOVES IT (feedback 3249, 2026-12-28). On an old test
// build the pin map of a tree still being added sent us a correction, said "We will
// check it and move the pin", and Save put the tree where it had been. The pin is moved
// to a spot, and the map opened again and taken to that same spot: "The tree is here"
// then has nowhere left to move it, so it is off. The iPhone's OwnPinWalk is the same.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.assertIsEnabled
import androidx.compose.ui.test.assertIsNotEnabled
import androidx.compose.ui.test.hasAnyAncestor
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextInput
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class OwnPinWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    /** A tree still being added: the reader's own case. */
    @Test fun aTreeBeingAddedMovesWithItsPin() {
        open("-collect", "-collect-describe")
        tap(hasTestTag("edit-tree-move-pin"))
        goTo(SPOT)
        send()
        tap(hasTestTag("edit-tree-move-pin"))
        goTo(SPOT)
        rule.onNode(SEND).assertIsNotEnabled()
    }

    /** A tree in your collection that is not on the map yet, through Edit tree and Save. */
    @Test fun aTreeInYourCollectionMovesWithItsPin() {
        open("-mine-demo", "-tab=0", "-open=mine:00000000-0000-0000-0000-0000000000a1")
        openEditPin()
        goTo(SPOT)
        send()
        tap(hasTestTag("edit-tree-save"))
        rule.waitUntil(10_000) { !there(hasTestTag("edit-tree")) }
        openEditPin()
        goTo(SPOT)
        rule.onNode(SEND).assertIsNotEnabled()
    }

    /** Merge is inside Edit tree, above Remove (Hidde, 2026-12-30; OwnPinWalk testMergeIsInEditTree). */
    @Test fun mergeIsInEditTree() {
        open("-mine-demo", "-tab=0", "-open=mine:00000000-0000-0000-0000-0000000000a1")
        tap(hasTestTag("mine-edit"))
        waitFor(hasTestTag("edit-tree-merge"))
        rule.onNode(hasTestTag("edit-tree-merge")).performScrollTo().performClick()
        waitFor(hasText("Merge with"))
    }

    private fun open(vararg args: String) {
        scenario = openApp(Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-signed-in", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover",
                "-no-review-prompt", "-at=52.3731,4.8922") + args))
    }

    private fun openEditPin() {
        tap(hasTestTag("mine-edit"))
        tap(hasTestTag("edit-tree-move-pin"))
    }

    /** Typed coordinates land the pin on one exact spot, where a drag never does. */
    private fun goTo(spot: String) {
        val field = hasSetTextAction() and (hasTestTag("pin-address") or hasAnyAncestor(hasTestTag("pin-address")))
        waitFor(field)
        rule.onAllNodes(field).onFirst().performTextInput(spot)
        tap(hasTestTag("pin-address-coordinates"))
        waitFor(SEND)
        rule.waitForIdle()
        Thread.sleep(1500) // the map's flight there
    }

    private fun send() {
        rule.onNode(SEND).assertIsEnabled().performClick()
        rule.waitUntil(10_000) { !there(hasTestTag("place-pin")) || there(SENT) }
        assertTrue("moving your own pin sent a correction instead", !there(SENT))
    }

    private fun there(m: SemanticsMatcher) = rule.onAllNodes(m).fetchSemanticsNodes().isNotEmpty()
    private fun waitFor(m: SemanticsMatcher) = rule.waitUntil(60_000) { there(m) }
    private fun tap(m: SemanticsMatcher) { waitFor(m); rule.onAllNodes(m).onFirst().performClick() }

    private companion object {
        const val SPOT = "52.37500, 4.90000"
        val SEND = hasTestTag("place-pin-send")
        val SENT = hasText("We will check it and move the pin.")
    }
}
