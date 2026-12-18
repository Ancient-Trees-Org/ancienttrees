package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Test

/** The rules My trees reads its lists by (Sightings.swift, SightingSync.swift). */
class MyTreesTest {
    @Test
    fun stampReadsEveryShapeTheDatabaseSends() {
        // Postgres's own microseconds, our own string without a fraction, and a bare day.
        assertEquals(1762776000000L, MyTrees.stamp("2025-11-10T12:00:00.123456+00:00"))
        assertEquals(1762776000000L, MyTrees.stamp("2025-11-10T12:00:00Z"))
        assertNotNull(MyTrees.stamp("2025-11-10"))
        assertNull(MyTrees.stamp(""))
        assertNull(MyTrees.stamp(null))
    }

    @Test
    fun aNameOnTwoLinesReadsAsOne() {
        assertEquals("The oak on my street", OwnSighting.oneLine("The oak\non my street "))
    }

    @Test
    fun yourTreeIsConfirmedAndFreeAndKeepsItsFields() {
        val t = OwnSighting(id = "A1", treeId = null, name = "Oak", species = "Pedunculate Oak (Quercus robur)",
            girthCm = 420, lat = 52.0, lng = 4.0, date = 0L).asTree()
        assertEquals("Pedunculate Oak", t.commonName)
        assertEquals(420, t.girthCm)
        assertEquals(false, t.paidEntry)
        assertEquals(app.ancienttrees.feed.Precision.CONFIRMED, t.precision)
    }

    /** A reader in Perth, 2026-12-14: published, and gone from her own map until the next catalogue. */
    @Test
    fun aPublishedTreeStaysYoursUntilThisPhoneHasOurs() {
        fun s(id: String, tree: String?, status: String, unsure: Boolean = false) =
            OwnSighting(id = id, treeId = tree, name = id, lat = -31.5, lng = 116.5, date = 0L, status = status, unsure = unsure)
        val all = listOf(s("mine", null, "mine"), s("new", "per_014", "published"), s("photo of ours", "per_001", "published"),
            s("waiting photo", "per_099", "sent"), s("unsure", null, "mine", unsure = true))
        fun ids(mapped: Set<String>?) = MyTrees.yoursOnly(all, mapped).map { it.id }
        assertEquals(listOf("mine", "new"), ids(setOf("per_001")))
        assertEquals("ours has arrived: one pin, not two", listOf("mine"), ids(setOf("per_001", "per_014")))
        assertEquals("no catalogue yet: nothing is guessed", listOf("mine"), ids(null))
    }

    /** Pending before our look, "Only in your trees" after one that did not map it (Hidde, 2026-12-14). */
    @Test
    fun yourOwnTreeSaysWhereItStands() {
        fun says(status: String, tree: String? = null, unsure: Boolean = false) =
            OwnSighting(id = "a", treeId = tree, name = "a", lat = 0.0, lng = 0.0, date = 0L, status = status, unsure = unsure)
                .let { it.awaitsLook to it.onlyYours }
        for (s in listOf("mine", "sent")) assertEquals(s, true to false, says(s))
        for (s in listOf("checking", "declined")) assertEquals(s, false to true, says(s))
        assertEquals(false to false, says("published"))
        for (s in listOf("mine", "sent", "checking", "published", "declined")) {
            assertEquals("a photograph of ours: $s", false to false, says(s, tree = "per_001"))
            assertEquals("belongs to no tree yet: $s", false to false, says(s, unsure = true))
        }
    }

    @Test
    fun theShareLinkIsTheUnlistedPageInLowerCase() {
        assertEquals("https://ancienttrees.app/t?id=00000000-0000-0000-0000-0000000000a1", MyTrees.shareUrl(MyTrees.DEMO_IDS[0]))
    }
}
