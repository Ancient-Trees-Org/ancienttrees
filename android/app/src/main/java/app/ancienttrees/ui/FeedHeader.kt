package app.ancienttrees.ui

// The Feed's header follows the finger (Feed.kt, tester build 13: "comes back
// jerky and rushed"). Pure, so FeedHeaderTest can hold the two rules.
object FeedHeader {
    /** The header's new offset after the list moved by [dy] (negative = reading down). */
    fun follow(shift: Float, dy: Float, hideBy: Float): Float = (shift + dy).coerceIn(-hideBy, 0f)

    /** Where it settles when the finger lets go: all the way in or out, never halfway. */
    fun settle(shift: Float, hideBy: Float, nearTop: Boolean): Float =
        if (nearTop || shift > -hideBy / 2f) 0f else -hideBy
}
