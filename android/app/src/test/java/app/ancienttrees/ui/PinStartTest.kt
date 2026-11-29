package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** ESC-2026-11-28: a reader with no fix could not get from Dam square to her tree. */
class PinStartTest {
    @Test fun theNoFixDefaultOpensOnACountry() {
        assertTrue(PinStart.isGuess(52.3731, 4.8922))
        assertEquals(PinStart.COUNTRY_METRES, PinStart.span(52.3731, 4.8922, known = false), 0.0)
    }

    @Test fun aRealSpotOpensOnAStreet() {
        assertFalse(PinStart.isGuess(44.8381, 11.6198)) // Ferrara
        assertEquals(PinStart.STREET_METRES, PinStart.span(44.8381, 11.6198, known = false), 0.0)
    }

    @Test fun aFixAtDamSquareIsStillAStreet() {
        assertEquals(PinStart.STREET_METRES, PinStart.span(52.3731, 4.8922, known = true), 0.0)
    }
}
