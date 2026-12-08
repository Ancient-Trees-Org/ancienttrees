package app.ancienttrees.feed

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class SpeciesSearchTest {
    @Test fun accentsAndCaseFold() {
        assertEquals("liskiava", SpeciesSearch.fold(" Liškiava "))
    }

    @Test fun theKindsOfHitInOrder() {
        assertEquals(SpeciesHit.Name, SpeciesSearch.hit("European White Elm", "Ulmus laevis", emptyList(), "elm"))
        assertEquals(SpeciesHit.Latin, SpeciesSearch.hit("European White Elm", "Ulmus laevis", emptyList(), "ulm"))
        val other = SpeciesSearch.hit("European White Elm", "Ulmus laevis", listOf("Orme lisse"), "lis")
        assertTrue(other is SpeciesHit.Other && other.via == "Orme lisse")
        assertEquals(SpeciesHit.Nearly, SpeciesSearch.hit("Sycamore", null, emptyList(), "sycamre"))
        assertNull(SpeciesSearch.hit("Sycamore", null, emptyList(), "oak"))
    }

    // iOS walk 2026-11-25 F9: "oak" left Pedunculate Oak (426 trees) out of Top results.
    @Test fun theSpeciesWithMoreTreesLeadsATie() {
        val counts = mapOf("Adriatic Oak" to 2, "Aleppo Oak" to 4, "Pedunculate Oak" to 426, "Cork Oak" to 30)
        val names = counts.keys.sorted()
        val ranked = rankSpecies(names, "oak", { null }, { emptyList() }, { counts[it] ?: 0 }).map { it.first }
        assertEquals(listOf("Pedunculate Oak", "Cork Oak", "Aleppo Oak", "Adriatic Oak"), ranked)
    }

    // Hidde on his Samsung, 2026-12-08: "really slow when searching in the map section".
    // A letter typed ranks every species with its names in eight languages, and the
    // screen redraws that several times per letter. With every name folded afresh
    // each time, typing "pedunculate" over this many names took seconds; folded
    // once, it is a few milliseconds a letter.
    @Test fun typingIntoTheSearchStaysQuickOverEveryName() {
        val commons = (0 until 900).map { "Spécies Nümber $it Öak" }
        val others = commons.associateWith { c -> (0 until 8).map { l -> "Àutre nom $l de $c" } }
        val typed = "pedunculate oak".let { w -> (2..w.length).map { w.substring(0, it) } }
        rankSpecies(commons, "pe", { "Quércus $it" }, { others[it].orEmpty() }, { 1 })
        val start = System.nanoTime()
        repeat(4) { typed.forEach { q -> rankSpecies(commons, q, { "Quércus $it" }, { others[it].orEmpty() }, { 1 }) } }
        val ms = (System.nanoTime() - start) / 1_000_000
        assertTrue("56 rankings over 9,000 names took $ms ms", ms < 1500)
    }

    @Test fun aRememberedFoldIsTheSameFold() {
        assertEquals(SpeciesSearch.fold("Liškiava"), SpeciesSearch.fold("Liškiava"))
        assertEquals("zurich", SpeciesSearch.fold("Zürich"))
    }
}
