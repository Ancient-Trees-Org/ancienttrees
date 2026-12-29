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

    // A Dutch Play review, 2026-12-14 ("De vertalingen kunnen beter"): "zomereik" found the
    // tree and the row printed "Pedunculate Oak". On a Dutch phone the row prints Zomereik,
    // answers as a name (no "via" line repeating it), and the value kept stays English.
    @Test fun aDutchPhonePrintsAndFindsTheDutchName() {
        val rows = listOf(
            SpeciesNameRow("Pedunculate Oak", "Quercus robur", listOf("Zomereik"), s = mapOf("nl" to "Zomereik", "de" to "Stieleiche")),
            SpeciesNameRow("Sweet Chestnut", "Castanea", g = true, s = mapOf("nl" to "Kastanje")),
            SpeciesNameRow("Sweet Chestnut", "Castanea sativa", s = mapOf("nl" to "Tamme kastanje")),
        )
        try {
            SpeciesShown.load(rows, "nl")
            assertEquals("Zomereik", SpeciesShown.name("Pedunculate Oak"))
            assertEquals("Tamme kastanje", SpeciesShown.name("Sweet Chestnut"))
            assertEquals("London Plane", SpeciesShown.name("London Plane"))
            assertEquals("Zomereik (Quercus robur)", SpeciesShown.species("Pedunculate Oak (Quercus robur)"))
            val hit = SpeciesSearch.hit("Pedunculate Oak", "Quercus robur", listOf("Zomereik"), SpeciesSearch.fold("zomer"))
            assertEquals(SpeciesHit.Name, hit)
            val ranked = rankSpecies(listOf("Pedunculate Oak", "Sessile Oak"), "zomer", { null }, { emptyList() }, { 1 })
            assertEquals(listOf("Pedunculate Oak"), ranked.map { it.first })
            SpeciesShown.load(rows, "en")
            assertEquals("Pedunculate Oak", SpeciesShown.name("Pedunculate Oak"))
        } finally {
            SpeciesShown.load(emptyList(), "en")
        }
    }

    // No name in the language: the Latin, once, as the website prints it (tree-lang.ts;
    // 2026-12-28). A word a reader typed that is no species of ours stays theirs.
    @Test fun withoutANameInTheLanguageTheLatinStands() {
        val rows = listOf(
            SpeciesNameRow("Adriatic Oak", "Quercus dalechampii"),
            SpeciesNameRow("Fig", "Ficus sp.", g = true),
            SpeciesNameRow("Persian Ironwood", "Parrotia persica"),
            SpeciesNameRow("Parrotia persica", "Parrotia persica", s = mapOf("nl" to "Perzisch ijzerhout")),
        )
        try {
            SpeciesShown.load(rows, "nl")
            assertEquals("Quercus dalechampii", SpeciesShown.name("Adriatic Oak"))
            assertEquals("Quercus dalechampii", SpeciesShown.species("Adriatic Oak (Quercus dalechampii)"))
            assertEquals("Ficus", SpeciesShown.species("Fig (Ficus sp.)"))
            assertEquals("Perzisch ijzerhout", SpeciesShown.name("Persian Ironwood"))
            assertEquals("some old tree", SpeciesShown.name("some old tree"))
            SpeciesShown.load(rows, "en")
            assertEquals("Adriatic Oak (Quercus dalechampii)", SpeciesShown.species("Adriatic Oak (Quercus dalechampii)"))
        } finally {
            SpeciesShown.load(emptyList(), "en")
        }
    }

    // A LANGUAGE CHANGED WHILE THE APP RUNS (Hidde's Samsung, 2026-12-17): the per-app
    // Language setting keeps the process and the catalogue, and every species stayed in
    // the language the app had started in, Japanese titles over "European Yew".
    @Test fun theNamesFollowALanguageChangedWhileTheAppRuns() {
        val rows = listOf(SpeciesNameRow("European Yew", "Taxus baccata", s = mapOf("nl" to "Taxus", "ja" to "ヨーロッパイチイ")))
        val was = java.util.Locale.getDefault()
        try {
            SpeciesShown.load(rows)
            java.util.Locale.setDefault(java.util.Locale("nl"))
            assertEquals("Taxus", SpeciesShown.name("European Yew"))
            java.util.Locale.setDefault(java.util.Locale("ja"))
            assertEquals("ヨーロッパイチイ", SpeciesShown.name("European Yew"))
            java.util.Locale.setDefault(java.util.Locale("en"))
            assertEquals("European Yew", SpeciesShown.name("European Yew"))
        } finally {
            java.util.Locale.setDefault(was)
            SpeciesShown.load(emptyList(), "en")
        }
    }

    @Test fun aRememberedFoldIsTheSameFold() {
        assertEquals(SpeciesSearch.fold("Liškiava"), SpeciesSearch.fold("Liškiava"))
        assertEquals("zurich", SpeciesSearch.fold("Zürich"))
    }

    // A Dutch list read "Hollandse iep · 120 years" (2026-12-14).
    @Test fun theCardAgeSpeaksThePhonesLanguage() {
        assertEquals("120 jaar", ageInLanguage("120 years", "nl"))
        assertEquals("~130 Jahre", ageInLanguage("~130 years", "de"))
        assertEquals("1,000年", ageInLanguage("1,000 years", "ja"))
        assertEquals("1,000년", ageInLanguage("1,000 years", "ko"))
        assertEquals("120 years", ageInLanguage("120 years", "en"))
        assertEquals("planted 1880", ageInLanguage("planted 1880", "nl"))
    }

    // Our titles are descriptions, so a Dutch phone reads its own (Hidde, 2026-12-14).
    @Test fun aDutchPhonePrintsOurDutchTitle() {
        val t = Tree(
            id = "baa_001", name = "The Oak of Baarn", titles = mapOf("nl" to "De eik van Baarn"),
            species = "Pedunculate Oak (Quercus robur)", age = null, ageShort = null,
            lat = 52.2, lng = 5.3, city = "Baarn", citySlug = "baarn", country = "Netherlands",
            neighbourhood = "", access = "", paidEntry = false, transport = "", story = "s",
            storyLatin = emptyList(), howToRecognise = "", url = "/baarn/baa_001", precision = Precision.CONFIRMED,
            photo = null, saves = 0, mini = false,
        )
        assertEquals("De eik van Baarn", t.shownName("nl"))
        assertEquals("The Oak of Baarn", t.shownName("en"))
        assertEquals("The Oak of Baarn", t.shownName("de"))
        val row = """{"version":"v1","count":1,"trees":[{"id":"a1","name":"The Oak","titles":{"nl":"De eik"},"species":"Oak","lat":52.1,"lng":5.2,"city":"Baarn","city_slug":"baarn","country":"Netherlands","story":"Old.","url":"/baarn/oak"}]}"""
        assertEquals("De eik", FeedParser.trees(row).rows.single().shownName("nl"))
    }

    // Hidde's walk through the Dutch app, 2026-12-28: the map said Kopenhagen, the
    // photograph Copenhagen. The key stays English, whatever is printed, and a feed
    // from before `names` opens and prints the English one.
    @Test fun aDutchPhonePrintsThePlaceInDutchAndKeepsTheKey() {
        val feed = """{"version":"v1","collections":[],"countries":[],"cities":[
            {"slug":"copenhagen","name":"Copenhagen","aka":["Kopenhagen"],"names":{"nl":"Kopenhagen","ja":"コペンハーゲン"}},
            {"slug":"baarn","name":"Baarn"}]}"""
        val cities = FeedParser.browse(feed).cities
        try {
            PlaceShown.load(cities, "nl")
            assertEquals("Kopenhagen", PlaceShown.name("Copenhagen"))
            assertEquals("Baarn", PlaceShown.name("Baarn"))
            assertEquals("Nowhere we map", PlaceShown.name("Nowhere we map"))
            assertEquals("Denemarken", PlaceShown.country("Denmark"))
            assertEquals("Copenhagen", cities.first().name)
            assertEquals("Kopenhagen, Denemarken", app.ancienttrees.ui.ShareCard.place("Copenhagen", "Denmark"))
            PlaceShown.load(cities, "ja")
            assertEquals("コペンハーゲン", PlaceShown.name("Copenhagen"))
            PlaceShown.load(cities, "fr")
            assertEquals("Copenhagen", PlaceShown.name("Copenhagen"))
            PlaceShown.load(cities, "en")
            assertEquals("Copenhagen, Denmark", app.ancienttrees.ui.ShareCard.place("Copenhagen", "Denmark"))
        } finally {
            PlaceShown.load(emptyList())
        }
    }

    // The feed said "The Old Oak of Old Hall Street" to a French phone while Discover
    // printed its French title (2026-12-29): the server sends a post's English one.
    @Test fun aFeedPostPrintsTheReadersOwnTitle() {
        val row = """{"version":"v1","count":1,"trees":[{"id":"a1","name":"The Oak","titles":{"fr":"Le chêne"},"species":"Oak","lat":52.1,"lng":5.2,"city":"Baarn","city_slug":"baarn","country":"Netherlands","story":"Old.","url":"/baarn/oak"}]}"""
        val oak = FeedParser.trees(row).rows.single()
        assertEquals("Le chêne", postTitle("The Oak", oak, "fr"))
        assertEquals("The Oak", postTitle("The Oak", oak, "ko"))
        assertEquals("The Oak", postTitle("The Oak", oak, "en"))
        assertEquals("The Oak", postTitle("The Oak", null, "fr"))
    }
}
