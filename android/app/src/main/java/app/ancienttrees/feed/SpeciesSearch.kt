// How a typed word finds a species, the twin of ios Kit/SpeciesSearch.swift: the
// common name first, then the Latin, then any other name it goes by, then a
// near miss of one letter for words of five letters or more.

package app.ancienttrees.feed

import java.text.Normalizer

sealed class SpeciesHit(val rank: Int) : Comparable<SpeciesHit> {
    object Name : SpeciesHit(0)
    object Latin : SpeciesHit(1)
    class Other(val via: String) : SpeciesHit(2)
    object Nearly : SpeciesHit(3)

    override fun compareTo(other: SpeciesHit): Int = rank.compareTo(other.rank)
}

object SpeciesSearch {
    private val MARKS = Regex("\\p{Mn}+")

    // FOLDED ONCE (Hidde on his Samsung, 2026-12-08: "really slow when searching in
    // the map section"). Every keystroke folded every name we hold again (cities,
    // countries and states in eight languages, every species and its other names):
    // tens of thousands of Normalizer passes per frame, and the map search redrew
    // several times per letter. A name is now folded the first time it is seen and
    // remembered; the store is cleared if it ever outgrows the catalogue's names
    // plus what people typed.
    private const val MEMO_MAX = 60_000
    private val foldMemo = java.util.concurrent.ConcurrentHashMap<String, String>()
    private val wordsMemo = java.util.concurrent.ConcurrentHashMap<String, List<String>>()

    private fun <V : Any> remembered(store: java.util.concurrent.ConcurrentHashMap<String, V>, key: String, make: () -> V): V {
        store[key]?.let { return it }
        if (store.size > MEMO_MAX) store.clear()
        val v = make()
        store[key] = v
        return v
    }

    /** Case and accents folded, as Swift's folding(.caseInsensitive, .diacriticInsensitive). */
    fun fold(s: String): String = remembered(foldMemo, s) {
        MARKS.replace(Normalizer.normalize(s, Normalizer.Form.NFD), "").lowercase().trim()
    }

    private fun words(folded: String): List<String> = remembered(wordsMemo, folded) {
        folded.split(' ', '-', '(', '\'').filter { it.isNotEmpty() }
    }

    fun startsAWord(name: String, q: String): Boolean {
        val n = fold(name)
        return n.startsWith(q) || words(n).any { it.startsWith(q) }
    }

    fun nearlyStartsAWord(name: String, q: String): Boolean {
        if (q.length < 5) return false
        return words(fold(name)).any { w ->
            listOf(q.length - 1, q.length, q.length + 1).any { len ->
                len > 0 && len <= w.length && editDistance(q, w.substring(0, len), 1) <= 1
            }
        }
    }

    private fun editDistance(a: String, b: String, limit: Int): Int {
        if (kotlin.math.abs(a.length - b.length) > limit) return limit + 1
        if (a.isEmpty() || b.isEmpty()) return maxOf(a.length, b.length)
        var prev = IntArray(b.length + 1) { it }
        for (i in 1..a.length) {
            val cur = IntArray(b.length + 1)
            cur[0] = i
            for (j in 1..b.length) {
                cur[j] = minOf(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + if (a[i - 1] == b[j - 1]) 0 else 1)
            }
            prev = cur
        }
        return prev[b.length]
    }

    fun hit(common: String, latin: String?, other: List<String>, q: String): SpeciesHit? {
        if (q.isEmpty()) return SpeciesHit.Name
        if (startsAWord(common, q)) return SpeciesHit.Name
        // The name the row prints is a name hit too: "zomereik" on a Dutch phone
        // answers to Zomereik, with no "via" line repeating it.
        val shown = SpeciesShown.name(common)
        if (shown != common && startsAWord(shown, q)) return SpeciesHit.Name
        if (latin != null && startsAWord(latin, q)) return SpeciesHit.Latin
        other.firstOrNull { startsAWord(it, q) }?.let { return SpeciesHit.Other(it) }
        if (nearlyStartsAWord(common, q)) return SpeciesHit.Nearly
        if (latin != null && nearlyStartsAWord(latin, q)) return SpeciesHit.Nearly
        other.firstOrNull { nearlyStartsAWord(it, q) }?.let { return SpeciesHit.Other(it) }
        return null
    }
}

