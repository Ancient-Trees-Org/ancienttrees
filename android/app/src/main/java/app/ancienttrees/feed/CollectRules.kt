// The collect flow's decisions, ported from ios Screens/CollectSheet.swift (its
// static functions) and Kit/Sightings.swift (the names of a tree only you have).
// Pure, so every one of them is tested on a machine with no camera and no GPS,
// which is the reason the iPhone pulled them out of its view in the first place.

package app.ancienttrees.feed

import java.text.Normalizer
import java.util.Locale
import kotlin.math.abs
import kotlin.math.atan2
import kotlin.math.cos

object CollectRules {
    /** A tree's name inside a sentence (CollectSheet.midSentence): only a leading "The " changes. */
    fun midSentence(name: String): String = if (name.startsWith("The ")) "the " + name.drop(4) else name

    /**
     * Whether the place step, opened before the phone had a fix (it then shows
     * Dam square), moves to the person now: only while it is the step on
     * screen, only once, and only when it was opened blind (a dropped pin or a
     * known fix is never overruled). Report 2026-11-28, "the pin went to Amsterdam".
     *
     * NEVER AFTER A FINGER (a reader in Réno-Valdieu, 2026-12-11: "when I move to
     * the correct position, the app gets back to my actual position"). She was
     * placing a tree she was not standing at; the fix arrived while she panned
     * and the map flew back to her. A person who moved the map has answered the
     * question, as TreeMap.shouldAim stops aiming once a finger moves it.
     */
    fun followFix(onPlaceStep: Boolean, openedBlind: Boolean, located: Boolean, movedByHand: Boolean): Boolean =
        onPlaceStep && openedBlind && located && !movedByHand

    /** What follows the location question that goes before the camera (ui rememberLocationStep). */
    enum class LocationStep { CAMERA, SHEET }

    /** Somebody who said no a second ago goes on and places the tree by hand; the sheet is for a no from before. */
    fun locationStep(allowed: Boolean, switchedOn: Boolean, justAnswered: Boolean): LocationStep =
        if ((allowed && switchedOn) || (!allowed && justAnswered)) LocationStep.CAMERA else LocationStep.SHEET

    /** Where a coordinate came from (CollectSheet.Fix), written into the record. */
    enum class Fix(val note: String) {
        DEVICE("GPS, standing at the tree"),
        PHOTO("from the photograph's own location"),
        PLACED("placed on the map by hand"),
    }

    /**
     * May this position be filed as where somebody stood? Android's "approximate"
     * location is off by a kilometre or two on purpose, and the last known one can be
     * hours old; both were filed as "GPS, standing at the tree" (the Brockwell Oak, 2 km
     * from its tree, 2026-12-22). Such a position still opens the map in the right area.
     */
    fun exact(accuracyMetres: Float?, ageMillis: Long): Boolean =
        accuracyMetres != null && accuracyMetres <= EXACT_METRES && ageMillis <= EXACT_AGE_MS

    const val EXACT_METRES = 200f
    const val EXACT_AGE_MS = 2 * 60_000L

    /** The three words of `location_basis` (supabase/sighting-location-basis.sql), from a [Fix] note. */
    fun basis(note: String): String? = when {
        note.startsWith("placed on the map") -> "placed"
        note == Fix.PHOTO.note -> "photo"
        note == Fix.DEVICE.note -> "device"
        else -> null
    }

    /** CollectSheet.Route: a coordinate we may stand behind, or the pin step. */
    sealed class Route {
        data class Settle(val fix: Fix) : Route()
        data object AskForThePin : Route()
    }

    /** Never DEVICE on a fallback position; a library photo's own coordinate beats ours. */
    fun route(cameraShot: Boolean, locationKnown: Boolean, photoHasCoordinate: Boolean): Route =
        if (cameraShot) {
            if (locationKnown) Route.Settle(Fix.DEVICE) else Route.AskForThePin
        } else {
            if (photoHasCoordinate) Route.Settle(Fix.PHOTO) else Route.AskForThePin
        }

    /** Everything within 400 m, nearest first, at most five (CollectSheet.nearby). */
    fun nearby(lat: Double, lng: Double, trees: List<Tree>): List<Tree> =
        trees.map { it to Geo.km(lat, lng, it.lat, it.lng) }
            .filter { it.second <= 0.4 }
            .sortedBy { it.second }
            .take(5)
            .map { it.first }

    /** Nothing within 400 m: the closest three within three kilometres (CollectSheet.closest). */
    fun closest(lat: Double, lng: Double, trees: List<Tree>): List<Tree> =
        trees.map { it to Geo.km(lat, lng, it.lat, it.lng) }
            .filter { it.second > 0.4 && it.second <= 3.0 }
            .sortedBy { it.second }
            .take(3)
            .map { it.first }

    /** Accents and case do not count, so "ombu" finds the Ombú. */
    fun fold(s: String): String =
        Normalizer.normalize(s, Normalizer.Form.NFD).replace(Regex("\\p{M}+"), "").lowercase(Locale.ROOT)

