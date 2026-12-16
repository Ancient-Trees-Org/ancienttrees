package app.ancienttrees.feed

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File

class SnapshotTest {
    @Test fun theWholeCatalogueComesBackTheSame() {
        val f = File("../../ios/AncientTrees/AncientTrees/Data/trees.json")
        if (!f.exists()) return
        val parsed = f.bufferedReader().use { FeedParser.trees(it) }
        // Red the day a field is in the feed, not the day our own data first fills it.
        assertTrue("no tree with a title per language to check", parsed.rows.any { it.titles.isNotEmpty() })
        val bin = File.createTempFile("trees", ".bin")
        Snapshot.write(bin, "k1", parsed.version, parsed.rows)
        val back = Snapshot.read(bin, "k1")!!
        assertEquals(parsed.version, back.first)
        // The first row that differs, not five thousand rows of it.
        parsed.rows.zip(back.second).firstOrNull { (a, b) -> a != b }?.let { (a, b) -> assertEquals(a, b) }
        assertEquals(parsed.rows.size, back.second.size)
        // Another source is no snapshot at all.
        assertNull(Snapshot.read(bin, "k2"))
        bin.delete()
    }
}
