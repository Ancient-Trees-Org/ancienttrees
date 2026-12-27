package app.ancienttrees

// SHARE YOUR PHOTO SENDS A CARD BESIDE THE LINK (Hidde, 2026-12-18; iOS
// ShareOwnPhotoWalk.swift and ShareCardTests.swift): the card is drawn in the
// photograph's own shape, and the button under your photograph opens Android's
// share sheet.

import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.isRoot
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipe
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import app.ancienttrees.ui.ShareCard
import java.io.File
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class ShareOwnPhotoWalk {
    @get:Rule val rule = walkRule()
    private val context = ApplicationProvider.getApplicationContext<Context>()

    private fun photo(w: Int, h: Int): Bitmap = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888).also {
        val c = Canvas(it)
        c.drawColor(Color.rgb(184, 212, 230))
        c.drawOval(w * 0.1f, h * 0.1f, w * 0.9f, h * 0.8f, Paint().apply { color = Color.rgb(74, 107, 51) })
    }

    /** A frame for the walk's report (/data/local/tmp/walk, kept by android.yml). */
    private fun keep(name: String) {
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        for (cmd in listOf("mkdir -p /data/local/tmp/walk", "screencap -p /data/local/tmp/walk/$name.png")) {
            android.os.ParcelFileDescriptor.AutoCloseInputStream(ui.executeShellCommand(cmd)).use { it.readBytes() }
        }
    }

    /** The drawn card itself, through the app's own files, which the shell may read. */
    private fun see(card: Bitmap, name: String) {
        val f = File(context.getExternalFilesDir(null), "$name.jpg")
        f.outputStream().use { card.compress(Bitmap.CompressFormat.JPEG, 90, it) }
        val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
        for (cmd in listOf("mkdir -p /data/local/tmp/walk", "cp ${f.path} /data/local/tmp/walk/$name.jpg")) {
            android.os.ParcelFileDescriptor.AutoCloseInputStream(ui.executeShellCommand(cmd)).use { it.readBytes() }
        }
    }

    /** Real photographs from SHARE_CARD_PHOTOS (p0.jpg, p1.jpg), for a session's eyes; the drawn cards in the app's files. */
    @Test
    fun the_card_takes_the_photographs_shape() {
        for ((shape, want) in listOf((1200 to 1600) to (1080 to 1440), (1600 to 1200) to (1440 to 1080))) {
            val card = ShareCard.render(context, photo(shape.first, shape.second), "The Poplar of Borneostraat", "Heemstede, Netherlands")
            assertEquals(want, card.width to card.height)
            see(card, "share-card-${card.width}x${card.height}")
            // White letters stand at the foot, so the words were drawn.
            val row = (0 until card.width).map { card.getPixel(it, card.height - 96) }
            assertTrue("no words on the card", row.count { it == Color.WHITE } > 20)
        }
        val none = ShareCard.render(context, null, "The lime by the water", null, "Small-leaved Lime (Tilia cordata)")
        assertEquals(1080 to 1440, none.width to none.height)
        val dir = InstrumentationRegistry.getArguments().getString("SHARE_CARD_PHOTOS") ?: return
        for ((i, name) in listOf("The Poplar of Borneostraat", "The Fig with the Painted Roots", "The Tisbury Yew",
            "The Christmas Tree of Rosebery Street", "The Dragon Tree of Quinta Conde dos Arcos").withIndex()) {
            val real = BitmapFactory.decodeFile("$dir/p$i.jpg") ?: continue
            ShareCard.render(context, real, name, "Heemstede, Netherlands").compress(Bitmap.CompressFormat.JPEG, 90,
                File(context.getExternalFilesDir(null), "card-$i.jpg").outputStream())
        }
    }

    @Test
    fun share_your_photo_opens_the_share_sheet() {
        val intent = Intent(context, MainActivity::class.java)
            .putExtra("args", arrayOf("-no-cover", "-no-wall", "-signed-in", "-mine-demo", "-mine-of=lon_001", "-open=tree:lon_001",
                "-at=51.6323,-0.2002", "-no-location-ask"))
        // What is handed to the chooser, read as it starts: an open share sheet
        // alone passed on 2026-12-18 with the picture missing.
        var sent: Intent? = null
        val watch = object : android.app.Instrumentation.ActivityMonitor() {
            override fun onStartActivity(i: Intent): android.app.Instrumentation.ActivityResult? {
                if (i.action == Intent.ACTION_CHOOSER) @Suppress("DEPRECATION") { sent = i.getParcelableExtra(Intent.EXTRA_INTENT) }
                return null
            }
        }
        InstrumentationRegistry.getInstrumentation().addMonitor(watch)
        openApp(intent).use {
            // On a slow machine the first look comes before the app has drawn
            // anything, and Compose throws then instead of waiting (2026-12-18).
            rule.waitUntil(60_000) {
                runCatching { rule.onAllNodes(hasTestTag("tree-your-photo-share")).fetchSemanticsNodes().isNotEmpty() }.getOrDefault(false)
            }
            val button = rule.onNodeWithTag("tree-your-photo-share")
            button.performScrollTo()
            // SCROLLED INTO VIEW IS NOT IN THE CLEAR (CI, 2026-12-19): the page's three
            // buttons lie over its foot, so on a small phone the tap fell on them and
            // nothing was shared. A person scrolls on; so does the walk, slowly, so the
            // page does not glide. What it taps must stand above the bar.
            val bar = { rule.onNodeWithTag("tree-collect").fetchSemanticsNode().boundsInRoot.top }
            val foot = { button.fetchSemanticsNode().boundsInRoot.bottom }
            android.util.Log.i("ShareOwnPhotoWalk", "button foot ${foot()}, bar ${bar()}")
            for (i in 0 until 4) {
                if (foot() <= bar()) break
                rule.onAllNodes(isRoot()).onFirst().performTouchInput {
                    swipe(Offset(width / 2f, height * 0.6f), Offset(width / 2f, height * 0.4f), 1200)
                }
                rule.waitForIdle()
            }
            assertTrue("Share your photo stays under the page's buttons", foot() <= bar())
            button.performClick()
            val ui = InstrumentationRegistry.getInstrumentation().uiAutomation
            val end = System.currentTimeMillis() + 15_000
            var over = ""
            while (System.currentTimeMillis() < end) {
                over = ui.rootInActiveWindow?.packageName?.toString().orEmpty()
                if (over.isNotEmpty() && over != context.packageName) break
                // The card is drawn in a coroutine, which waits for the test's clock (walkRule).
                runCatching { rule.mainClock.advanceTimeByFrame() }
                Thread.sleep(300)
            }
            Thread.sleep(2000)
            keep("share-own-photo-sheet")
            assertTrue("tapping Share your photo opened nothing", over.isNotEmpty() && over != context.packageName)
            InstrumentationRegistry.getInstrumentation().removeMonitor(watch)
            assertEquals("the card is not in what is shared", "image/jpeg", sent?.type)
            @Suppress("DEPRECATION") val uri = sent?.getParcelableExtra<android.net.Uri>(Intent.EXTRA_STREAM)
            val card = context.contentResolver.openInputStream(uri!!).use { BitmapFactory.decodeStream(it) }
            assertEquals(1080 to 1440, card.width to card.height)
            val words = sent?.getStringExtra(Intent.EXTRA_TEXT).orEmpty()
            assertTrue("no link beside the card: $words", "https://ancienttrees.app/london/" in words)
            ui.performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_BACK)
        }
    }
}
