package app.ancienttrees.ui

import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.Precision
import app.ancienttrees.feed.Tree
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertTrue
import org.junit.Test

/** The search opens without building its index (Hidde, build 13, 2026-12-09: Discover's search "clunky en langzaam"). */
class SearchIndexTest {

    private fun tree(id: String, i: Int) = Tree(
        id = id, name = "Old oak number $i", species = "Pedunculate Oak (Quercus robur)", age = null, ageShort = null,
        ageMin = null, lat = 52.0 + i * 0.001, lng = 4.0, city = "City ${i % 200}", citySlug = "city-${i % 200}",
        country = "Netherlands", neighbourhood = "", access = "", paidEntry = false, transport = "", story = "s",
        storyLatin = emptyList(), howToRecognise = "", url = "/x/$id", precision = Precision.APPROXIMATE,
        photo = null, saves = 0, mini = false, bestMonths = emptyList(), seasonKey = null,
    )

    @Test fun everyOpenOfTheSearchUsesTheIndexBuiltBefore() {
        val c = Catalogue("v", (0 until 6000).map { tree("t$it", it) }, emptyList(), emptyList(), null)
        runBlocking { warmSearch(c) }
        assertTrue(searchIndexIsShared(c))
    }

    @Test fun aNewCatalogueGetsItsOwnIndex() {
        val a = Catalogue("a", listOf(tree("a1", 1)), emptyList(), emptyList(), null)
        val b = Catalogue("b", listOf(tree("b1", 2)), emptyList(), emptyList(), null)
        assertTrue(searchIndexIsShared(a))
        assertTrue(searchIndexIsShared(b))
    }
}
