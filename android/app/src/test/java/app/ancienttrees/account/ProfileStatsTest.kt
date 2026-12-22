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
}
