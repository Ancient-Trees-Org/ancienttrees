package app.ancienttrees

// MOVE THE PIN FROM A SHEET (Hidde, 2026-12-12: "die knop doet het niet"). EditTree
// and SuggestEdit are AppSheets, their own windows; the pin map composed beside one
// was drawn underneath it and the button seemed dead. PlacePinWindow gives the map a
// window over the sheet. This opens it from inside an AppSheet, the way EditTree
// does, and taps something on the map's window: a tap that lands means it is on top.

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onAllNodesWithTag
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextInput
import androidx.compose.ui.unit.dp
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import app.ancienttrees.ui.AppSheet
import app.ancienttrees.ui.PlacePinWindow
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PinOverSheetWalk {
    @get:Rule val rule = createComposeRule()

    @Test
    @OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
    fun the_pin_map_opens_over_the_edit_sheet() {
        var tapped = false
        rule.setContent {
            var placing by remember { mutableStateOf(false) }
            AppSheet(onDismissRequest = { }) {
                Box(Modifier.size(200.dp).testTag("edit-tree-move-pin").clickable { placing = true }) { Text("Move the pin") }
            }
            if (placing) {
                PlacePinWindow(onDismiss = { placing = false }) {
                    Box(Modifier.fillMaxSize().background(Color.Red).testTag("place-pin").clickable { tapped = true })
                }
            }
        }
        val button = rule.onNodeWithTag("edit-tree-move-pin").fetchSemanticsNode().boundsInWindow
        rule.onNodeWithTag("edit-tree-move-pin").performClick()
        rule.onNodeWithTag("place-pin").assertIsDisplayed().performClick()
        rule.runOnIdle { assertTrue(tapped) }
        // What the person sees where the sheet was, read from the real screen.
        // Drawn under the sheet's window, the map's red never reaches that spot.
        rule.waitForIdle()
        // The window fades in: read again for up to three seconds before calling it.
        fun red(p: Int) = android.graphics.Color.red(p) > 200 && android.graphics.Color.green(p) < 120 && android.graphics.Color.blue(p) < 120
        var px = 0
        for (i in 0 until 15) {
            val shot = InstrumentationRegistry.getInstrumentation().uiAutomation.takeScreenshot()
            px = shot.getPixel(button.center.x.toInt(), button.center.y.toInt())
            if (red(px)) break
            Thread.sleep(200)
        }
        assertTrue("the pin map is under the sheet (pixel where the sheet was ${Integer.toHexString(px)})",
            red(px))
    }

    /** The real pin map in that window: its bar, map and button draw, and Cancel closes it. */
    @Test
    @OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
    fun the_real_pin_map_draws_in_its_window() {
        val tree = app.ancienttrees.feed.Tree(
            id = "test", name = "A tree in Baarn", species = "Pedunculate Oak (Quercus robur)", age = null, ageShort = null,
            lat = 52.2116, lng = 5.2868, city = "Baarn", citySlug = "baarn", country = "Netherlands", neighbourhood = "",
            access = "", paidEntry = false, transport = "", story = "", storyLatin = emptyList(), howToRecognise = "",
            url = "", precision = app.ancienttrees.feed.Precision.CONFIRMED, photo = null, saves = 0, mini = false,
        )
        var closed = false
        rule.setContent {
            var placing by remember { mutableStateOf(true) }
            AppSheet(onDismissRequest = { }) { Box(Modifier.size(200.dp)) { Text("Edit tree") } }
            if (placing) {
                PlacePinWindow(onDismiss = { placing = false; closed = true }) {
                    app.ancienttrees.ui.PlacePin(tree = tree, account = null, signedIn = true, onNeedsSignIn = { },
                        onDismiss = { placing = false; closed = true }, onPlaced = { _, _ -> })
                }
            }
        }
        rule.onNodeWithTag("place-pin-send").assertIsDisplayed()
        Thread.sleep(3000)
        // For a person to look at: adb pull /sdcard/pin-over-sheet.png
        InstrumentationRegistry.getInstrumentation().uiAutomation
            .executeShellCommand("screencap -p /sdcard/pin-over-sheet.png").close()
        Thread.sleep(1500)
        rule.onNodeWithTag("place-pin-cancel").performClick()
        rule.runOnIdle { assertTrue("Cancel did not close the pin map", closed) }
    }

    /**
     * THE ADDRESS FIELD STANDS UNDER THE TITLE BAR (found 2026-12-29): it was drawn
     * behind it, so nobody could type an address here. Where it stands is asked and
     * not only tapped, because a test's tap goes straight through the bar.
     */
    @Test
    fun an_address_can_be_typed_on_the_pin_map() {
        val tree = app.ancienttrees.feed.Tree(
            id = "test", name = "A tree in Baarn", species = "Pedunculate Oak (Quercus robur)", age = null, ageShort = null,
            lat = 52.2116, lng = 5.2868, city = "Baarn", citySlug = "baarn", country = "Netherlands", neighbourhood = "",
            access = "", paidEntry = false, transport = "", story = "", storyLatin = emptyList(), howToRecognise = "",
            url = "", precision = app.ancienttrees.feed.Precision.CONFIRMED, photo = null, saves = 0, mini = false,
        )
        var placed: Pair<Double, Double>? = null
        rule.setContent {
            PlacePinWindow(onDismiss = { }) {
                app.ancienttrees.ui.PlacePin(tree = tree, account = null, signedIn = true, onNeedsSignIn = { },
                    onDismiss = { }, onPlaced = { la, lo -> placed = la to lo })
            }
        }
        val bar = rule.onNodeWithTag("place-pin-bar").fetchSemanticsNode().boundsInWindow
        val field = rule.onNodeWithTag("pin-address").assertIsDisplayed().fetchSemanticsNode().boundsInWindow
        assertTrue("the address field (top ${field.top}) is behind the title bar (bottom ${bar.bottom})",
            field.top >= bar.bottom)
        // For a person to look at: adb pull /sdcard/pin-address.png
        Thread.sleep(3000)
        InstrumentationRegistry.getInstrumentation().uiAutomation
            .executeShellCommand("screencap -p /sdcard/pin-address.png").close()
        Thread.sleep(1500)
        rule.onNodeWithTag("pin-address").performClick()
        rule.onNodeWithTag("pin-address").performTextInput("52.2201, 5.2902")
        rule.onNodeWithTag("pin-address-coordinates").assertIsDisplayed()
        InstrumentationRegistry.getInstrumentation().uiAutomation
            .executeShellCommand("screencap -p /sdcard/pin-address-typing.png").close()
        Thread.sleep(1500)
        rule.onNodeWithTag("pin-address-coordinates").performClick()
        rule.waitUntil(10_000) { rule.onAllNodesWithTag("place-pin-send").fetchSemanticsNodes().isNotEmpty() }
        rule.onNodeWithTag("place-pin-send").performClick()
        rule.runOnIdle {
            val p = placed
            assertTrue("the typed spot was not the one placed: $p",
                p != null && Math.abs(p.first - 52.2201) < 0.001 && Math.abs(p.second - 5.2902) < 0.001)
        }
    }
}
