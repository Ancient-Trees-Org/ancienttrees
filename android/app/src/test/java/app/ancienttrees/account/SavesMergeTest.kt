package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Test

/**
 * A read of the account's saves that left before a tap must not undo the tap
 * (ButtonWalk on CI's small phone, 2026-12-14: Saves.load replaced the hearts
 * with the server's older list). The iPhone's CloudSync.merge rule.
 */
class SavesMergeTest {
    @Test fun aSaveTappedWhileTheReadWasOnItsWayStays() {
        val phone = mapOf("ams_001" to 200L)
        val server = mapOf("ams_002" to 100L)
        assertEquals(setOf("ams_001", "ams_002"), Saves.merged(phone, server, emptySet()).keys)
    }

    @Test fun aSaveTakenOffWhileTheReadWasOnItsWayStaysOff() {
        val server = mapOf("ams_001" to 100L, "ams_002" to 100L)
        assertEquals(setOf("ams_002"), Saves.merged(emptyMap(), server, setOf("ams_001")).keys)
    }

    @Test fun theServersSavesArriveOnAFreshPhone() {
        val server = mapOf("ams_001" to 100L)
        assertEquals(server, Saves.merged(emptyMap(), server, emptySet()))
    }

    @Test fun thePhonesOwnTimeWins() {
        assertEquals(300L, Saves.merged(mapOf("ams_001" to 300L), mapOf("ams_001" to 100L), emptySet())["ams_001"])
    }
}
