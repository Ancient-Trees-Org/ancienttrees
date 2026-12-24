package app.ancienttrees.map

/**
 * A TAPPED PIN STAYS WHERE THE FINGER PUT IT (Hidde, 2026-11-27: "dan verspringt
 * de hele kaart"), the same rule as TreeMap.pinNeedsMove / pinHidden on iOS
 * (CONVENTIONS.md "Tapping a pin on a map that has a list in a sheet"): the map
 * moves only for a pin out of sight or under the card. Points in pixels, 40 dp
 * of air given in the same unit. Pure, for PinTapTest.
 */
object PinTap {
    /** The zoom a chosen tree is shown at (iOS TreeMap.zoomForChosen): a tapped pin keeps the map's own. */
    fun zoomForChosen(tapped: Boolean, now: Double, city: Double): Double = if (tapped) now else maxOf(now, city)

    /** What a tapped tree's card and the tab bar cover from below (iOS TreeMap.cardCover), in dp. */
    const val COVER_DP = 240f
    fun cardCover(height: Float, density: Float): Float = minOf(COVER_DP * density, height * 0.5f)

    /** Before the card is up: outside the part of the map the card will leave. */
    fun needsMove(x: Float, y: Float, width: Float, height: Float, top: Float, air: Float, cover: Float): Boolean {
        val bottom = height - cover
        return x < air || x > width - air || y < top + air || y > bottom
    }

    /** Once the card is up: outside the strip between the controls and the card. */
    fun hidden(x: Float, y: Float, width: Float, height: Float, top: Float, bottom: Float, air: Float): Boolean =
        x < air || x > width - air || y < top + air || y > height - bottom - air

    /**
     * How far the map must slide so the pin stands just inside the open strip
     * (iOS TreeMap.shift, build 45 pass 3: a pin one point inside the card's strip
     * swung the whole map to the middle; Apple Maps nudges it). Zero when it is
     * already clear. The strip runs from top + air to height - bottom - air.
     */
    fun shift(x: Float, y: Float, width: Float, height: Float, top: Float, bottom: Float, air: Float): Pair<Float, Float> {
        val minX = air
        val maxX = maxOf(minX, width - air)
        val minY = top + air
        val maxY = maxOf(minY, height - bottom - air)
        return (x - x.coerceIn(minX, maxX)) to (y - y.coerceIn(minY, maxY))
    }
}
