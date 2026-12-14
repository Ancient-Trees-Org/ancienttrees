package app.ancienttrees.ui

import app.ancienttrees.account.OwnSighting
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/**
 * A tree you added keeps Edit tree on its public page (Hidde, 2026-12-14, after an
 * Android tester could not edit her own tree once it was live): the page finds your
 * sighting by the id the feed carries, whatever its case.
 */
class OwnRowTest {
    private fun row(id: String) = OwnSighting(id = id, treeId = null, name = "The Lone Oak", lat = 51.9, lng = 6.2, date = 0L, status = "published")

    @Test fun yourPublishedTreeIsFoundByItsSightingId() {
        val mine = row("0A1B2C3D-0000-4000-8000-000000000001")
        assertEquals(mine, ownRowOf("0a1b2c3d-0000-4000-8000-000000000001", listOf(row("other"), mine)))
    }

    @Test fun somebodyElsesTreeIsNotYours() =
        assertNull(ownRowOf("0a1b2c3d-0000-4000-8000-000000000009", listOf(row("0a1b2c3d-0000-4000-8000-000000000001"))))

    @Test fun aTreeOfOursWithoutASightingIsNotYours() {
        assertNull(ownRowOf(null, listOf(row("x"))))
        assertNull(ownRowOf("", listOf(row(""))))
    }
}
