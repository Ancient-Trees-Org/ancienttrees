package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** profile_stats()'s answer (supabase/profile-stats.sql); ProfileStatsTests.swift's twin. */
class ProfileStatsTest {
    @Test fun theServersAnswerIsRead() {
        val s = ProfileStats.parse("""{"found":21,"photos":77,"hearts":17,"collected":27,"trees":["a","b"]}""")!!
        assertEquals(ProfileStats(21, 77, 17, 27, listOf("a", "b")), s)
        assertFalse(s.isEmpty)
    }
    /** The server before 2026-12-22's second paste: no hearts, so no tile, never a zero. */
    @Test fun anAnswerWithoutHeartsHasNone() =
        assertNull(ProfileStats.parse("""{"found":1,"photos":2,"notes":3,"collected":4,"trees":[]}""")!!.hearts)
    /** A private profile answers null: no row, never a crash. */
    @Test fun aPrivateProfileIsNoNumbers() = assertNull(ProfileStats.parse("null"))
    @Test fun nothingAddedIsNoRow() =
        assertTrue(ProfileStats.parse("""{"found":0,"photos":0,"notes":0,"collected":0,"trees":[]}""")!!.isEmpty)
}
