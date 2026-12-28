// THE FIRST TREE OPENS BY ITSELF, the twin of ios Kit/FirstTree.swift (Hidde,
// 2026-12-21: "B: uitzoomen, en de mooiste boom gaat vanzelf open lijkt me
// goed", then "Ja, bouwen"). Somebody answers the phone's location question, the
// map goes out until they and one tree worth the walk are both on it, and that
// tree's card rises. CONVENTIONS.md "The first tree opens by itself".
//
// WHICH TREE is the website's judgement: one number per tree and one sentence,
// in /api/first-tree/<lang>.json (site/src/lib/first-tree.ts). Here only the
// distance is divided by it, on the phone, so the position is never sent.
//
// NOTHING IS REMEMBERED (hard rule 11): it follows the answer to the system's
// question and nothing else. Without the file, or with an empty one, the map
// opens as it always did.

package app.ancienttrees.feed

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.util.TimeZone
import kotlin.math.PI
import kotlin.math.atan
import kotlin.math.cos
import kotlin.math.exp
import kotlin.math.ln
import kotlin.math.log10
import kotlin.math.max
import kotlin.math.min
import kotlin.math.tan

class FirstTree {
    /** [2.35] or [2.35, "The one sentence."] in the file. */
    data class Row(val quality: Double, val why: String?)
    data class Feed(val near: Double, val far: Double, val trees: Map<String, Row>, val zones: Map<String, String>)

    /** The tree that opens, for MapTab to show. A new one is a new showing. */
    class Offer(
        val tree: Tree,
        /** Null when we do not know where somebody is. */
        val you: Here?,
        val km: Double?,
        val why: String?,
        /** Further than a walk or a drive: the card asks for a tree closer by. */
        val far: Boolean,
    ) { val at = System.currentTimeMillis() }

    var offer by mutableStateOf<Offer?>(null)
        private set
    private var feed: Feed? = null
    private var running = false

    /**
     * Where the map opens for somebody who keeps their location to themselves: at
     * the best tree of the country the phone's clock stands in, instead of at Dam
     * square. Null until the catalogue and the file are in.
     */
    var home by mutableStateOf<Here?>(null)
        private set

    /** Fetched while the wall or the question is still up, so the tree is known the moment the answer is. */
    suspend fun load(catalogue: Catalogue, language: String, file: String? = null) {
        if (feed == null) feed = withContext(Dispatchers.IO) {
            runCatching { parse(if (file != null) java.io.File(file).readText() else get(language)) }.getOrNull()
        }
        val f = feed ?: return
        forClock(TimeZone.getDefault().id, f, catalogue)?.let { home = Here(it.lat, it.lng) }
    }

    /**
     * The question was answered. Waits a moment for what is still on its way (the
     * file, the phone's first position), then offers the tree once. A map without
     * it after ten seconds is somebody's own already.
     */
    suspend fun begin(allowed: Boolean, catalogue: Catalogue, language: String, file: String? = null, position: () -> Here?) {
        if (running || offer != null) return
        running = true
        try {
            coroutineScope {
                val start = System.currentTimeMillis()
                fun waited() = System.currentTimeMillis() - start
                val loaded = async { load(catalogue, language, file) }
                while (allowed && position() == null && waited() < 10_000) delay(150)
                loaded.await()
                val f = feed ?: return@coroutineScope
                if (f.trees.isEmpty() || waited() > 12_000) return@coroutineScope
                if (allowed) {
                    val p = position() ?: return@coroutineScope
                    val (tree, km) = pick(p, f, catalogue.trees) ?: return@coroutineScope
                    offer = Offer(tree, p, km, f.trees[tree.id]?.why, km > f.far)
                } else {
                    val t = forClock(TimeZone.getDefault().id, f, catalogue) ?: return@coroutineScope
                    offer = Offer(t, null, null, f.trees[t.id]?.why, false)
                }
            }
        } finally {
            running = false
        }
    }

