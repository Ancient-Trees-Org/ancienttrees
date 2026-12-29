// NOTIFICATIONS, walked: the Android twin of ios PushWalk.swift (2026-12-17). Draws a real
// notification the way PushService does when our server's message arrives, taps it, and
// wants the tree it names on screen; then the page in Settings, a switch per kind.
package app.ancienttrees

import android.Manifest
import android.app.NotificationManager
import android.content.Context
import android.content.Intent
import android.os.Build
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.assertIsOff
import androidx.compose.ui.test.assertIsOn
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import app.ancienttrees.account.Push
import app.ancienttrees.account.PushService
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class PushWalk {
    @get:Rule val rule = walkRule()
    private val context = ApplicationProvider.getApplicationContext<Context>()
    private val manager = context.getSystemService(NotificationManager::class.java)
    private var scenario: ActivityScenario<MainActivity>? = null

    @Before fun allow() {
        if (Build.VERSION.SDK_INT >= 33) InstrumentationRegistry.getInstrumentation().uiAutomation
            .grantRuntimePermission(context.packageName, Manifest.permission.POST_NOTIFICATIONS)
        manager.cancelAll()
    }

    @After fun close() { Push.fakedDenied = false; Push.fakedTrees = false; scenario?.close(); manager.cancelAll(); Push.tapped = null }

    private fun launch(vararg more: String) {
        val args = listOf("-no-wall", "-no-cover", "-no-location-ask", "-no-review-prompt", "-signed-in", "-push") + more
        scenario = openApp(Intent(context, MainActivity::class.java).putExtra("args", args.toTypedArray()))
    }

    /** The tree's photograph comes along; without one the words stand alone. */
    @Test fun a_tree_nearby_shows_its_photograph() {
        PushService.show(context, mapOf("title" to "Near you: the Totteridge Yew",
            "body" to "It is thought to be the oldest tree in London.", "link" to "/london#tree=lon_001", "kind" to "nearby",
            "what" to "gift", "lang" to "en", "tree" to "lon_001", "image" to "https://caimvxiyrtifilimlkqw.supabase.co/storage/v1/object/public/photos/lon_001-the-totteridge-yew-de5a4012-500.jpg"))
        var tries = 0
        while (manager.activeNotifications.isEmpty() && tries++ < 100) Thread.sleep(100)
        val n = manager.activeNotifications.single().notification
        assertEquals("trees", n.channelId)
        assertEquals(true, n.getLargeIcon() != null)
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("cmd statusbar expand-notifications").close()
        Thread.sleep(4000)
        // For a person to look at: adb pull /sdcard/push-photo.png
        // Read to its end: the command is only done then.
        android.os.ParcelFileDescriptor.AutoCloseInputStream(ui.executeShellCommand("screencap -p /sdcard/push-photo.png")).use { it.readBytes() }
        ui.executeShellCommand("cmd statusbar collapse").close()
        manager.cancelAll()
        PushService.show(context, mapOf("title" to "A", "body" to "b", "kind" to "nearby", "image" to "https://localhost/none.jpg"))
        assertEquals(null, manager.activeNotifications.singleOrNull()?.notification?.getLargeIcon())
    }

    @Test fun a_tapped_notification_opens_its_tree() {
        launch("-tab=0")
        rule.waitUntilAtLeastOneExists(hasTestTag("tab-map"), 30_000)
        PushService.show(context, mapOf("title" to "Your tree is on the map", "body" to "The Athens olive",
            "link" to "/athens#tree=ath_004", "kind" to "tree"))
        var tries = 0
        while (manager.activeNotifications.isEmpty() && tries++ < 50) Thread.sleep(100)
        val shown = manager.activeNotifications.single().notification
        assertEquals("yours", shown.channelId)
        // The shade, as a person would: Android starts the app only for a tap there.
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("cmd statusbar expand-notifications").close()
        Thread.sleep(2000)
        // For a person to look at: adb pull /sdcard/push-shade.png
        ui.executeShellCommand("screencap -p /sdcard/push-shade.png").close()
        val row = generateSequence(0) { it + 1 }.take(20).firstNotNullOfOrNull {
            Thread.sleep(250)
            ui.windows.firstNotNullOfOrNull { w -> w.root?.findAccessibilityNodeInfosByText("Your tree is on the map")?.firstOrNull() }
                ?: ui.rootInActiveWindow?.findAccessibilityNodeInfosByText("Your tree is on the map")?.firstOrNull()
        }
        if (row != null) {
            val r = android.graphics.Rect().also { row.getBoundsInScreen(it) }
            ui.executeShellCommand("input tap ${r.centerX()} ${r.centerY()}").close()
        } else {
            ui.executeShellCommand("cmd statusbar collapse").close()
            scenario!!.onActivity { shown.contentIntent.send() }
        }
        rule.waitUntilAtLeastOneExists(hasTestTag("tree-page"), 20_000)
        assertEquals(null, Push.tapped)
    }

    /** A note shows its first words; a new follower is a title alone and still arrives. */
    @Test fun a_note_and_a_follower_look_right() {
        launch("-tab=0")
        rule.waitUntilAtLeastOneExists(hasTestTag("tab-map"), 30_000)
        PushService.show(context, mapOf("title" to "Sanne schreef bij je boom", "kind" to "reactions", "link" to "/athens#tree=ath_004",
            "body" to "Mijn opa nam me hier elke zondag mee naartoe. De stam is zo dik dat we er met z'n vieren omheen moesten staan."))
        PushService.show(context, mapOf("title" to "Sanne volgt je nu", "body" to "", "kind" to "followers", "link" to "/activity"))
        var tries = 0
        while (manager.activeNotifications.size < 2 && tries++ < 50) Thread.sleep(100)
        assertEquals(setOf("Sanne schreef bij je boom", "Sanne volgt je nu"),
            manager.activeNotifications.map { it.notification.extras.getString("android.title") }.filterNotNull().toSet())
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("cmd statusbar expand-notifications").close()
        Thread.sleep(2000)
        ui.executeShellCommand("screencap -p /sdcard/push-shade.png").close()
        Thread.sleep(1500)
        ui.executeShellCommand("cmd statusbar collapse").close()
    }

    @Test fun each_switch_moves_by_itself() {
        launch("-tab=2", "-settings", "-mailbox")
        rule.waitUntilAtLeastOneExists(hasTestTag("profile-notifications"), 30_000)
        rule.onNodeWithTag("profile-notifications").performScrollTo().performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("push-yours"), 30_000)
        for (t in listOf("yours", "saved", "following")) rule.onNodeWithTag("push-" + t).assertIsOn()
        // No switch for messages this account never gets.
        rule.onNodeWithTag("push-trees").assertDoesNotExist()
        rule.onNodeWithTag("push-yours").performClick()
        rule.onNodeWithTag("push-yours").assertIsOff()
        rule.onNodeWithTag("push-following").assertIsOn()
        // The mail on the same page, off until somebody asks for it.
        rule.onNodeWithTag("profile-mail-weekly").performScrollTo().assertIsOff()
    }

    @Test fun who_hears_about_trees_has_their_switch() {
        launch("-push-trees", "-tab=2", "-settings", "-notifications", "-mailbox")
        rule.waitUntilAtLeastOneExists(hasTestTag("push-trees"), 30_000)
        rule.onNodeWithTag("push-trees").assertIsOn()
    }

    @Test fun after_a_no_it_says_how() {
        launch("-pushdenied", "-tab=2", "-settings", "-notifications", "-mailbox")
        rule.waitUntilAtLeastOneExists(hasTestTag("push-turn-on"), 30_000)
        rule.onNodeWithTag("push-turn-on").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("permission-open-settings"), 10_000)
        InstrumentationRegistry.getInstrumentation().uiAutomation
            .performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_BACK)
        rule.waitUntilDoesNotExist(hasTestTag("permission-open-settings"), 10_000)
    }

    /** Just signed in: nothing over the map; after the first tree page closes, the question. */
    @Test fun a_new_account_is_asked_after_its_first_tree() {
        // The walks share one process: forget what an earlier one was answered.
        kotlinx.coroutines.runBlocking { Push.faked = true; Push.signedOut(context) }
        launch("-tab=0", "-pushfirst", "-pushnew", "-pushdenied", "-open=tree:lis_001")
        Thread.sleep(8_000)
        rule.onNodeWithTag("push-yes").assertDoesNotExist()
        InstrumentationRegistry.getInstrumentation().uiAutomation
            .performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_BACK)
        rule.waitUntilAtLeastOneExists(hasTestTag("push-yes"), 10_000)
    }

    /** Two new trees in one notification: Activity holds a row for each, a second tap puts no
     *  second Activity over it, and a row opens its tree (ios ActivityWalk; a reader, 2026-12-29). */
    @Test fun several_new_trees_open_the_list_of_them() {
        launch("-tab=0")
        rule.waitUntilAtLeastOneExists(hasTestTag("tab-map"), 30_000)
        val at = java.time.Instant.now().minusSeconds(3600).toString()
        fun row(tree: String?, kind: String, new: Boolean, names: List<String> = emptyList()) = app.ancienttrees.ui.ActivityStore.Row(
            photoId = "demo", treeId = tree, hearts = names.size, latestAt = at, names = names, avatars = names.map { "" },
            isNew = new, kind = kind, userId = "demo", treeName = "The Oak Nobody Heard Of")
        rule.runOnIdle {
            app.ancienttrees.ui.ActivityStore.rows.clear()
            app.ancienttrees.ui.ActivityStore.rows.addAll(listOf(row("ath_004", "tree", true), row("demo", "tree", true),
                row(null, "follow", false, listOf("Sanne")), row("ath_004", "heart", false, listOf("Sanne", "Miguel P."))))
            Push.tapped = "/activity"
        }
        rule.waitUntilAtLeastOneExists(hasTestTag("activity-tree"), 20_000)
        rule.runOnIdle { Push.tapped = "/activity" }
        rule.waitUntil(10_000) { Push.tapped == null }
        rule.waitForIdle()
        assertEquals(2, rule.onAllNodes(hasTestTag("activity-tree")).fetchSemanticsNodes().size)
        shoot("activity")
        rule.onAllNodes(hasTestTag("activity-tree")).onFirst().performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("tree-page"), 20_000)
        back()
        rule.waitUntilAtLeastOneExists(hasTestTag("activity-tree"), 10_000)
        back()
        rule.waitUntilDoesNotExist(hasTestTag("activity-tree"), 10_000)
        app.ancienttrees.ui.ActivityStore.rows.clear()
    }

    private fun back() = InstrumentationRegistry.getInstrumentation().uiAutomation
        .performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_BACK)

    private fun tapSave() = rule.onAllNodes(hasTestTag("tree-save-top") or hasTestTag("tree-save")).onFirst().performClick()

    private fun shoot(name: String) {
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        ui.executeShellCommand("mkdir -p /data/local/tmp/walk").close()
        android.os.ParcelFileDescriptor.AutoCloseInputStream(ui.executeShellCommand("screencap -p /data/local/tmp/walk/$name.png")).use { it.readBytes() }
    }

    /** A tree saved: asked over its page, about that tree, and not at the next save
     *  (ios PushWalk testASavedTreeAsksOnceMore; Hidde, 2026-12-28). */
    @Test fun a_saved_tree_asks_once_more() {
        kotlinx.coroutines.runBlocking { Push.faked = true; Push.signedOut(context) }
        launch("-tab=0", "-pushfirst", "-pushnew", "-pushdenied", "-open=tree:lis_001")
        rule.waitUntilAtLeastOneExists(hasTestTag("tree-page"), 30_000)
        rule.waitUntil(30_000) { Push.askedWhy != null }
        tapSave()
        rule.waitUntilAtLeastOneExists(hasTestTag("push-yes"), 10_000)
        rule.waitUntilAtLeastOneExists(hasText(context.getString(R.string.push_ask_saved_title)), 5_000)
        shoot("push-ask-saved")
        back()
        rule.waitUntilDoesNotExist(hasTestTag("push-yes"), 10_000)
        // Off or on again, whichever the stand-in account made of the first: never a second question.
        tapSave(); Thread.sleep(1_000); tapSave()
        Thread.sleep(4_000)
        rule.onNodeWithTag("push-yes").assertDoesNotExist()
        back()
        Thread.sleep(4_000)
        rule.onNodeWithTag("push-yes").assertDoesNotExist()
    }

    /** A tree added: once "Added to your trees" is put away, the question about that tree. */
    @Test fun a_brand_new_tree_asks() {
        kotlinx.coroutines.runBlocking { Push.faked = true; Push.signedOut(context) }
        launch("-pushfirst", "-pushnew", "-pushdenied", "-collect", "-collect-describe")
        rule.waitUntilAtLeastOneExists(hasTestTag("draft-save"), 30_000)
        rule.onNodeWithTag("draft-save").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("saved-done"), 20_000)
        Thread.sleep(3_000)
        rule.onNodeWithTag("push-yes").assertDoesNotExist()
        rule.onNodeWithTag("saved-done").performClick()
        rule.waitUntilAtLeastOneExists(hasTestTag("push-yes"), 10_000)
        rule.waitUntilAtLeastOneExists(hasText(context.getString(R.string.push_ask_added_title)), 5_000)
        shoot("push-ask-added")
    }

    @Test fun the_question_can_be_put_away() {
        launch("-tab=0", "-pushask")
        rule.waitUntilAtLeastOneExists(hasTestTag("push-yes"), 30_000)
        rule.onNodeWithTag("push-sample").assertExists()
        InstrumentationRegistry.getInstrumentation().uiAutomation
            .performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_BACK)
        rule.waitUntilDoesNotExist(hasTestTag("push-yes"), 10_000)
    }
}
