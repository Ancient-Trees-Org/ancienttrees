package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class FrameWatchTest {
    @Test fun aVisitWithoutAFrozenFrameSaysNothing() {
        val v = FrameWatch.Visit()
        v.frame(16, 100, "Map"); v.frame(FrameWatch.FROZEN_MS, 200, "Map"); v.held(690, "hang @ x")
        assertNull(v.props())
    }

    @Test fun theLongestFrameNamesItsScreenAndTheLongestHoldItsLine() {
        val v = FrameWatch.Visit()
        v.frame(900, 1_400, "cover"); v.frame(2_100, 3_900, "wall"); v.frame(16, 4_000, "wall")
        v.held(1_900, "hang @ b"); v.held(800, "hang @ a")
        assertEquals(
            mapOf("frozen" to "2", "frames" to "3", "worst_ms" to "2100", "at_secs" to "3", "screen" to "wall", "trace" to "hang @ b"),
            v.props(),
        )
    }
}