    companion object {
        private val LANGUAGES = setOf("en", "es", "it", "nl", "de", "pt", "fr", "ja", "ko")

        private fun get(language: String): String {
            val lang = if (language in LANGUAGES) language else "en"
            val c = URL("https://ancienttrees.app/api/first-tree/$lang.json").openConnection() as HttpURLConnection
            c.connectTimeout = 15_000
            c.readTimeout = 15_000
            try {
                check(c.responseCode == 200) { "HTTP ${c.responseCode}" }
                return c.inputStream.bufferedReader().use { it.readText() }
            } finally {
                c.disconnect()
            }
        }

        fun parse(json: String): Feed {
            val o = JSONObject(json)
            val trees = o.getJSONObject("trees")
            val zones = o.getJSONObject("zones")
            return Feed(
                near = o.getDouble("near"),
                far = o.getDouble("far"),
                trees = trees.keys().asSequence().associateWith { id ->
                    val r = trees.getJSONArray(id)
                    Row(r.getDouble(0), if (r.length() > 1) r.getString(1) else null)
                },
                zones = zones.keys().asSequence().associateWith { zones.getString(it) },
            )
        }

        /**
         * The lowest (km + near) / quality; a tie goes to the lower id. The same sum
         * as FirstTree.swift and first-tree-rule.ts (data/first-tree-cases.json).
         */
        fun pick(p: Here, feed: Feed, trees: List<Tree>): Pair<Tree, Double>? {
            var best: Pair<Tree, Double>? = null
            var low = Double.POSITIVE_INFINITY
            for (t in trees) {
                val row = feed.trees[t.id] ?: continue
                if (row.quality <= 0) continue
                val km = Geo.km(p.lat, p.lng, t.lat, t.lng)
                val score = (km + feed.near) / row.quality
                if (score < low || (score == low && t.id < (best?.first?.id ?: ""))) { best = t to km; low = score }
            }
            return best
        }

        fun forClock(zone: String, feed: Feed, catalogue: Catalogue): Tree? = feed.zones[zone]?.let { catalogue.byId[it] }

        /** How far, coarsely, for the count of how this goes: never a position. */
        fun band(km: Double?): String = when {
            km == null -> "unknown"
            km < 3 -> "0-3"
            km < 10 -> "3-10"
            km < 30 -> "10-30"
            km < 100 -> "30-100"
            else -> "100+"
        }

        /**
         * How wide the map opens every other time, in metres: wide enough for the
         * third tree nearest to you, never closer than the four kilometres it always
         * had (half of all new phones had no tree within three kilometres).
         */
        fun span(p: Here, trees: List<Tree>): Double {
            val near = doubleArrayOf(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
            for (t in trees) {
                val km = Geo.km(p.lat, p.lng, t.lat, t.lng)
                if (km < near[2]) { near[2] = km; near.sort() }
            }
            val furthest = near.lastOrNull { it.isFinite() } ?: return 4000.0
            val across = furthest * 2 * 1000 * 1.2
            // zoomFor reckons at 52 degrees; a wide view is reckoned where it is.
            return if (across <= 4000) 4000.0
            else max(4000.0, across * cos(52 * PI / 180) / max(0.1, cos(p.lat * PI / 180)))
        }
    }
}

/**
 * THE CAMERA THAT HOLDS YOU AND ONE TREE in the strip of map a card leaves free
 * (TreeMap.swift fit and show). In dp, on MapLibre's 512 tiles; pure, for the test.
 */
object TogetherShot {
    data class Shot(val lat: Double, val lng: Double, val zoom: Double, val millis: Int)

    private fun y(lat: Double) = ln(tan(PI / 4 + lat * PI / 360))

    fun of(you: Here?, tree: Here, width: Double, height: Double, top: Double, bottom: Double, card: Double, widest: Double): Shot {
        // The strip can be as low as 120, so room for the marks themselves and no
        // more: the dot of you is 24 across, the chosen pin 51.
        val north = you == null || tree.lat > you.lat
        val above = if (north) 36.0 else 20.0
        val below = if (north && you != null) 20.0 else 36.0
        val from = you ?: tree
        val stripTop = top + above
        val stripWidth = max(80.0, width - 96)
        // A pin alone goes to the middle of whatever is free.
        val stripHeight = max(if (you == null) 0.0 else 40.0, height - top - card - above - below)
        val across = kotlin.math.abs(from.lng - tree.lng) * PI / 180
        val down = kotlin.math.abs(y(from.lat) - y(tree.lat))
        val free = min(
            if (across > 0) ln(stripWidth * 2 * PI / (512 * across)) / ln(2.0) else 22.0,
            if (down > 0) ln(stripHeight * 2 * PI / (512 * down)) / ln(2.0) else 22.0,
        )
        val zoom = free.coerceIn(widest, if (you == null) 11.0 else 13.2)
        // The pair's middle goes to the strip's middle: the camera looks lower down
        // the map by the points between the two.
        val middle = top + (height - top - bottom) / 2
        val centre = (y(from.lat) + y(tree.lat)) / 2 - (middle - (stripTop + stripHeight / 2)) * 2 * PI / (512 * Math.pow(2.0, zoom))
        val km = Geo.km(from.lat, from.lng, tree.lat, tree.lng)
        return Shot(
            lat = (2 * atan(exp(centre)) - PI / 2) * 180 / PI,
            lng = (from.lng + tree.lng) / 2,
            zoom = zoom,
            // Half a second for a tree round the corner, a second and a half for one in another country.
            millis = (min(1.6, 0.6 + log10(max(1.0, km)) * 0.35) * 1000).toInt(),
        )
    }
}
