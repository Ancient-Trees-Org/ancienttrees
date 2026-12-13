package app.ancienttrees.ui

import app.ancienttrees.account.Collector
import app.ancienttrees.feed.Here
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertSame
import org.junit.Test

/** PendingPick.kt: a photo chosen in the gallery while Android ended the app still reaches the add flow, for the same tree. */
class PendingPickTest {
    private val fromTreePage = CollectStart(about = "The Olive Trees of Santo Amaro", knownTree = "lis_001", addsPhoto = true)

    @Test
    fun whatAPickIsForSurvivesAndroidsSavedState() {
        val p = PendingPick.of(fromTreePage.copy(droppedAt = Here(38.7, -9.18)))
        assertEquals(p, PendingPick.fromList(PendingPick.toList(p)))
    }

    @Test
    fun nothingBeingChosenSavesAsNothing() {
        val scope = androidx.compose.runtime.saveable.SaverScope { true }
        // Compose's listSaver stores an empty list as no entry, so the state starts as null again.
        assertNull(with(PendingPick.saver) { scope.save(null) })
        assertNull(PendingPick.saver.restore(emptyList<Any?>()))
    }

    @Test
    fun aPhotoChosenAfterTheAppWasEndedOpensTheFlowForTheSameTree() {
        val picked = Collector.Picked(ByteArray(3), 38.7, -9.18, null)
        val restored = PendingPick.fromList(PendingPick.toList(PendingPick.of(fromTreePage)))
        val start = restored.start(picked, listOf(ByteArray(2)), listOf(5))
        assertEquals("lis_001", start.knownTree)
        assertEquals("The Olive Trees of Santo Amaro", start.about)
        assertEquals(true, start.addsPhoto)
        assertSame(picked, start.pickedIn)
        assertEquals(listOf(5), start.pickedMoreMonths)
        assertNull(start.droppedAt)
    }

    @Test
    fun aDroppedPinComesBackWithThePhoto() {
        val p = PendingPick.of(CollectStart(droppedAt = Here(52.2, 5.29)))
        val start = PendingPick.fromList(PendingPick.toList(p)).start(Collector.Picked(ByteArray(1), null, null, null), emptyList(), emptyList())
        assertEquals(Here(52.2, 5.29), start.droppedAt)
    }
}
