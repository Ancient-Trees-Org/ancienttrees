package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

/** Age, girth and height as Suggest an edit and the Add spot send them (2026-12-18), as the iPhone's EditTreeTests. */
class AddFactsTest {
    private fun tree(age: String? = null, girthCm: Int? = null, heightCm: Int? = null) = app.ancienttrees.feed.Tree(
        id = "tor_001", name = "x", species = "", age = age, ageShort = null, lat = 1.0, lng = 2.0, city = "Tortworth",
        citySlug = "tortworth", country = "UK", neighbourhood = "", access = "", paidEntry = false, transport = "", story = "",
        storyLatin = emptyList(), howToRecognise = "", url = "", precision = app.ancienttrees.feed.Precision.CONFIRMED,
        photo = null, saves = 0, mini = false, girthCm = girthCm, heightCm = heightCm,
    )

    @Test fun onlyWhatChangedIsSentHeightInMetres() {
        val t = tree("275 years", 390, 2550)
        assertEquals(emptyList<String>(), measureLines(t, "275 years", "3.9", "25.5"))
        assertEquals(listOf("age: 275 years -> about 300", "girth_cm: 390 -> 400", "height_m: 25.5 -> 21"), measureLines(t, "about 300", "4", "21 m"))
        assertEquals(listOf("height_m: 25.5 -> 21.5"), measureLines(t, "275 years", "3.9", "21,5"))
        assertEquals(listOf("height_m: 25.5 -> 70 ft"), measureLines(t, "275 years", "3.9", "70 ft"))
        assertEquals(listOf("height_m: 25.5 -> (none)"), measureLines(t, "275 years", "3.9", ""))
        assertEquals(listOf("height_m: (none) -> 21"), measureLines(tree(), "", "", "21"))
    }

    @Test fun suggestAnEditCarriesTheHeight() {
        assertEquals(listOf("height_m: (none) -> 21"), suggestLines(tree(), "x", "", "", "", "21", 1.0, 2.0))
    }

    @Test fun onlyTheFirstWordKeepsItsCapitalExceptInGerman() {
        assertEquals(listOf("Age", "girth", "height"), factWords(listOf("Age", "Girth", "Height"), "en"))
        assertEquals(listOf("Alter", "Stammumfang", "Höhe"), factWords(listOf("Alter", "Stammumfang", "Höhe"), "de"))
    }
}
