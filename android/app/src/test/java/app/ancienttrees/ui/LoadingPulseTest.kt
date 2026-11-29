package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

/** Airbnb's pulse (CONVENTIONS.md "A row that loads from the server"): 1, 0.4 at a quarter, 1 by 80%, held. */
class LoadingPulseTest {
    private fun at(fraction: Double) = LoadingPulse.at((fraction * LoadingPulse.CYCLE_MS).toLong())

    @Test fun fullAtTheStart() = assertEquals(1f, at(0.0), 0.001f)
    @Test fun faintestAtAQuarter() = assertEquals(0.4f, at(0.25), 0.01f)
    @Test fun fullAgainByEightyPercentAndHeld() {
        assertEquals(1f, at(0.8), 0.01f)
        assertEquals(1f, at(0.95), 0.001f)
    }
    @Test fun repeatsEveryCycle() = assertEquals(at(0.25), LoadingPulse.at(LoadingPulse.CYCLE_MS + LoadingPulse.CYCLE_MS / 4), 0.01f)
    @Test fun aBlockLaterInTheWaveIsNeverNegativeTime() = assertEquals(1f, LoadingPulse.at(-LoadingPulse.CYCLE_MS), 0.001f)
}
