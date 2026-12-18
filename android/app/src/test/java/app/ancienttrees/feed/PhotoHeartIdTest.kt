package app.ancienttrees.feed

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test
import java.io.File

/** Two pictures of one sending name the same sender and have a heart each (2026-12-18: one
 *  tap filled them all). PhotoSetTests.swift testEachPhotographHasItsOwnHeart. */
class PhotoHeartIdTest {
    private fun shot(name: String, by: String?, like: String?) =
        Photo("https://x/$name.jpg", null, null, null, null, null, null, null, null, null, by = by, like = like)

    @Test fun eachPhotographHasItsOwnHeart() {
        assertEquals("s1", shot("a", "s1", "s1").heartId)
        assertEquals("s1-extra-1", shot("b", "s1", "s1-extra-1").heartId)
        assertEquals("an older feed has no like", "s1", shot("a", "S1", null).heartId)
        assertNull(shot("c", null, null).heartId)
    }

    @Test fun theHeartSurvivesARestart() {
        val json = """{"version":"v","trees":[{"id":"t","name":"T","species":"S","lat":1.0,"lng":2.0,"city":"C",
            "city_slug":"c","country":"N","access":"","story":"","url":"","precision":"confirmed",
            "photo":{"url":"https://x/b.jpg","by":"s1","like":"s1-extra-1"}}]}"""
        val rows = json.reader().buffered().use { FeedParser.trees(it) }.rows
        assertEquals("s1-extra-1", rows.single().photo?.heartId)
        val bin = File.createTempFile("heart", ".bin")
        Snapshot.write(bin, "k", "v", rows)
        assertEquals("s1-extra-1", Snapshot.read(bin, "k")!!.second.single().photo?.heartId)
        bin.delete()
    }
}
