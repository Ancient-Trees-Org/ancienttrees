// A place we have no trees for becomes an ask to add one (Hidde, 2026-10-25),
// ported from ios Screens/EmptyPlace.swift.
//
// Google Maps and Apple Maps answer a search for any real town, whatever their
// own data holds there. The place comes from our own list (search_places,
// supabase/search-places.sql: towns, counties, states, countries, islands, parks
// and postcodes, in any language and with a typing error in it), the same list and
// the same rules as the website's and the iPhone's search (Hidde, 2026-12-17:
// "Build it into the iPhone and Android apps too"). It was the phone's own
// android.location.Geocoder until then.

package app.ancienttrees.ui

import app.ancienttrees.account.Supa
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Tree
import org.json.JSONArray
import org.json.JSONObject
import java.util.Locale

/** A place in the world, ours or not, as the list gives it. */
data class RealPlace(
    val name: String,
    val country: String,
    val lat: Double,
    val lng: Double,
    /** t town, r state or province, c county, k country, n island, park or known region, z postcode area. */
    val kind: String = "t",
    val region: String = "",
    val zoom: Int = 11,
    /** exact, area (with its state or country behind it), begins, code, or a guess:
     *  close (a typing error), part (a city among other words). */
    val how: String = "exact",
) {
    val id: String get() = "$kind|$name|$country|${(lat * 100).toInt()}|${(lng * 100).toInt()}"

    /** "Ohio, United States": where it lies, never its own name twice. */
    val place: String
        get() = if (kind == "k") "" else (if (region.isEmpty() || region == name) "" else "$region, ") + country

    /** How much the map shows: a town and its lanes at zoom 11, twice as wide for every step out. */
    val span: Double get() = EmptyPlace.SPAN_METRES * Math.pow(2.0, (11 - zoom).toDouble())
}

/**
 * What the search shows for a list of places (EmptyPlace.swift PlaceAnswer): ours
 * among them, the rest on the map, and whether the top one is a town with no tree.
 */
data class PlaceAnswer(
    val ours: List<SearchHit> = emptyList(),
    val rest: List<RealPlace> = emptyList(),
    /** The town the grey card is about. */
    val card: RealPlace? = null,
    /** The town the nearest tree is measured from. */
    val from: RealPlace? = null,
) {
    val isEmpty: Boolean get() = ours.isEmpty() && rest.isEmpty()

    companion object {
        /** [oursFor] says which place of ours one stands for; [nearestKm] how far our nearest tree is from the first. */
        fun make(found: List<RealPlace>, speciesMatch: Boolean, nearestKm: Double?, oursFor: (RealPlace) -> SearchHit?): PlaceAnswer {
            val ours = ArrayList<SearchHit>()
            val rest = ArrayList<RealPlace>()
            val seen = HashSet<String>()
            for (p in found) {
                val o = oursFor(p)
                if (o != null) {
                    // "jamiaca" is Jamaica, though a guess further down is ours.
                    if (p.how == "close" && rest.isNotEmpty()) continue
                    if (o !in ours) ours.add(o)
                } else if (seen.add(if (p.kind == "t") p.id else p.name + "|" + p.country)) {
                    rest.add(p)
                }
            }
            // Cedar, Linden and Olive are towns as well: the tree was meant.
            if (speciesMatch) return PlaceAnswer(ours, rest.take(3))
            val top = found.firstOrNull()?.takeIf { ours.isEmpty() && it.kind == "t" && it.how != "close" && it.how != "part" }
            return PlaceAnswer(
                ours, rest.take(maxOf(2, 5 - ours.size)),
                // A town with one of our trees inside 5 km is not empty.
                card = top?.takeIf { (nearestKm ?: Double.MAX_VALUE) >= EmptyPlace.EMPTY_KM },
                from = top,
            )
        }
    }
}

object EmptyPlace {
    /** Zoom 11 or so: a town and the country lanes around it. */
    const val SPAN_METRES = 20_000.0

    /** With one of our trees closer than this a place is not empty, in the search and under the map alike. */
    const val EMPTY_KM = 5.0

    /**
     * Whether the map asks for a first tree (EmptyPlace.swift asks): only where there is
     * plainly nothing (Hidde, 2026-12-29), never for a searched place, which has trees, and
     * never before the catalogue is there to say so.
     */
    fun asks(nearestKm: Double?, searching: Boolean): Boolean = nearestKm != null && !searching && nearestKm >= EMPTY_KM

    /**
     * Whether the map is still flying to [asked]: the list stands on the box asked for until
     * the map says what the screen really shows (EmptyPlace.swift onTheWay).
     */
    fun onTheWay(asked: app.ancienttrees.feed.ViewBox?, region: app.ancienttrees.feed.ViewBox?): Boolean =
        asked != null && asked == region

    /**
     * Places matching the query, best first. Empty on any failure (offline), which
     * the screen reads as "nothing matches", the honest thing to say when nothing
     * came back. Nothing typed is kept, here or on the server.
     */
    suspend fun lookup(query: String): List<RealPlace> {
        val body = JSONObject().put("q", query.take(80)).put("n", 6)
        // Whose 72500 and whose Hackney comes first.
        Locale.getDefault().country.takeIf { it.length == 2 }?.let { body.put("near", it) }
        val r = Supa.send("/rest/v1/rpc/search_places", body = body.toString())
        return if (r.ok) read(r.body) else emptyList()
    }

    fun read(json: String): List<RealPlace> = runCatching {
        val a = JSONArray(json)
        (0 until a.length()).map { a.getJSONObject(it) }.map {
            RealPlace(
                it.getString("name"), it.getString("country"), it.getDouble("lat"), it.getDouble("lng"),
                it.getString("kind"), it.optString("region"), it.optInt("zoom", 11), it.optString("how"),
            )
        }
    }.getOrDefault(emptyList())

    /** The nearest tree in our catalogue to a point, and how far. */
    fun nearest(c: Catalogue, lat: Double, lng: Double): Pair<Tree, Double>? =
        c.trees.map { it to Geo.km(lat, lng, it.lat, it.lng) }.minByOrNull { it.second }

    /** "27 km", "3.4 km": whole numbers once the decimal stops meaning anything. */
    fun distance(km: Double, metric: Boolean = !Units.now): String {
        val v = if (metric) km else km * 0.621371
        val u = if (metric) "km" else "mi"
        return if (v < 10) String.format(Locale.US, "%.1f\u00A0%s", v, u) else "${java.text.NumberFormat.getIntegerInstance().format(Math.round(v))} $u"
    }
}
