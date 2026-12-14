package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

/** Move and Scale for a profile picture (2026-12-14): the iPhone's AvatarCropTests, the same cases. */
class AvatarCropTest {
    private val w = 4000f
    private val h = 3000f
    private val d = 300f

    @Test fun atZoomOneTheShortSideFillsTheCircle() {
        val r = AvatarCrop.rect(w, h, d, 1f, 0f, 0f)
        assertEquals(3000f, r.side, 0.5f)
        assertEquals(500f, r.left, 0.5f)
        assertEquals(0f, r.top, 0.5f)
    }

    @Test fun zoomingInKeepsASmallerSquareAroundTheMiddle() {
        val r = AvatarCrop.rect(w, h, d, 2f, 0f, 0f)
        assertEquals(1500f, r.side, 0.5f)
        assertEquals(2000f, r.left + r.side / 2, 0.5f)
        assertEquals(1500f, r.top + r.side / 2, 0.5f)
    }

    @Test fun draggingFarNeverShowsPastAnEdge() {
        val r = AvatarCrop.rect(w, h, d, 1f, 9999f, 9999f)
        assertEquals(0f, r.left, 0.5f)
        assertEquals(0f, r.top, 0.5f)
        val l = AvatarCrop.rect(w, h, d, 1f, -9999f, 0f)
        assertEquals(4000f, l.left + l.side, 0.5f)
    }

    @Test fun zoomStaysBetweenOneAndFour() {
        assertEquals(3000f, AvatarCrop.rect(w, h, d, 0.2f, 0f, 0f).side, 0.5f)
        assertEquals(750f, AvatarCrop.rect(w, h, d, 10f, 0f, 0f).side, 0.5f)
    }
}
