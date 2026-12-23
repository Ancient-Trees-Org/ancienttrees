package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** profile_stats()'s answer (supabase/profile-stats.sql); ProfileStatsTests.swift's twin. */
class ProfileStatsTest {
    @Test fun theServersAnswerIsRead() {
        val s = ProfileStats.parse("""{"found":21,"photos":77,"notes":3,"popular":{"tree":"a","photo":"https://x/a.jpg","hearts":4},"ambassador":[{"place":"Baarn","since":"2026-10-18"}],"collected":27,"trees":["a","b"]}""")!!
        assertEquals(ProfileStats(21, 77, 27, listOf("a", "b"), ProfileStats.Popular("a", "https://x/a.jpg", 4), listOf(ProfileStats.Looks("Baarn", "2026-10-18"))), s)
        assertFalse(s.isEmpty)
    }
    /** The server before the second paste, and somebody without a heart: parts left out, never a crash. */
    @Test fun anAnswerWithoutTheNewPartsIsStillRead() {
        assertEquals(ProfileStats(1, 2, 4, emptyList()), ProfileStats.parse("""{"found":1,"photos":2,"notes":3,"collected":4,"trees":[]}"""))
        assertEquals(ProfileStats(1, 2, 4, emptyList()), ProfileStats.parse("""{"found":1,"photos":2,"popular":null,"ambassador":[],"collected":4,"trees":[]}"""))
    }
    /** A private profile answers null: no row, never a crash. */
    @Test fun aPrivateProfileIsNoNumbers() = assertNull(ProfileStats.parse("null"))
    @Test fun nothingAddedIsNoRow() =
        assertTrue(ProfileStats.parse("""{"found":0,"photos":0,"notes":0,"collected":0,"trees":[]}""")!!.isEmpty)
    /** Countries we spell differently from the system still find their flag. */
    @Test fun aCountryFindsItsFlag() {
        assertEquals("NL", app.ancienttrees.ui.PinStart.code("Netherlands"))
        assertEquals("CZ", app.ancienttrees.ui.PinStart.code("Czech Republic"))
        assertEquals("TR", app.ancienttrees.ui.PinStart.code("Turkey"))
        assertNull(app.ancienttrees.ui.PinStart.code("Atlantis"))
    }
    private fun trees(n: Int, species: String, photo: Boolean = true) = (0 until n).map {
        app.ancienttrees.feed.Tree(
            id = "$species$it", name = "t", species = species, age = null, ageShort = null,
            lat = 0.0, lng = 0.0, city = "C", citySlug = "c", country = "N",
            neighbourhood = "", access = "", paidEntry = false, transport = "", story = "s",
            storyLatin = emptyList(), howToRecognise = "", url = "/c/$it", precision = app.ancienttrees.feed.Precision.APPROXIMATE,
            photo = if (photo) app.ancienttrees.feed.Photo("u", null, null, null, null, null, null, null, null, null) else null,
            saves = 0, mini = false,
        )
    }
    /** The grey species: common ones you do not have, most common first (ProfileStatsTests.swift). */
    @Test fun theSpeciesStillToCollect() {
        val oak = trees(20, "Pedunculate Oak (Quercus robur)")
        val all = oak + trees(11, "European Yew (Taxus baccata)") + trees(15, "London Plane (Platanus x hispanica)") +
            trees(30, "Oak (Quercus sp.)") + trees(9, "Ginkgo (Ginkgo biloba)") + trees(12, "Lime (Tilia cordata)", photo = false)
        assertEquals(listOf("London Plane", "Lime", "European Yew"), ProfileStats.missing(all, ProfileStats.species(oak.take(1))).map { it.name })
        // Five species on the map; the genus alone is none of them, collected or not.
        assertEquals(20, ProfileStats.share(all, ProfileStats.species(oak.take(1))))
        assertEquals(0, ProfileStats.share(all, ProfileStats.species(trees(1, "Oak (Quercus sp.)"))))
        assertEquals(100, ProfileStats.share(all, ProfileStats.species(all)))
    }
}
