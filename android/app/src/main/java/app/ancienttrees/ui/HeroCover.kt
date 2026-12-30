// The frame the app opens on, ported from ios Screens/HeroCover.swift and the
// cover block in ContentView.swift: a tree, the promise, and then out of the
// way. It leaves on its own after 2.4 seconds (Hidde, 2026-08-30: 1.4 was gone
// before the seven words could be read), fades in 0.4, and any tap takes it
// away at once; only on a cold start. The photograph is Heroes' pick for this
// launch, the same one Discover's stock hero wears.

package app.ancienttrees.ui

import android.content.Context
import android.graphics.BitmapFactory
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import kotlin.concurrent.thread

/**
 * Heroes.swift: three photographs, a different one every launch. Which was shown
 * last is a device setting (data/cross-device.json hero.index.v1).
 */
internal object Heroes {
    private val names = listOf(R.drawable.hero_1, R.drawable.hero_2, R.drawable.hero_3)
    /** The credit a licence obliges us to show; none for CC0 or Unsplash. */
    // Hidde's own three since 2026-12-30 (Heroes.swift): hero_1 the Atsuta camphor, CC BY-SA;
    // hero_2 the Mirbat baobab and hero_3 the Painswick yews, both sent by readers.
    private val credits = mapOf(0 to "Tomio344456, CC BY-SA 4.0")
    private var current: Int? = null

    /** The one for this launch, resolved once so a redraw cannot swap it mid-scroll. */
    fun pick(context: Context): Int {
        current?.let { return it }
        val prefs = context.getSharedPreferences("device", Context.MODE_PRIVATE)
        val next = (prefs.getInt("hero.index.v1", 0) + 1) % names.size
        prefs.edit().putInt("hero.index.v1", next).apply()
        current = next
        return next
    }

    fun image(i: Int) = names[i]
    fun credit(i: Int) = credits[i]
}

/**
 * THE COVER'S PHOTOGRAPH, UNPACKED OFF THE MAIN THREAD (2026-12-22). painterResource
 * unpacks inside the first composition, and that first frame is the slowest of a cold
 * start. Play flags a daily session once more than 0.1% of its frames take over 700 ms;
 * the map draws outside that count, so a visit has few frames and one slow first frame
 * is enough. MainActivity starts it before setContent, as CataloguePreload, and holds
 * the system splash until it is there, [HOLD_MS] at most.
 */
internal object CoverPhoto {
    /** Past this the cover comes with its words on black, and the photograph when it is ready. */
    const val HOLD_MS = 1_000L

    var image by mutableStateOf<ImageBitmap?>(null)
        private set
    private var startedAt = 0L
    @Volatile private var working = false

    fun start(context: Context) {
        if (image != null || working) return
        working = true
        startedAt = SystemClock.uptimeMillis()
        val app = context.applicationContext
        val screen = app.resources.displayMetrics
        thread(name = "cover-photo") {
            // A phone too short of memory for it opens on the words alone.
            val read = try {
                decode(app, Heroes.image(Heroes.pick(app)), screen.widthPixels, screen.heightPixels)
            } catch (_: Throwable) {
                null
            }
            Handler(Looper.getMainLooper()).post {
                image = read
                working = false
            }
        }
    }

    /** True while the system splash should stay up. */
    fun holdsSplash(): Boolean = working && SystemClock.uptimeMillis() - startedAt < HOLD_MS

    /** The cover has gone: some 15 MB of photograph goes with it. */
    fun drop() {
        image = null
    }

    private fun decode(app: Context, id: Int, width: Int, height: Int): ImageBitmap? {
        val size = BitmapFactory.Options().apply { inJustDecodeBounds = true; inScaled = false }
        BitmapFactory.decodeResource(app.resources, id, size)
        val read = BitmapFactory.Options().apply {
            inScaled = false
            inSampleSize = sample(size.outWidth, size.outHeight, width, height)
        }
        // prepareToDraw: the copy to the graphics chip also happens ahead of the frame.
        return BitmapFactory.decodeResource(app.resources, id, read)?.also { it.prepareToDraw() }?.asImageBitmap()
    }

    /** The largest halving that still covers the screen in both directions. */
    internal fun sample(w: Int, h: Int, width: Int, height: Int): Int {
        var n = 1
        while (w / (n * 2) >= width && h / (n * 2) >= height && w / (n * 2) > 0) n *= 2
        return n
    }
}

@Composable
fun HeroCover(dismiss: () -> Unit) {
    val context = LocalContext.current
    val i = remember { Heroes.pick(context) }
    DisposableEffect(Unit) { onDispose { CoverPhoto.drop() } }
    val shadow = Shadow(Color.Black.copy(alpha = 0.4f), Offset(0f, 2f), 20f)
    val said = stringResource(R.string.discover_hero_1) + " " + stringResource(R.string.discover_hero_2)
    Box(
        Modifier
            .fillMaxSize()
            .background(Color.Black)
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null, onClick = dismiss)
            .semantics { contentDescription = said },
    ) {
        CoverPhoto.image?.let {
            Image(it, null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
        }
        // Dark from 60 percent down, only behind the words (2026-10-14).
        Box(
            Modifier.fillMaxSize().background(
                Brush.verticalGradient(0.6f to Color.Transparent, 0.84f to Color.Black.copy(alpha = 0.45f), 1f to Color.Black.copy(alpha = 0.68f)),
            ),
        )
        Column(
            verticalArrangement = Arrangement.spacedBy(2.dp),
            modifier = Modifier.align(Alignment.BottomStart).fillMaxWidth().padding(start = 24.dp, end = 24.dp, bottom = 110.dp),
        ) {
            Text(stringResource(R.string.discover_hero_1), style = TextStyle(shadow = shadow), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, color = Color.White)
            Text(stringResource(R.string.discover_hero_2), style = TextStyle(shadow = shadow), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, color = Brand.colors.gold)
        }
        Heroes.credit(i)?.let {
            Text(it, fontSize = 11.sp, color = Color.White.copy(alpha = 0.7f), modifier = Modifier.align(Alignment.BottomStart).padding(start = 24.dp, bottom = 44.dp))
        }
    }
}
