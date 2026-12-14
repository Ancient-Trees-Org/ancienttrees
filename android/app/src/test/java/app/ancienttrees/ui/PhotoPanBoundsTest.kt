package app.ancienttrees.ui

import androidx.compose.ui.geometry.Offset
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * A magnified photograph could be dragged off the screen until only black was
 * left (Hidde, 2026-12-14). The iPhone's PhotoPanBoundsTests hold the same numbers.
 */
class PhotoPanBoundsTest {
    private val w = 390f
    private val h = 844f

    @Test fun unzoomedDoesNotMove() =
        assertEquals(Offset.Zero, PanBounds.limit(4000f, 3000f, w, h, 1f))

    @Test fun zoomedStopsAtThePicturesEdge() {
        val l = PanBounds.limit(4000f, 3000f, w, h, 2f)
        assertEquals(195f, l.x, 0.01f)
        assertEquals(0f, l.y, 0.01f)
        val far = PanBounds.clamp(Offset(5000f, -5000f), l)
        assertEquals(195f, far.x, 0.01f)
        assertEquals(0f, far.y, 0.01f)
    }

    @Test fun rubberNeverLeavesTheScreen() {
        val l = PanBounds.limit(4000f, 3000f, w, h, 3f)
        val r = PanBounds.rubber(Offset(100_000f, -100_000f), l, w, h)
        assertTrue(r.x < l.x + w)
        assertTrue(r.y > -(l.y + h))
        val inside = Offset(l.x / 2f, 0f)
        assertEquals(inside, PanBounds.rubber(inside, l, w, h))
    }

    @Test fun unknownPictureStillBounded() {
        val l = PanBounds.limit(0f, 0f, w, h, 2f)
        assertEquals(195f, l.x, 0.01f)
        assertEquals(422f, l.y, 0.01f)
    }
}
