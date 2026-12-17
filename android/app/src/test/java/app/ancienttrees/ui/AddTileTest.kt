package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

class AddTileTest {
    @Test fun only_one_or_two_trees_with_every_country_shown() {
        assertEquals(listOf(false, true, true, false), (0..3).map { showsAddTile(it, null) })
        assertEquals(false, showsAddTile(1, "Denmark"))
    }
}
