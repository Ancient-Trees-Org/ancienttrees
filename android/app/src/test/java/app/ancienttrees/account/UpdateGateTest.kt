package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** Play's update-now screen shows only below the build the server names (2026-12-08). */
class UpdateGateTest {
    @Test fun zeroMeansNoMinimum() {
        assertNull(UpdateGate.minBuild("""{"android": {"min_build": 0}}"""))
        assertNull(UpdateGate.minBuild("""{}"""))
    }

    @Test fun readsTheMinimum() {
        assertEquals(12, UpdateGate.minBuild("""{"_what": "x", "android": {"min_build": 12}}"""))
    }

    @Test fun onlyAnOlderBuildMustUpdate() {
        assertTrue(UpdateGate.mustUpdate(11, 12))
        assertFalse(UpdateGate.mustUpdate(12, 12))
        assertFalse(UpdateGate.mustUpdate(13, 12))
        assertFalse(UpdateGate.mustUpdate(11, null))
    }

    @Test fun theShippedFileAsksNothing() {
        val f = listOf("../site/public/app-version.json", "../../site/public/app-version.json")
            .map { java.io.File(it) }.first { it.exists() }
        assertNull(UpdateGate.minBuild(f.readText()))
    }
}
