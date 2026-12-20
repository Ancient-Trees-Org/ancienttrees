// A SCREENSHOT OF A PHOTOGRAPH, found before it is sent (Hidde, 2026-12-20:
// "kunnen we het niet verder automatiseren?", "Ja, doe het"). Two opposite edges
// carry plain bands of one colour, what a phone draws around a picture in its
// album. The photograph is the longest stretch between them, so the album's
// buttons and thumbnails go with the bands. GalleryPick.kt asks "Did you take this
// photo yourself?"; a yes keeps only the photograph, and nothing is stored.
//
// The rule is scripts/photo_checks.py photo_between_bands(), the reference; iOS
// Kit/ScreenshotBars.swift and the website's lib/image-downsize-js.ts carry the
// same. Convention: CONVENTIONS.md, "Asking whether somebody took the photograph".

package app.ancienttrees.ui

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.net.Uri
import androidx.exifinterface.media.ExifInterface
import java.io.ByteArrayInputStream
import java.io.File
import java.util.UUID
import kotlin.math.abs
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

object ScreenshotBars {
    /**
     * First and last part of the photograph, as shares of the side the bands stack
     * along, or null when there are no bands. [value] is one sample, 0 to 255.
     */
    fun between(lines: Int, across: Int, value: (line: Int, i: Int, channel: Int) -> Int): Pair<Float, Float>? {
        val flat = BooleanArray(lines)
        val mean = Array(lines) { DoubleArray(3) }
        for (y in 0 until lines) {
            var worst = 0.0
            for (k in 0..2) {
                var sum = 0.0
                var sq = 0.0
                for (i in 2 until across - 2) { val v = value(y, i, k).toDouble(); sum += v; sq += v * v }
                val n = across - 4
                val a = sum / n
                mean[y][k] = a
                worst = maxOf(worst, sq / n - a * a)
            }
            flat[y] = worst < 1.5
        }
        fun apart(a: DoubleArray, b: DoubleArray) = (0..2).maxOf { abs(a[it] - b[it]) }
        val t = (0 until 12).firstOrNull { flat[it] } ?: return null
        val b = (0 until 12).firstOrNull { flat[lines - 1 - it] } ?: return null
        val colour = mean[t]
        if (apart(colour, mean[lines - 1 - b]) >= 10) return null
        var from = 0
        var to = 0
        var start = 0
        var run = 0
        var bands = 0
        for (y in 0..lines) {
            val band = y < lines && flat[y] && apart(mean[y], colour) < 10
            if (band) bands++
            if (band || y == lines) {
                run++
                if (run == 3 || y == lines) {
                    val end = y - run + 1
                    if (end - start > to - from) { from = start; to = end }
                }
            } else {
                if (run >= 3) start = y
                run = 0
            }
        }
        if (from < 5 || lines - to < 5 || to - from < 40 || bands < 10) return null
        return (from + 1f) / lines to (to - 1f) / lines
    }

    /** The photograph inside [b] as left, top, width, height, or null without bands. */
    fun photograph(b: Bitmap): IntArray? {
        look(b, false)?.let { (a, z) -> return intArrayOf(0, (a * b.height).toInt(), b.width, ((z - a) * b.height).toInt()) }
        look(b, true)?.let { (a, z) -> return intArrayOf((a * b.width).toInt(), 0, ((z - a) * b.width).toInt(), b.height) }
        return null
    }

    private fun look(b: Bitmap, turned: Boolean): Pair<Float, Float>? {
        val lines = 200
        val across = 100
        val w = if (turned) lines else across
        val h = if (turned) across else lines
        val small = Bitmap.createScaledBitmap(b, w, h, true)
        val px = IntArray(w * h).also { small.getPixels(it, 0, w, 0, 0, w, h) }
        return between(lines, across) { line, i, k -> px[if (turned) i * w + line else line * w + i] shr (16 - 8 * k) and 0xff }
    }

    /** True when the picture at [uri] is a screenshot of a photograph. */
    suspend fun inside(context: Context, uri: Uri): Boolean = withContext(Dispatchers.IO) {
        runCatching {
            val raw = context.contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: return@runCatching false
            val size = BitmapFactory.Options().apply { inJustDecodeBounds = true }
            BitmapFactory.decodeByteArray(raw, 0, raw.size, size)
            var sample = 1
            while (maxOf(size.outWidth, size.outHeight) / (sample * 2) >= 800) sample *= 2
            val b = BitmapFactory.decodeByteArray(raw, 0, raw.size, BitmapFactory.Options().apply { inSampleSize = sample })
            b != null && photograph(b) != null
        }.getOrDefault(false)
    }

    /** After their yes: the photograph alone, as a file in the cache, its own date kept. */
    suspend fun trimmed(context: Context, uri: Uri): Uri = withContext(Dispatchers.IO) {
        runCatching {
            val raw = context.contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: return@runCatching uri
            val b = BitmapFactory.decodeByteArray(raw, 0, raw.size) ?: return@runCatching uri
            val r = photograph(b) ?: return@runCatching uri
            val f = File(context.cacheDir, "own-photo-${UUID.randomUUID()}.jpg")
            f.outputStream().use { Bitmap.createBitmap(b, r[0], r[1], r[2], r[3]).compress(Bitmap.CompressFormat.JPEG, 95, it) }
            ExifInterface(ByteArrayInputStream(raw)).getAttribute(ExifInterface.TAG_DATETIME_ORIGINAL)?.let { day ->
                ExifInterface(f).apply { setAttribute(ExifInterface.TAG_DATETIME_ORIGINAL, day); saveAttributes() }
            }
            Uri.fromFile(f)
        }.getOrDefault(uri)
    }
}