    /** Our trees by name, nearest first, at most eight; nothing under two letters. */
    fun search(query: String, lat: Double, lng: Double, trees: List<Tree>): List<Tree> {
        val q = fold(query.trim())
        if (q.length < 2) return emptyList()
        return trees.filter { fold(it.name).contains(q) }
            .map { it to Geo.km(lat, lng, it.lat, it.lng) }
            .sortedBy { it.second }
            .take(8)
            .map { it.first }
    }

    /**
     * WHICH ANSWER LEADS ON "WHICH ONE IS IT?" (Hidde, 2026-12-01: "als alle bomen
     * 500 m wegstaan, moet de meest duidelijke knop Add a new tree zijn"): the list
     * of ours leads only when one of them stands within 80 m, the honest GPS error
     * in a city and the distance [confident] already ticks a tree off at. Further
     * than that the screen asks "A new tree?" (drafts/design-2026-12-01-which-tree).
     */
    const val LIST_LEADS_METRES = 80.0

    fun listLeads(lat: Double, lng: Double, candidates: List<Tree>): Boolean =
        candidates.any { Geo.km(lat, lng, it.lat, it.lng) * 1000 <= LIST_LEADS_METRES }

    /** "within 60 m": the farthest tree listed, up to the next ten metres. */
    fun withinMetres(lat: Double, lng: Double, candidates: List<Tree>): Int {
        val far = candidates.maxOfOrNull { Geo.km(lat, lng, it.lat, it.lng) * 1000 } ?: 0.0
        return ((far.toInt() + 9) / 10 * 10).coerceAtLeast(10)
    }

    /** Further than `nearby` reaches, so picking it says our pin is wrong. */
    fun isFar(lat: Double, lng: Double, t: Tree): Boolean = Geo.km(lat, lng, t.lat, t.lng) > 0.4

    /** "1672 m" is a number to read, "1.7 km" is a distance. */
    fun distance(metres: Int, miles: Boolean = false): String = when {
        // In miles where Distances says so (the test-account walk, 2026-11-17).
        miles && metres < 322 -> "${(metres * 3.28084).toInt()}\u00A0ft"
        miles -> String.format(Locale.ROOT, "%.1f\u00A0mi", metres / 1609.344)
        metres < 1000 -> "$metres\u00A0m"
        else -> String.format(Locale.ROOT, "%.1f\u00A0km", metres / 1000.0)
    }

    /**
     * Eight compass points, as an index into north, north-east ... north-west, or
     * -1 when the two points are the same (a pin dropped exactly on a tree).
     */
    fun compass(fromLat: Double, fromLng: Double, toLat: Double, toLng: Double): Int {
        val dLat = toLat - fromLat
        val dLng = (toLng - fromLng) * cos((fromLat + toLat) / 2 * Math.PI / 180)
        if (abs(dLat) < 1e-7 && abs(dLng) < 1e-7) return -1
        val deg = (Math.toDegrees(atan2(dLng, dLat)) + 360) % 360
        return ((deg + 22.5) / 45).toInt() % 8
    }

    /** CollectSheet.agePhrase: " old" only after a bare quantity. */
    fun ageNeedsOld(age: String?): Boolean? {
        val a = age?.trim().orEmpty()
        if (a.isEmpty()) return null
        return !(a.lowercase(Locale.ROOT).contains("old") || a.contains(","))
    }

    /**
     * Sightings.placePhrase: "in Nara" within [OUR_PLACE_KM] of one of our trees
     * there, and nothing further out: the phone names the town itself (OwnTree's
     * geocode, [renameForTown]). "near Nara" up to 30 km is gone (Plus answer,
     * 2026-11-22: a tree added in Knaresborough was "near Ripon", two bus rides away).
     */
    const val OUR_PLACE_KM = 5.0

    enum class Near { IN }

    fun placeKind(city: String?, km: Double?): Near? {
        if (city.isNullOrEmpty() || km == null) return null
        return if (km <= OUR_PLACE_KM) Near.IN else null
    }

    /**
     * Sightings.townNamed: the name a tree only you have takes once the phone has
     * named the town, when the name is one WE made ([madeUp]: "A tree I found", or
     * "A tree near Ripon" from an older build); a name somebody typed is never
     * touched. Null when nothing changes.
     */
    fun renameForTown(name: String, madeUp: Set<String>, townName: String): String? =
        if (name in madeUp && name != townName) townName else null

    /**
     * The place a tree YOU added is labelled with in My trees (report 1488: the
     * Tortworth Chestnut showed under Westonbirt, 15 km off). Only when one of
     * ours stands within [PLACE_LABEL_KM]; [km] null means it is ours by id.
     * CollectView.placeOfYourTree on the iPhone carries the same number.
     */
    const val PLACE_LABEL_KM = 3.0

    fun placeLabel(city: String?, km: Double?): String? = when {
        city == null -> null
        km == null -> city
        km <= PLACE_LABEL_KM -> city
        else -> null
    }

    /** The nearest of our trees within [withinKm], for naming a tree only you have. */
    fun nearestTree(lat: Double, lng: Double, trees: List<Tree>, withinKm: Double = 30.0): Pair<Tree, Double>? =
        trees.map { it to Geo.km(lat, lng, it.lat, it.lng) }
            .filter { it.second <= withinKm }
            .minByOrNull { it.second }
}