/**
 * The name a screen prints for one of our species, in the app's language: the
 * iPhone's SpeciesShown (Kit/SpeciesSearch.swift), where the reasoning lives.
 * Hidde, 2026-12-14, a Dutch Play review: the story came in Dutch, the species
 * above it said "Pedunculate Oak", and the chooser found "zomereik" and printed
 * the English. DISPLAY ONLY: every key, group, filter and saved value stays our
 * English common name (hard rule 9). No name in the language prints the Latin, right in
 * every language, as the website does (tree-lang.ts speciesMap).
 */
object SpeciesShown {
    @Volatile private var rows: List<SpeciesNameRow> = emptyList()
    /** A test's language; the app always follows [language]. */
    @Volatile private var pinned: String? = null
    @Volatile private var cached: Pair<String, Map<String, String>>? = null

    /** The app's own language (its screens follow the phone, or the per-app Language setting). */
    val language: String get() = java.util.Locale.getDefault().language

    /**
     * Called once per catalogue. The names are picked per language when a screen asks
     * (Hidde's Samsung, 2026-12-17): Android's per-app Language setting keeps the process,
     * so the catalogue is not built again, and the titles turned Japanese while every
     * species stayed in the language the app had started in.
     */
    fun load(rows: List<SpeciesNameRow>, language: String? = null) {
        this.rows = rows
        pinned = language
        cached = null
    }

    /** A species row wins over a genus of the same English name (Castanea is also "Sweet Chestnut"). */
    private fun names(): Map<String, String> {
        val lang = pinned ?: language
        cached?.let { (l, m) -> if (l == lang) return m }
        val out = HashMap<String, String>()
        if (lang != "en") {
            val all = rows
            // A few species are on file twice, once under their Latin; only that row may hold the name.
            val underLatin = all.mapNotNull { r -> r.s[lang]?.let { r.c to it } }.toMap()
            for (genus in listOf(true, false)) for (r in all) if (r.isGenus == genus && r.l.isNotBlank()) {
                val latin = r.l.replace(Regex("\\s+spp?\\.$"), "")
                out[r.c] = underLatin[latin] ?: latin
            }
            for (r in all) if (r.isGenus) r.s[lang]?.let { out[r.c] = it }
            for (r in all) if (!r.isGenus) r.s[lang]?.let { out[r.c] = it }
        }
        cached = lang to out
        return out
    }

    /** Our English common name in, the printed name out. */
    fun name(common: String): String = names()[common] ?: common

    /** "Pedunculate Oak (Quercus robur)" in, "Zomereik (Quercus robur)" out. */
    fun species(value: String): String {
        val open = value.indexOf('(')
        if (open < 0) return name(value)
        val shown = name(value.substring(0, open).trim())
        // The Latin stood in for a missing name: once is enough.
        if (shown == value.substring(open + 1).substringBefore(')').replace(Regex("\\s+spp?\\.$"), "").trim()) return shown
        return shown + " " + value.substring(open)
    }
}

/**
 * A place in the app's language: Copenhagen in, Kopenhagen out on a Dutch phone
 * (Hidde, 2026-12-28, "Ja, bouwen"; Airbnb and AllTrails, CONVENTIONS.md "A place's
 * name in the reader's language"; SpeciesSearch.swift PlaceShown). The feed carries
 * the names on its city facets (browse.json `names`, data/place-names.json). Printed
 * only: the English name stays the key that is grouped by, stored and sent, so a row
 * from the server (a post's place, an ambassador's) is looked up by it too. No name in
 * the language, or a snapshot from before the field, prints the English one.
 */
object PlaceShown {
    @Volatile private var rows: Map<String, Map<String, String>> = emptyMap()
    /** A test's language; the app always follows the phone (SpeciesShown.language). */
    @Volatile private var pinned: String? = null
    private val language: String get() = pinned ?: SpeciesShown.language

    /** Called once per catalogue; the language is read when a screen asks, as for species. */
    fun load(cities: List<Facet>, language: String? = null) {
        rows = cities.filter { it.names.isNotEmpty() }.associate { it.name to it.names }
        pinned = language
    }

    /** Our English place name in, the printed name out. */
    fun name(english: String): String = rows[english]?.get(language)?.takeIf { it.isNotBlank() } ?: english

    /** "Denmark" in, "Denemarken" out: the phone's own list of countries. */
    fun country(english: String): String {
        val lang = language
        if (lang == "en") return english
        val code = app.ancienttrees.ui.PinStart.code(english) ?: return english
        return java.util.Locale("", code).getDisplayCountry(java.util.Locale(lang)).ifEmpty { english }
    }
}

