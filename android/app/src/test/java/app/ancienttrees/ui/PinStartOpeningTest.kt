package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** The Android twin of PinStartTests (iOS): with no fix a pin map opens on your country. */
class PinStartOpeningTest {
    private val trees = listOf(
        Triple(45.46, 9.19, "Italy"), Triple(41.90, 12.50, "Italy"), Triple(44.84, 11.62, "Italy"),
        Triple(52.37, 4.89, "Netherlands"), Triple(51.51, -0.13, "United Kingdom"),
    )
    private val g = PinStart.GUESS_LAT to PinStart.GUESS_LNG

    @Test fun aKnownSpotOpensOnTheStreet() {
        val o = PinStart.opening(44.84, 11.62, true, listOf("IT"), trees)
        assertEquals(PinStart.STREET_METRES, o.metres, 0.0)
    }

    /** Feedback 2423: the street you are in, and a tree 50 km off, on a Pixel. */
    @Test fun aLibraryPhotoThatDoesNotSayWhereOpensOnTheRegion() {
        val o = PinStart.opening(51.16, 0.96, true, listOf("GB"), trees, elsewhere = true)
        assertEquals(51.16, o.lat, 0.0)
        assertEquals(PinStart.REGION_METRES, o.metres, 0.0)
        assertTrue("a pin on a region would be kilometres off", PinStart.tooWide(o.metres))
        assertTrue(!PinStart.tooWide(PinStart.STREET_METRES))
    }

    /** The map opens near the phone; one press used to file the tree there (2026-12-27). */
    @Test fun whereThePhoneIsIsNotAnAnswerUntilThePinWasMoved() {
        assertTrue(!PinStart.mayPlace(dropped = false, moved = false))
        assertTrue(PinStart.mayPlace(dropped = false, moved = true))
        assertTrue("a pin they dropped is their answer", PinStart.mayPlace(dropped = true, moved = false))
    }

    @Test fun theWidthOfTheScreenIsMeasured() {
        assertEquals(400.0, PinStart.across(boxAround(51.16, 0.96, 400.0)), 5.0)
        assertEquals(100_000.0, PinStart.across(boxAround(51.16, 0.96, 100_000.0)), 1_000.0)
    }

    @Test fun noFixOpensOnTheProfilesCountry() {
        val o = PinStart.opening(g.first, g.second, false, listOf("IT", "NL"), trees)
        assertTrue("did not open over Italy", o.lat in 41.0..46.0 && o.lng in 9.0..13.0)
    }

    @Test fun theRegionStandsInWhenTheProfileHasNoCountry() {
        val o = PinStart.opening(g.first, g.second, false, listOf(null, "GB"), trees)
        assertEquals(51.51, o.lat, 0.5)
    }

    @Test fun aCountryWeDoNotMapFallsBackToEurope() {
        val o = PinStart.opening(g.first, g.second, false, listOf("NO"), trees)
        assertEquals(PinStart.COUNTRY_METRES, o.metres, 0.0)
    }

    @Test fun theSystemsNamesMatchOurs() {
        assertEquals("Czech Republic", PinStart.countryName("CZ"))
        assertEquals("United States", PinStart.countryName("US"))
        assertEquals("United Kingdom", PinStart.countryName("GB"))
    }
}
