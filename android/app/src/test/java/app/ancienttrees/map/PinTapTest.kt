package app.ancienttrees.map

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** The Android twin of TreeMapPinTapTests (iOS). */
class PinTapTest {
    private val w = 402f
    private val h = 874f

    @Test fun aPinInTheOpenUpperMapStaysPut() {
        assertFalse(PinTap.needsMove(200f, 300f, w, h, 120f, 40f, 240f))
    }

    @Test fun aPinTheCardWouldCoverIsBroughtUp() {
        assertTrue(PinTap.needsMove(200f, 700f, w, h, 120f, 40f, 240f))
    }

    @Test fun aPinUnderTheFieldOrOffTheEdgeIsBroughtIn() {
        assertTrue(PinTap.needsMove(200f, 100f, w, h, 120f, 40f, 240f))
        assertTrue(PinTap.needsMove(10f, 300f, w, h, 120f, 40f, 240f))
    }

    /** 2026-12-24: the card counted as 400 high, so a pin in the middle slid up under the finger. */
    @Test fun aPinInTheMiddleOfTheScreenStaysPut() {
        assertFalse(PinTap.needsMove(200f, 449f, w, h, 120f, 40f, PinTap.cardCover(h, 1f)))
        assertFalse(PinTap.hidden(200f, 449f, w, h, 120f, PinTap.cardCover(h, 1f), 40f))
    }

    @Test fun aTappedPinNeverZooms() {
        org.junit.Assert.assertEquals(4.2, PinTap.zoomForChosen(true, 4.2, 10.0), 0.0)
        org.junit.Assert.assertEquals(10.0, PinTap.zoomForChosen(false, 4.2, 10.0), 0.0)
        org.junit.Assert.assertEquals(15.0, PinTap.zoomForChosen(false, 15.0, 10.0), 0.0)
    }

    @Test fun onceTheCardIsUpOnlyACoveredPinIsHidden() {
        assertFalse(PinTap.hidden(200f, 300f, w, h, 150f, 380f, 40f))
        assertTrue(PinTap.hidden(200f, 600f, w, h, 150f, 380f, 40f))
    }

    // iOS TreeMapPinTapTests.shift: just far enough, never to the middle (build 45 pass 3).
    @Test fun aPinJustInsideTheCardsStripSlidesOnlyThatFar() {
        // strip ends at 874 - 380 - 40 = 454; a pin at 455 moves up 1, not to the middle.
        val (dx, dy) = PinTap.shift(200f, 455f, w, h, 150f, 380f, 40f)
        org.junit.Assert.assertEquals(0f, dx, 0.001f)
        org.junit.Assert.assertEquals(1f, dy, 0.001f)
    }

    @Test fun aPinAlreadyClearDoesNotMove() {
        org.junit.Assert.assertEquals(0f to 0f, PinTap.shift(200f, 300f, w, h, 150f, 380f, 40f))
    }

    @Test fun aPinUnderTheFieldSlidesDown() {
        val (_, dy) = PinTap.shift(200f, 160f, w, h, 150f, 380f, 40f)
        org.junit.Assert.assertEquals(-30f, dy, 0.001f)
    }
}
