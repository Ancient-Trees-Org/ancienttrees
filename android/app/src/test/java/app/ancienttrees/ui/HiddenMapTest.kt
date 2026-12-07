package app.ancienttrees.ui

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** My trees' map lets go in the background when another tab is in front (2026-12-07, build 11 memory kills). */
class HiddenMapTest {
    @Test fun inFrontAlwaysKeepsItsMap() {
        assertTrue(HiddenMap.keep(kept = false, active = true, onScreen = false))
        assertTrue(HiddenMap.keep(kept = true, active = true, onScreen = true))
    }

    @Test fun anotherTabOnScreenChangesNothing() {
        assertTrue(HiddenMap.keep(kept = true, active = false, onScreen = true))
    }

    @Test fun anotherTabInFrontLetsGoInTheBackground() {
        assertFalse(HiddenMap.keep(kept = true, active = false, onScreen = false))
    }

    @Test fun comingBackDoesNotRebuildAHiddenMap() {
        assertFalse(HiddenMap.keep(kept = false, active = false, onScreen = true))
    }
}
