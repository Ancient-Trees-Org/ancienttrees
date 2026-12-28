// Your photograph of a tree as a picture to send, the twin of ios
// Kit/ShareCard.swift: the tree you added that has no page yet (OwnTree), and
// since 2026-12-18 also your photograph on the page of one of ours
// (TreeDetail's "Share your photo"), beside the link.
//
// CONVENTION: Strava (CONVENTIONS.md "Sharing something you made that has no
// page"): the words on the photograph, only the name bold, our mark once at the
// foot. The card takes the photograph's own shape, 3:4 to 4:3 (Hidde,
// 2026-12-18: "het ligt ook erg aan of de foto landscape of portrait is").
// The numbers live once in data/share-card.json, for this, the iPhone and the
// website; qa check_the_share_card_is_one_look() refuses a push where one differs.

package app.ancienttrees.ui

import app.ancienttrees.feed.PlaceShown
import android.content.ClipData
import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.graphics.Shader
import android.text.TextPaint
import android.text.TextUtils
import androidx.core.content.FileProvider
import androidx.core.content.res.ResourcesCompat
import androidx.core.graphics.PathParser
import app.ancienttrees.R
import app.ancienttrees.map.SpeciesIcons
import java.io.File
import kotlin.math.roundToInt
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

object ShareCard {
    // data/share-card.json, in pixels.
    const val SHORT = 1080f
    const val MIN_RATIO = 0.75f
    const val MAX_RATIO = 1.3333f
    const val PAD = 64f
    const val NAME_SIZE = 86f
    const val NAME_LINE = 95f
    const val NAME_LINES = 3
    const val NAME_MIN_SCALE = 0.6f
    const val PLACE_SIZE = 50f
    const val PLACE_LINE = 64f
    const val PLACE_GAP = 14f
    const val MARK_GAP = 46f
    const val ICON = 64f
    const val ICON_RADIUS = 15f
    const val ICON_GAP = 18f
    const val ADDRESS_SIZE = 42f
    const val SHADE_ABOVE = 240f
    const val SHADE_HALFWAY = 0.1f
    const val SHADE_AT_NAME = 0.36f
    const val SHADE_AT_FOOT = 0.74f

    /** The photograph's own shape, held between 3:4 and 4:3, the short side always 1080. */
    fun size(width: Int, height: Int): Pair<Int, Int> {
        val ratio = if (width <= 0 || height <= 0) MIN_RATIO else (width / height.toFloat()).coerceIn(MIN_RATIO, MAX_RATIO)
        return if (ratio >= 1f) (SHORT * ratio).roundToInt() to SHORT.toInt() else SHORT.toInt() to (SHORT / ratio).roundToInt()
    }

    /** "Heemstede, Netherlands", and only "Singapore" where city and country are one. */
    fun place(city: String, country: String?): String =
        if (country.isNullOrEmpty() || country == city) PlaceShown.name(city) else "${PlaceShown.name(city)}, ${PlaceShown.country(country)}"

    /** The card, never null: a tree whose photograph has gone missing still gets one, with its species mark. */
    fun render(context: Context, photo: Bitmap?, name: String, place: String?, species: String? = null): Bitmap {
        val (wide, high) = size(photo?.width ?: 0, photo?.height ?: 0)
        val width = wide.toFloat()
        val height = high.toFloat()
        val out = Bitmap.createBitmap(wide, high, Bitmap.Config.ARGB_8888)
        val c = Canvas(out)
        val smooth = Paint(Paint.FILTER_BITMAP_FLAG or Paint.ANTI_ALIAS_FLAG)
        if (photo != null) {
            val k = maxOf(width / photo.width, height / photo.height)
            val w = photo.width * k
            val h = photo.height * k
            c.drawBitmap(photo, null, RectF((width - w) / 2f, (height - h) / 2f, (width + w) / 2f, (height + h) / 2f), smooth)
        } else {
            c.drawColor(0xFF3A5222.toInt())
            drawMark(c, species.orEmpty(), 560f, (width - 560f) / 2f, (height - 560f) / 2f - 80f)
        }

        val inner = width - 2 * PAD
        fun face(font: Int, size: Float) = TextPaint(Paint.ANTI_ALIAS_FLAG).apply {
            typeface = ResourcesCompat.getFont(context, font)
            textSize = size
            color = 0xFFFFFFFF.toInt()
        }
        val namePaint = face(R.font.gabarito_bold, NAME_SIZE)
        var scale = 1f
        var lines = balanced(name, inner) { namePaint.measureText(it) }
        while ((lines.size > NAME_LINES || lines.any { namePaint.measureText(it) > inner }) && scale > NAME_MIN_SCALE) {
            scale -= 0.05f
            namePaint.textSize = NAME_SIZE * scale
            lines = balanced(name, inner) { namePaint.measureText(it) }
        }
        lines = lines.take(NAME_LINES)
        val shownPlace = place?.trim().orEmpty()
        val markTop = height - PAD - ICON
        val placeTop = markTop - MARK_GAP - (if (shownPlace.isEmpty()) 0f else PLACE_LINE)
        val nameTop = placeTop - (if (shownPlace.isEmpty()) 0f else PLACE_GAP) - lines.size * NAME_LINE * scale

        // Darker from above the name down, with a soft start (a white sky shows an edge).
        val top = maxOf(0f, nameTop - SHADE_ABOVE)
        val at = (nameTop - top) / (height - top)
        val shade = Paint().apply {
            shader = LinearGradient(
                0f, top, 0f, height,
                intArrayOf(0, black(SHADE_HALFWAY), black(SHADE_AT_NAME), black(SHADE_AT_FOOT)),
                floatArrayOf(0f, at / 2, at, 1f), Shader.TileMode.CLAMP,
            )
        }
        c.drawRect(0f, top, width, height, shade)

        fun draw(text: String, paint: TextPaint, middle: Float, x: Float) {
            val m = paint.fontMetrics
            val fit = TextUtils.ellipsize(text, paint, inner, TextUtils.TruncateAt.END).toString()
            c.drawText(fit, x, middle - (m.ascent + m.descent) / 2f, paint)
        }
        lines.forEachIndexed { i, line -> draw(line, namePaint, nameTop + (i + 0.5f) * NAME_LINE * scale, PAD) }
        if (shownPlace.isNotEmpty()) draw(shownPlace, face(R.font.gabarito_regular, PLACE_SIZE), placeTop + PLACE_LINE / 2, PAD)
        draw("ancienttrees.app", face(R.font.gabarito_regular, ADDRESS_SIZE), markTop + ICON / 2, PAD + ICON + ICON_GAP)
        BitmapFactory.decodeResource(context.resources, R.drawable.share_icon)?.let { icon ->
            val box = RectF(PAD, markTop, PAD + ICON, markTop + ICON)
            c.save()
            c.clipPath(Path().apply { addRoundRect(box, ICON_RADIUS, ICON_RADIUS, Path.Direction.CW) })
            c.drawBitmap(icon, null, box, smooth)
            c.restore()
        }
        return out
    }

