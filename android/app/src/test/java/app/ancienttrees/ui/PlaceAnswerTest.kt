package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Every place there is, in the search (2026-12-17): the rules the website's search
 * follows (site/src/lib/search-form.ts placeAnswer), and the iPhone's
 * PlaceAnswerTests.swift, case for case.
 */
class PlaceAnswerTest {
    private fun place(name: String, kind: String = "t", country: String = "United Kingdom", how: String = "exact", zoom: Int = 11) =
        RealPlace(name, country, name.length.toDouble(), 1.0, kind, "England", zoom, how)

    private fun answer(found: List<RealPlace>, species: Boolean = false, km: Double? = 14.0, ours: List<String> = emptyList()) =
        PlaceAnswer.make(found, species, km) { if (it.name in ours) SearchHit.Country(it.name) else null }

    @Test fun aTownWithoutATreeGetsTheCard() {
        val a = answer(listOf(place("Hexham")))
        assertEquals("Hexham", a.card?.name)
        assertEquals("Hexham", a.from?.name)
        assertEquals(1, a.rest.size)
    }

    @Test fun aTownWithATreeNearbyGetsNoCardButItsNearestTree() {
        val a = answer(listOf(place("Totnes")), km = 2.0)
        assertNull(a.card)
        assertEquals("Totnes", a.from?.name)
    }

    @Test fun anAreaAPostcodeOrAGuessIsNeverCalledEmpty() {
        for (p in listOf(place("Wiltshire", "c"), place("SW1A, London", "z", how = "code"), place("Isle of Skye", "n"),
                         place("Ludlow", how = "close"), place("Paris", how = "part"))) {
            val a = answer(listOf(p))
            assertNull(p.name, a.card)
            assertNull(p.name, a.from)
            assertEquals(listOf(p), a.rest)
        }
    }

    @Test fun oursComesFirstAndIsNeverCalledEmpty() {
        val a = answer(listOf(place("Madrid", country = "Colombia"), place("Norwich")), ours = listOf("Norwich"))
        assertEquals(listOf(SearchHit.Country("Norwich")), a.ours)
        assertEquals(listOf("Madrid"), a.rest.map { it.name })
        assertNull(a.card)
    }

    @Test fun aGuessOfOursFurtherDownStaysOut() {
        val a = answer(listOf(place("Jamaica", "k", how = "close"), place("Germany", "k", how = "close")), ours = listOf("Germany"))
        assertTrue(a.ours.isEmpty())
        assertEquals(listOf("Jamaica"), a.rest.map { it.name })
    }

    @Test fun aTreeByThatNameWasMeant() {
        val a = answer((1..6).map { place("Cedar" + "x".repeat(it)) }, species = true)
        assertNull(a.card)
        assertNull(a.from)
        assertEquals(3, a.rest.size)
    }

    @Test fun theRowSaysWhereItLiesAndTheMapLooksWideEnough() {
        assertEquals("England, United Kingdom", place("Hexham").place)
        assertEquals("United Kingdom", place("England").place)
        assertEquals("", place("Malaysia", "k").place)
        assertEquals(EmptyPlace.SPAN_METRES, place("Hexham").span, 0.1)
        assertEquals(EmptyPlace.SPAN_METRES * 4, place("Wiltshire", "c", zoom = 9).span, 0.1)
    }

    // The map's empty card (Hidde, 2026-12-29: "alleen als het obviciously niks heeft").
    @Test fun theMapAsksOnlyWhereThereIsPlainlyNothing() {
        assertTrue(EmptyPlace.asks(27.0, searching = false))
        assertTrue(EmptyPlace.asks(5.0, searching = false))
        assertEquals(false, EmptyPlace.asks(1.2, searching = false))
        assertEquals(false, EmptyPlace.asks(300.0, searching = true))
        assertEquals(false, EmptyPlace.asks(null, searching = false))
    }

    // Santa Rosa from England read "No trees mapped in Santa Rosa yet" until the map landed on two (2026-12-29).
    @Test fun nothingIsCalledEmptyBeforeTheMapHasLanded() {
        val asked = app.ancienttrees.feed.ViewBox(38.35, -122.83, 38.53, -122.60)
        assertTrue(EmptyPlace.onTheWay(asked, asked))
        assertEquals(false, EmptyPlace.onTheWay(asked, app.ancienttrees.feed.ViewBox(38.30, -122.85, 38.55, -122.58)))
        assertEquals(false, EmptyPlace.onTheWay(null, asked))
        assertEquals(false, EmptyPlace.onTheWay(null, null))
    }

    @Test fun theServersRowReads() {
        val got = EmptyPlace.read("""[{"kind":"t","name":"Akron","region":"Ohio","country":"United States","lat":41.08,"lng":-81.51,"zoom":11,"how":"area"}]""")
        assertEquals("Ohio, United States", got.single().place)
        assertEquals("area", got.single().how)
        assertTrue(EmptyPlace.read("<html>").isEmpty())
    }
}
