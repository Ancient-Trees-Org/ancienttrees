package app.ancienttrees.feed

import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import kotlin.math.PI
import kotlin.math.abs
import kotlin.math.ln
import kotlin.math.pow
import kotlin.math.tan

/** Which tree opens by itself, and how the map holds it (FirstTreeTests.swift is the iPhone's). */
class FirstTreeTest {
    private fun tree(id: String, lat: Double, lng: Double) = Tree(
        id = id, name = id, species = "Oak (Quercus sp.)", age = null, ageShort = null,
        lat = lat, lng = lng, city = "C", citySlug = "c", country = "N",
        neighbourhood = "", access = "", paidEntry = false, transport = "", story = "s",
        storyLatin = emptyList(), howToRecognise = "", url = "/c/$id", precision = Precision.APPROXIMATE,
        photo = null, saves = 0, mini = false,
    )

    /** data/first-tree-cases.json, the same file the iPhone's test and the website's read. */
    @Test fun picksTheTreeTheOtherTwoPlatformsPick() {
        val o = JSONObject(File("../../data/first-tree-cases.json").readText())
        val rows = o.getJSONObject("trees")
        val ids = rows.keys().asSequence().toList()
        val feed = FirstTree.Feed(o.getDouble("near"), o.getDouble("far"),
            ids.associateWith { FirstTree.Row(rows.getJSONArray(it).getDouble(2), null) }, emptyMap())
        // Any order in, the same tree out.
        val trees = ids.reversed().map { tree(it, rows.getJSONArray(it).getDouble(0), rows.getJSONArray(it).getDouble(1)) }
        val cases = o.getJSONArray("cases")
        assertTrue(cases.length() > 30)
        for (i in 0 until cases.length()) {
            val c = cases.getJSONObject(i)
            val at = c.getJSONArray("at")
            val (got, km) = FirstTree.pick(Here(at.getDouble(0), at.getDouble(1)), feed, trees)!!
            assertEquals("from $at", c.getString("tree"), got.id)
            assertEquals(c.getDouble("km"), km, 0.02)
        }
    }

    @Test fun aTreeWithoutARowNeverOpens() {
        val f = FirstTree.parse("""{"near":3,"far":30,"trees":{},"zones":{}}""")
        assertNull(FirstTree.pick(Here(52.0, 5.0), f, listOf(tree("a_1", 52.0, 5.0))))
    }

    @Test fun aRowReadsWithAndWithoutItsSentence() {
        val f = FirstTree.parse("""{"near":3,"far":30,"trees":{"a":[2.35],"b":[1,"Why."]},"zones":{"Europe/Oslo":"b"}}""")
        assertEquals(FirstTree.Row(2.35, null), f.trees["a"])
        assertEquals("Why.", f.trees["b"]?.why)
        assertEquals("b", f.zones["Europe/Oslo"])
    }

    @Test fun theMapOpensWideEnoughForAFewTrees() {
        val at = Here(52.0, 5.0)
        assertEquals(4000.0, FirstTree.span(at, (1..3).map { tree("a_$it", 52 + it * 0.002, 5.0) }), 0.0)
        val away = (1..3).map { tree("b_$it", 52 + it * 0.1, 5.0) }     // the third at 33 km
        assertTrue(FirstTree.span(at, away) in 66_000.0..90_000.0)
        assertEquals(4000.0, FirstTree.span(at, emptyList()), 0.0)
        assertTrue(FirstTree.span(at, away.take(1)) > 22_000)
    }

    private fun y(lat: Double) = ln(tan(PI / 4 + lat * PI / 360))

    /** You and the tree both stand inside the strip the card leaves free. */
    @Test fun youAndTheTreeFitAboveTheCard() {
        val height = 840.0; val top = 150.0; val bottom = 200.0; val card = 500.0
        for ((you, tree) in listOf(
            Here(51.35, 3.55) to Here(51.04, 3.73), Here(69.65, 18.95) to Here(59.3, 17.8), Here(52.0, 5.0) to Here(52.1, 5.0),
        )) {
            val s = TogetherShot.of(you, tree, 402.0, height, top, bottom, card, 1.0)
            val scale = 512 * 2.0.pow(s.zoom) / (2 * PI)
            val middle = top + (height - top - bottom) / 2
            for (p in listOf(you, tree)) {
                val down = middle + (y(s.lat) - y(p.lat)) * scale
                assertTrue("$p at $down", down in top + 19..height - card - 19)
                assertTrue(abs(p.lng - s.lng) * PI / 180 * scale <= 402 / 2 - 47)
            }
        }
        // Next door the map stays at the streets; a tree alone stands wider.
        assertEquals(13.2, TogetherShot.of(Here(52.0, 5.0), Here(52.0, 5.0001), 402.0, height, top, bottom, card, 1.0).zoom, 0.0)
        // A small phone: the pin (51) clear of the chips above and the "Location off" chip below, 70 apart.
        val low = TogetherShot.of(null, Here(52.0, 5.0), 360.0, 640.0, 126.0, 80.0, 640.0 - 126 - 70, 1.0)
        val at = 126.0 + (640.0 - 126 - 80) / 2 + (y(low.lat) - y(52.0)) * 512 * 2.0.pow(low.zoom) / (2 * PI)
        assertTrue("$at", at in 126 + 25.5..126 + 70 - 25.5)
        assertEquals(11.0, TogetherShot.of(null, Here(52.0, 5.0), 402.0, height, top, bottom, card, 1.0).zoom, 0.0)
    }

    @Test fun distancesAreCountedInBandsOnly() {
        assertEquals(listOf("unknown", "0-3", "3-10", "10-30", "30-100", "100+"),
            listOf(null, 0.4, 5.0, 29.9, 36.0, 1154.0).map { FirstTree.band(it) })
    }
}
