package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/** iOS LargePhotosTests: who sends a large copy, of what, and under which name. */
class LargePhotosTest {
    @Test fun aShareOfNothingIsOurOwnAccountsAlone() {
        assertEquals(true, LargePhotos.open(-1, 0))
        assertEquals(false, LargePhotos.open(0, 0))
        assertEquals(true, LargePhotos.open(4, 5))
        assertEquals("unknown is not open", false, LargePhotos.open(100, 100))
        assertEquals(-1, LargePhotos.number(" -1\n"))
        assertNull(LargePhotos.number("{}"))
    }

    @Test fun aSmallPhotographHasNoLargeCopy() {
        assertEquals(false, LargePhotos.worth(1999, 1500))
        assertEquals(true, LargePhotos.worth(1500, 2000))
    }

    @Test fun theFurtherOnesCarryTheNamesTheSmallCopiesHave() {
        assertEquals((1..3).map { Collector.extraPath("u1", "ID-1", it) }, LargePhotos.extras("u1/ID-1.jpg"))
    }

    // Three photographs, the first removed, one added: it took the last one's file (2026-12-27).
    @Test fun aNewPhotographNeverTakesTheFileOfOneStillThere() {
        val left = listOf("u1/ID-1-extra-2.jpg", "u1/ID-1-extra-3.jpg")
        assertEquals("u1/ID-1-extra-1.jpg", Collector.freeExtraPath("u1", "ID-1", left))
        assertEquals("u1/ID-1-extra-1.jpg", Collector.freeExtraPath("u1", "ID-1", emptyList()))
        assertEquals("u1/ID-1-extra-3.jpg", Collector.freeExtraPath("u1", "ID-1", left.map { it.replace("-3", "-1") }))
    }
}
