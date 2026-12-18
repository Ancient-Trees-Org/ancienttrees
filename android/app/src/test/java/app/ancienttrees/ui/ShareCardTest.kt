package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** The share card's shape and its line breaking (iOS ShareCardTests.swift). */
class ShareCardTest {
    private val ten = { s: String -> s.length * 10f }

    @Test fun theCardTakesThePhotographsShape() {
        assertEquals(1080 to 1440, ShareCard.size(1200, 1600))
        assertEquals(1440 to 1080, ShareCard.size(1600, 1200))
        assertEquals(1080 to 1080, ShareCard.size(900, 900))
        // Taller or wider than a phone photograph: cropped to the nearest end.
        assertEquals(1080 to 1440, ShareCard.size(1080, 1920))
        assertEquals(1440 to 1080, ShareCard.size(1920, 1080))
        // No photograph: the standing card.
        assertEquals(1080 to 1440, ShareCard.size(0, 0))
    }

    @Test fun aNameNeverLeavesOneWordAlone() {
        assertEquals(listOf("The Christmas Tree", "of Rosebery Street"),
            ShareCard.balanced("The Christmas Tree of Rosebery Street", 310f, ten))
        assertEquals(listOf("The Tisbury Yew"), ShareCard.balanced("The Tisbury Yew", 310f, ten))
    }

    @Test fun aNameWithoutSpacesStillBreaks() {
        val lines = ShareCard.balanced("あ".repeat(50), 300f, ten)
        assertTrue(lines.all { ten(it) <= 300f })
        assertEquals(50, lines.sumOf { it.length })
    }

    @Test fun aCityThatIsItsCountryIsSaidOnce() {
        assertEquals("Heemstede, Netherlands", ShareCard.place("Heemstede", "Netherlands"))
        assertEquals("Singapore", ShareCard.place("Singapore", "Singapore"))
    }
}
