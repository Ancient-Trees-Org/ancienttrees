package app.ancienttrees.account

import app.ancienttrees.account.PhotoSends.State
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Test

/**
 * The payoff's send state, and what waits going by itself (iOS 2026-12-03, a reader who
 * tapped Save again because nothing said his photograph had left the phone).
 */
class PhotoSendsTest {
    private val scope = CoroutineScope(Dispatchers.Unconfined)

    @Test fun itSaysSendingUntilTheAccountHasIt() {
        val gate = CompletableDeferred<Boolean>()
        var landed = 0
        val sends = PhotoSends(scope) { landed++ }
        sends.start("A", "k") { gate.await() }
        assertEquals(State.SENDING, sends.state("A"))
        gate.complete(true)
        assertEquals(State.SENT, sends.state("A"))
        assertEquals(1, landed)
    }

    @Test fun oneThatCouldNotGoWaitsAndGoesWithTheConnection() {
        var online = false
        var told = 0
        val sends = PhotoSends(scope)
        sends.start("A", "k", { told++ }) { online }
        assertEquals(State.WAITING, sends.state("A"))
        sends.retry()
        assertEquals(State.WAITING, sends.state("A"))
        assertEquals("said once, not at every try", 1, told)
        online = true
        sends.retry()
        assertEquals(State.SENT, sends.state("A"))
    }

    @Test fun theSamePhotographOfTheSameTreeIsSavedOnce() {
        var went = 0
        val sends = PhotoSends(scope)
        val key = PhotoSends.key("ams_001", byteArrayOf(1, 2, 3))
        assertEquals("A", sends.start("A", key) { went++; true })
        assertEquals("A", sends.start("B", PhotoSends.key("ams_001", byteArrayOf(1, 2, 3))) { went++; true })
        assertEquals(1, went)
        assertNotEquals(key, PhotoSends.key("ams_002", byteArrayOf(1, 2, 3)))
        assertNotEquals(key, PhotoSends.key("ams_001", byteArrayOf(1, 2, 4)))
        sends.removed("a")
        assertEquals("removed by its owner, it may be added again", "C", sends.start("C", key) { went++; true })
        assertEquals(2, went)
    }

    @Test fun nothingOfTheAccountThatLeftGoesLater() {
        val gate = CompletableDeferred<Boolean>()
        var landed = 0
        var tries = 0
        val sends = PhotoSends(scope) { landed++ }
        sends.start("A", "k") { gate.await() }
        sends.start("B", "l") { tries++; false }
        sends.forget()
        gate.complete(true)
        sends.retry()
        assertEquals(0, landed)
        assertEquals(1, tries)
    }

    @Test fun onlyTheStepBackToAConnectionCounts() {
        assertEquals(true, Connection.returned(was = false, now = true))
        assertEquals(false, Connection.returned(was = true, now = true))
        assertEquals(false, Connection.returned(was = true, now = false))
    }
}
