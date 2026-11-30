package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

/** The iPhone's SnackTimingTests: four seconds for news, ten with Undo or View (2026-11-30). */
class SnackTimingTest {
    @Test fun newsGoesAfterFourSeconds() = assertEquals(4_000L, snackMillis(hasAction = false))

    @Test fun undoStaysTenSeconds() = assertEquals(10_000L, snackMillis(hasAction = true))
}
