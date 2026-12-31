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

    // Build 21, a phone in Barcelona, 2026-12-31: ten visits "frozen" for 9223324342463 ms.
    @Test fun aFrameAndroidNeverTimedIsNoFrozenFrame() {
        val v = FrameWatch.Visit()
        v.frame(9_223_324_342_463, 44_000, "Map"); v.frame(-1, 44_000, "Map"); v.frame(16, 45_000, "Map")
        assertNull(v.props())
    }
}
