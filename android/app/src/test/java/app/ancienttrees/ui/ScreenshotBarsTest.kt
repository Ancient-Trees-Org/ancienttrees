package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Test
import kotlin.random.Random

/** iOS ScreenshotBarsTests and scripts/test_photo_checks.py draw the same pictures. */
class ScreenshotBarsTest {
    /** Noise on the lines of [photo], black outside it, a light home bar on line [bar]. */
    private fun read(photo: IntRange, bar: Int? = null): Pair<Float, Float>? {
        val r = Random(7)
        val px = Array(200) { y -> IntArray(300) { i -> if (y in photo) r.nextInt(40, 240) else if (y == bar && i / 3 in 32..67) 170 else 0 } }
        return ScreenshotBars.between(200, 100) { y, i, k -> px[y][i * 3 + k] }
    }

    @Test fun aScreenshotWithAHomeBarKeepsOnlyThePhotograph() {
        val r = read(38..161, bar = 197)
        assertNotNull(r)
        assertEquals(39f / 200, r!!.first, 0.001f)
        assertEquals(161f / 200, r.second, 0.001f)
    }

    @Test fun anOrdinaryPhotographIsNotAsked() {
        assertNull(read(0..199))
        // Plain at the top only, as a clear sky is.
        assertNull(read(50..199))
    }
}
