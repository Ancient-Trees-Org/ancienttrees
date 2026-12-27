package app.ancienttrees.ui

import app.ancienttrees.feed.Geo

/**
 * HOW WIDE A PIN MAP OPENS (ESC-2026-11-28, a reader in Ferrara): with no location
 * fix the app's start is Dam square, and a map opened on a street there left a
 * reader in Italy nothing to pan to. A known spot opens on a street; the Dam-square
 * guess opens on a country, Google Maps' scale for a place it does not know.
 */
object PinStart {
    /** The app's no-fix default (MainActivity DAM_SQUARE, the iPhone's ContentView.origin). */
    const val GUESS_LAT = 52.3731
    const val GUESS_LNG = 4.8922
    const val STREET_METRES = 400.0
    const val COUNTRY_METRES = 1_500_000.0

    /**
     * A PHOTO FROM THE LIBRARY THAT DOES NOT SAY WHERE (feedback 2423, 2026-12-12; Hidde,
     * 2026-12-17: "Ja, bouw het"): you are rarely standing at that tree. A reader on a Pixel
     * got the street she was in and her tree stood 50 km off. The region around you fits both.
     */
    const val REGION_METRES = 100_000.0

    /** Wider than this across, a pin says which village and not which tree: zoom in first. */
    const val WIDEST_PIN_METRES = 3_000.0
    fun tooWide(metres: Double): Boolean = metres > WIDEST_PIN_METRES

    /**
     * The map opens where the phone is, which is not an answer: the pin counts once the
     * person has put it somewhere (PinStart.swift mayPlace; Hidde, 2026-12-27).
     */
    fun mayPlace(dropped: Boolean, moved: Boolean): Boolean = dropped || moved

    /** How wide the screen's map is, west to east, in metres. */
    fun across(b: app.ancienttrees.feed.ViewBox): Double {
        val deg = (b.east - b.west).let { if (it < 0) it + 360 else it }
        return deg * 111_320.0 * Math.cos(Math.toRadians((b.south + b.north) / 2))
    }

    /** True when lat/lng is the no-fix default, not a place anybody chose. */
    fun isGuess(lat: Double, lng: Double): Boolean = Geo.km(lat, lng, GUESS_LAT, GUESS_LNG) < 0.05

    /** The span for a pin map starting at lat/lng; `known` when a fix or a dropped pin backs it. */
    fun span(lat: Double, lng: Double, known: Boolean): Double =
        if (known || !isGuess(lat, lng)) STREET_METRES else COUNTRY_METRES

    /** Where the system's English name differs from ours. */
    private val ALIASES = mapOf("Czechia" to "Czech Republic", "Türkiye" to "Turkey", "Turkiye" to "Turkey",
        "United States of America" to "United States",
        "Congo - Kinshasa" to "Democratic Republic of the Congo", "Congo (DRC)" to "Democratic Republic of the Congo", "Myanmar (Burma)" to "Myanmar")

    /** The English name of a region code, spelled the way our countries are. */
    fun countryName(code: String?): String? {
        if (code == null || code.length != 2) return null
        val name = java.util.Locale("", code.uppercase()).getDisplayCountry(java.util.Locale.ENGLISH)
        if (name.isBlank() || name.equals(code, ignoreCase = true)) return null
        return ALIASES[name] ?: name
    }

    /** The way back: "United Kingdom" to "GB", for the flag beside a country's name. */
    fun code(country: String): String? = codes[country]
    private val codes: Map<String, String> by lazy {
        java.util.Locale.getISOCountries().mapNotNull { c -> countryName(c)?.let { it to c } }.toMap()
    }

    /** One place a pin map opens: its middle and how wide. */
    data class Opening(val lat: Double, val lng: Double, val metres: Double)

    /**
     * WITH NO FIX, YOUR COUNTRY (Hidde, 2026-11-29: "Yes, build it"; iOS Kit/PinStart.swift):
     * a known spot opens on its street; the Dam-square guess opens on the first country
     * in [codes] we map trees in (the profile's flag, then the phone's region), else on
     * Western Europe as before.
     */
    fun opening(lat: Double, lng: Double, known: Boolean, codes: List<String?>, trees: List<Triple<Double, Double, String>>, elsewhere: Boolean = false): Opening {
        if (known || !isGuess(lat, lng)) return Opening(lat, lng, if (elsewhere) REGION_METRES else STREET_METRES)
        for (code in codes) {
            val name = countryName(code) ?: continue
            val here = trees.filter { it.third == name }.map { it.first to it.second }
            box(here)?.let { return it }
        }
        return Opening(lat, lng, COUNTRY_METRES)
    }

    /** The trees' middle and a span that shows them, leaving out what lies 1,500 km off the median. */
    fun box(points: List<Pair<Double, Double>>): Opening? {
        if (points.isEmpty()) return null
        val mLat = points.map { it.first }.sorted()[points.size / 2]
        val mLng = points.map { it.second }.sorted()[points.size / 2]
        val main = points.filter { Geo.km(it.first, it.second, mLat, mLng) <= 1_500 }
        if (main.isEmpty()) return null
        val loLat = main.minOf { it.first }; val hiLat = main.maxOf { it.first }
        val loLng = main.minOf { it.second }; val hiLng = main.maxOf { it.second }
        val midLat = (loLat + hiLat) / 2
        val tall = (hiLat - loLat) * 111_000
        val wide = (hiLng - loLng) * 111_000 * Math.cos(Math.toRadians(midLat))
        return Opening(midLat, (loLng + hiLng) / 2, maxOf(tall, wide).times(1.3).coerceIn(50_000.0, 2_500_000.0))
    }

    /** Cached per catalogue and countries: the catalogue holds thousands of trees. */
    private var cache: Pair<String, Opening>? = null
    fun opening(lat: Double, lng: Double, known: Boolean, codes: List<String?>, catalogue: app.ancienttrees.feed.Catalogue, elsewhere: Boolean = false): Opening {
        if (known || !isGuess(lat, lng)) return Opening(lat, lng, if (elsewhere) REGION_METRES else STREET_METRES)
        val key = "${catalogue.version}|${codes.joinToString(",")}"
        cache?.takeIf { it.first == key }?.let { return it.second }
        val o = opening(lat, lng, false, codes, catalogue.trees.map { Triple(it.lat, it.lng, it.country) })
        cache = key to o
        return o
    }

    /**
     * The country on the signed-in profile, held in memory from the account (MainActivity
     * sets it from Profiles.myCountry); never written to the device.
     */
    var profileCountry: String? = null

    /** Which countries to try, in order: the profile's, then the phone's region. */
    fun codes(): List<String?> = listOf(profileCountry, phoneRegion())

    /** The phone's region setting, no permission needed (Locale's country). */
    fun phoneRegion(context: android.content.Context? = null): String? = java.util.Locale.getDefault().country.takeIf { it.length == 2 }
        // A language picked for this app alone ("Français") carries no region; the phone's own does.
        ?: context?.takeIf { android.os.Build.VERSION.SDK_INT >= 33 }
            ?.getSystemService(android.app.LocaleManager::class.java)?.systemLocales?.takeIf { !it.isEmpty }?.get(0)?.country?.takeIf { it.length == 2 }
}
