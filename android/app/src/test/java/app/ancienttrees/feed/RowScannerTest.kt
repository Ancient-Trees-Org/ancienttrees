// The streaming reader against the whole catalogue: the same trees as reading
// it whole, and the awkward text a row may hold.

package app.ancienttrees.feed

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import java.io.StringReader

class RowScannerTest {
    @Test fun bracesAndQuotesInsideStringsAreText() {
        val json = """{"count":2,"version":"v9","trees":[{"id":"a","story":"a } ] { \" tricky"},{"id":"b","n":{"x":[1,{"y":2}]}}],"after":[{"id":"no"}]}"""
        val r = RowScanner.scan(StringReader(json), "trees")
        assertEquals("v9", r.version)
        assertEquals(2, r.rows.size)
        assertEquals("a", org.json.JSONObject(r.rows[0]).getString("id"))
        assertEquals("a } ] { \" tricky", org.json.JSONObject(r.rows[0]).getString("story"))
        assertEquals(2, org.json.JSONObject(r.rows[1]).getJSONObject("n").getJSONArray("x").getJSONObject(1).getInt("y"))
    }

    /** The file comes in pieces of any size: a row cut anywhere is still that row. */
    @Test fun aRowCutAnywhereIsStillThatRow() {
        val json = """{"count":2,"version":"v9","trees":[{"id":"a","story":"a } ] { \\\" tricky \\\\"},{"id":"b","n":{"x":[1,{"y":2}]}}],"after":[{"id":"no"}]}"""
        val whole = RowScanner.scan(StringReader(json), "trees")
        assertEquals(2, whole.rows.size)
        for (piece in 1..json.length) {
            val slow = object : java.io.Reader() {
                val r = StringReader(json)
                override fun read(b: CharArray, off: Int, len: Int) = r.read(b, off, minOf(len, piece))
                override fun close() = r.close()
            }
            val got = RowScanner.scan(slow, "trees")
            assertEquals("pieces of $piece", whole.rows, got.rows)
            assertEquals("v9", got.version)
        }
    }

    /** Feedback 2557: the text of the whole catalogue was held at once, and the phone froze. */
    @Test fun rowsAreHandedOnWhileTheFileIsStillComing() {
        var handed = 0
        var given = 0
        val endless = object : java.io.Reader() {
            var head = "{\"version\":\"v\",\"trees\":["
            override fun read(b: CharArray, off: Int, len: Int): Int {
                assertTrue("$given rows read, $handed handed on", given - handed < 2_000)
                if (given >= 20_000) return -1
                val s = head + "{\"id\":\"x\"},"
                head = ""
                s.toCharArray(b, off)
                given++
                return s.length
            }
            override fun close() {}
        }
        RowScanner.scan(endless, "trees") { handed++ }
        assertEquals(20_000, handed)
    }

    @Test fun theSameVersionIsNotFetchedAgainWithinTheHour() {
        val hour = 60 * 60 * 1000L
        assertTrue(CatalogueStore.fetchedLately("b", "b", 1_000, 1_000 + hour - 1))
        assertFalse("after an hour it is asked again", CatalogueStore.fetchedLately("b", "b", 1_000, 1_000 + hour))
        assertFalse("a newer version is always fetched", CatalogueStore.fetchedLately("c", "b", 1_000, 1_001))
        assertFalse("a clock set back does not stop it", CatalogueStore.fetchedLately("b", "b", 5_000, 1_000))
    }

    @Test fun theBundledCatalogueReadsRowByRowAsItDoesWhole() {
        val f = File("../../ios/AncientTrees/AncientTrees/Data/trees.json")
        if (!f.exists()) return
        val streamed = f.bufferedReader().use { FeedParser.trees(it) }
        val whole = org.json.JSONObject(f.readText())
        assertEquals(whole.getString("version"), streamed.version)
        assertEquals(whole.getJSONArray("trees").length(), streamed.rows.size)
        assertEquals(0, streamed.skipped)
        assertEquals(whole.getJSONArray("trees").getJSONObject(0).getString("id"), streamed.rows[0].id)
    }
}
