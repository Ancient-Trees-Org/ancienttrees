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
        if (latin != null && startsAWord(latin, q)) return SpeciesHit.Latin
        other.firstOrNull { startsAWord(it, q) }?.let { return SpeciesHit.Other(it) }
        if (nearlyStartsAWord(common, q)) return SpeciesHit.Nearly
        if (latin != null && nearlyStartsAWord(latin, q)) return SpeciesHit.Nearly
        other.firstOrNull { nearlyStartsAWord(it, q) }?.let { return SpeciesHit.Other(it) }
        return null
    }
}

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
