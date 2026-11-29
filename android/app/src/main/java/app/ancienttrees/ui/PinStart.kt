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

    /** True when lat/lng is the no-fix default, not a place anybody chose. */
    fun isGuess(lat: Double, lng: Double): Boolean = Geo.km(lat, lng, GUESS_LAT, GUESS_LNG) < 0.05

    /** The span for a pin map starting at lat/lng; `known` when a fix or a dropped pin backs it. */
    fun span(lat: Double, lng: Double, known: Boolean): Double =
        if (known || !isGuess(lat, lng)) STREET_METRES else COUNTRY_METRES
}
