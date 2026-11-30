package app.ancienttrees.account

import app.ancienttrees.feed.Tree
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Edit tree's Pending, the same six fields and rules as the iPhone's EditTreeTests. */
class EditTreePendingTest {
    private val s = OwnSighting(
        id = "6f1a2b3c-0000-4000-8000-000000000001", treeId = null, name = "The Tortworth Chestnut",
        species = "Sweet Chestnut", age = "600", girthCm = 1100, lat = 51.6385, lng = -2.4521, date = 0L,
        status = "published",
    )
    private val seen = Tree.Seen("The Tortworth Chestnut", "Sweet Chestnut", "600", 1100, 51.6385, -2.4521)

    @Test fun nothingChangedIsNotPending() = assertFalse(OwnSighting.pending(s, seen))

    @Test fun noSeenIsNeverPending() = assertFalse(OwnSighting.pending(s, null))

    @Test fun aNewNameAgeOrGirthIsPending() {
        assertTrue(OwnSighting.pending(s, seen.copy(name = "Chestnut")))
        assertTrue(OwnSighting.pending(s, seen.copy(age = "300")))
        assertTrue(OwnSighting.pending(s, seen.copy(girthCm = null)))
    }

    @Test fun aPinMovedAMetreIsNotPendingButAStreetIs() {
        assertFalse(OwnSighting.pending(s, seen.copy(lat = 51.63851)))
        assertTrue(OwnSighting.pending(s, seen.copy(lat = 51.6400)))
    }

    @Test fun spacesAroundAWordAreNotAnEdit() = assertFalse(OwnSighting.pending(s, seen.copy(name = " The Tortworth Chestnut ")))
}
