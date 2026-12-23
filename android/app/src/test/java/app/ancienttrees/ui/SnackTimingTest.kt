package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

/** The iPhone's SnackTimingTests: four seconds, ten when Undo is the only way back (2026-12-23). */
class SnackTimingTest {
    @Test fun newsGoesAfterFourSeconds() = assertEquals(4_000L, snackMillis(Snack("Photo deleted")))

    @Test fun aSavedTreeGoesAfterFourSeconds() {
        assertEquals(4_000L, snackMillis(Snack("Added to Want to visit", onView = {})))
        assertEquals(4_000L, snackMillis(Snack("Removed from Want to visit", onUndo = {})))
    }

    @Test fun theOnlyWayBackStaysTenSeconds() =
        assertEquals(10_000L, snackMillis(Snack("Note deleted", onUndo = {}, onlyWayBack = true)))
}