/** The place as a screen prints it (PlaceShown). Never a key: group, store and send `city`. */
val Tree.shownCity: String get() = PlaceShown.name(city)
val Tree.shownCountry: String get() = PlaceShown.country(country)

/** The species as a screen prints it (SpeciesShown). Never a key: group, filter and save by commonName. */
val Tree.shownCommonName: String get() = SpeciesShown.name(commonName)

/** The title in the app's language where we have one ("De eik van Baarn"), else as
 *  written. Never a key: search, share links and sorting by id stay on [Tree.name]. */
val Tree.shownName: String get() = shownName(SpeciesShown.language)

fun Tree.shownName(language: String): String =
    if (language == "en") name else titles[language]?.takeIf { it.isNotBlank() } ?: name

/** A feed post's title: the server sends the English one ([sent]), our catalogue may hold
 *  the reader's own ([known]). A tree newer than the catalogue keeps the sent one. */
fun postTitle(sent: String, known: Tree?, language: String = SpeciesShown.language): String =
    if (language == "en") sent else known?.titles?.get(language)?.takeIf { it.isNotBlank() } ?: sent

/** The card's age in the app's language: the feed's age_short is English ("120 years"), and a
 *  Dutch list read "Hollandse iep · 120 years" (2026-12-14). The website's words (i18n.ts ageYears). */
val Tree.shownAgeShort: String? get() = ageInLanguage(ageShort, SpeciesShown.language)

fun ageInLanguage(short: String?, language: String): String? {
    if (short == null || language == "en" || !short.endsWith(" years")) return short
    val n = short.removeSuffix(" years")
    return when (language) {
        "es" -> "$n años"
        "it" -> "$n anni"
        "nl" -> "$n jaar"
        "de" -> "$n Jahre"
        "pt" -> "$n anos"
        "fr" -> "$n ans"
        "ja" -> "${n}年"
        "ko" -> "${n}년"
        else -> short
    }
}

/** True when we hold this tree's title in the phone's language, even one equal to the English
 *  (a tree's own name, "Old Albert"): then the phone's translator leaves the title alone. */
val Tree.hasShownTitle: Boolean
    get() = SpeciesShown.language != "en" && !titles[SpeciesShown.language].isNullOrBlank()

/**
 * The species among [commons] a query finds, best kind of hit first, then the one
 * with the most trees, then their own order. "oak" put Adriatic and Aleppo Oak
 * (2 and 4 trees) in Top results and left Pedunculate Oak (426) out, because the
 * tie fell to the alphabet (iOS walk 2026-11-25, F9).
 */
fun Catalogue.filterSpecies(commons: List<String>, query: String): List<Pair<String, SpeciesHit>> =
    rankSpecies(commons, query, { scientificName(it) }, { otherNames[it].orEmpty() }, { treesOfSpecies(it).size })

/** [filterSpecies] without a catalogue, for the unit test. */
fun rankSpecies(
    commons: List<String>,
    query: String,
    latin: (String) -> String?,
    other: (String) -> List<String>,
    count: (String) -> Int,
): List<Pair<String, SpeciesHit>> {
    val q = SpeciesSearch.fold(query)
    return commons.mapIndexedNotNull { i, c ->
        SpeciesSearch.hit(c, latin(c), other(c), q)?.let { Triple(i, c, it) }
    }.sortedWith(
        compareBy<Triple<Int, String, SpeciesHit>>({ it.third.rank }, { -count(it.second) }, { it.first }),
    ).map { it.second to it.third }
}

/**
 * Kinds of tree we know by name and do not map yet, matching [query]
 * (Catalogue.unmappedSpecies): the same hit order, a genus first when it ties.
 */
fun Catalogue.unmappedSpecies(query: String, limit: Int = 8): List<Pair<SpeciesNameRow, SpeciesHit>> {
    val q = SpeciesSearch.fold(query)
    if (q.length < 2) return emptyList()
    return directory.mapIndexedNotNull { i, r ->
        // A genus we already map ("Oak (Quercus sp.)") is a row above.
        if (r.isMapped || treesOfSpecies(r.c).isNotEmpty()) return@mapIndexedNotNull null
        SpeciesSearch.hit(r.c, r.l, r.a, q)?.let { Triple(i, r, it) }
    }.sortedWith(
        compareBy<Triple<Int, SpeciesNameRow, SpeciesHit>>({ it.third.rank }, { !it.second.isGenus }, { it.first }),
    ).take(limit).map { it.second to it.third }
}