    private fun black(alpha: Float): Int = (255 * alpha).roundToInt() shl 24

    /**
     * The fewest lines that fit, then as even as those lines can be, so a name
     * never leaves one word alone on its last line.
     */
    internal fun balanced(text: String, limit: Float, measure: (String) -> Float): List<String> {
        val words = text.trim().split(Regex("\\s+"))
        // Japanese has no spaces to break on: any letter will do.
        if (words.size == 1 && measure(text) > limit) return broken(words[0].map { it.toString() }, "", limit, measure)
        var best = broken(words, " ", limit, measure)
        val fewest = best.size
        var w = limit - 20f
        while (w > limit / 3f) {
            val t = broken(words, " ", w, measure)
            if (t.size > fewest || t.any { measure(it) > w }) break
            best = t
            w -= 20f
        }
        return best
    }

    private fun broken(words: List<String>, glue: String, limit: Float, measure: (String) -> Float): List<String> {
        val lines = mutableListOf<String>()
        var line = ""
        for (w in words) {
            val next = if (line.isEmpty()) w else line + glue + w
            if (line.isNotEmpty() && measure(next) > limit) {
                lines.add(line)
                line = w
            } else {
                line = next
            }
        }
        if (line.isNotEmpty()) lines.add(line)
        return lines
    }

    /** SpeciesMark on the platform canvas, white at 22 %, as the iPhone's empty card draws it. */
    private fun drawMark(c: Canvas, species: String, side: Float, left: Float, top: Float) {
        val shape = SpeciesIcons.archetype(species.substringBefore("(").trim())
        val parts = SpeciesIcons.icons[shape].orEmpty()
        c.save()
        c.translate(left, top)
        c.scale(side / 40f, side / 40f)
        for (part in parts) {
            val p = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0xFFFFFFFF.toInt(); alpha = (255 * 0.22f * part.alpha).toInt() }
            when (part) {
                is SpeciesIcons.Part.Oval -> c.drawOval(RectF(part.left, part.top, part.right, part.bottom), p)
                is SpeciesIcons.Part.Shape -> {
                    val path = runCatching { PathParser.createPathFromPathData(part.d) }.getOrNull() ?: continue
                    val m = android.graphics.Matrix()
                    part.rotate?.let { m.setRotate(it[0], it[1], it[2]) }
                    part.translate?.let { m.setTranslate(it[0], it[1]) }
                    path.transform(m)
                    c.drawPath(path, p)
                }
            }
        }
        c.restore()
    }

    /** The card as a JPEG in the share folder (FileProvider "photos"), for the share sheet. */
    fun file(context: Context, card: Bitmap): File {
        val dir = File(context.cacheDir, "photos").apply { mkdirs() }
        val f = File(dir, "share-card.jpg")
        f.outputStream().use { card.compress(Bitmap.CompressFormat.JPEG, 90, it) }
        return f
    }

    /**
     * The card and the words with their link to Android's share sheet: Instagram
     * takes the picture, a chat takes both. [photo] is your photograph's bytes;
     * without them (and not [evenWithout]) the words and the link go alone.
     */
    suspend fun send(
        context: Context, photo: ByteArray?, name: String, place: String?, words: String,
        species: String? = null, evenWithout: Boolean = false,
    ) {
        val card = runCatching {
            withContext(Dispatchers.Default) {
                val picture = photo?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }
                if (picture == null && !evenWithout) null else file(context, render(context, picture, name, place, species))
            }
        }.getOrNull()
        val image = card?.let { FileProvider.getUriForFile(context, context.packageName + ".photos", it) }
        val send = Intent(Intent.ACTION_SEND).apply {
            type = if (image != null) "image/jpeg" else "text/plain"
            putExtra(Intent.EXTRA_SUBJECT, name)
            putExtra(Intent.EXTRA_TEXT, words)
            if (image != null) {
                putExtra(Intent.EXTRA_STREAM, image)
                clipData = ClipData.newRawUri(null, image)
                addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
            }
        }
        context.startActivity(Intent.createChooser(send, null))
    }
}
