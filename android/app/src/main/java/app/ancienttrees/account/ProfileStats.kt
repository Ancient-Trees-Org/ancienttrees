package app.ancienttrees.account

import app.ancienttrees.feed.Tree
import org.json.JSONObject

/**
 * What somebody added, as numbers (Kit/ProfileStats.swift, Hidde 2026-12-22): the
 * row on a profile and the page behind it. The counts are the server's,
 * profile_stats(), which counts only what is live; countries, species and the oldest
 * tree are read from the trees' ids and the catalogue.
 */
data class ProfileStats(
    val found: Int,
    val photos: Int,
    val collected: Int,
    /** Trees they visited or put on the map. No dates, no order. */
    val trees: List<String>,
    /** The photograph of theirs with the most hearts; null while none has one. */
    val popular: Popular? = null,
    /** The places they look after and since when. */
    val ambassador: List<Looks> = emptyList(),
) {
    data class Popular(val tree: String, val photo: String, val hearts: Int)
    /** [since] is "2026-10-18"; shown as the month and the year. */
    data class Looks(val place: String, val since: String)

    /** Nothing to show yet: the profile then has no row of zeros. */
    val isEmpty: Boolean get() = found == 0 && photos == 0 && collected == 0

    /** Something they collected more than one of: a country or a species. */
    data class Kind(val name: String, val trees: List<Tree>)

    companion object {
        fun parse(body: String): ProfileStats? = runCatching {
            val j = JSONObject(body)
            val t = j.getJSONArray("trees")
            ProfileStats(j.getInt("found"), j.getInt("photos"), j.getInt("collected"),
                (0 until t.length()).map { t.getString(it) },
                j.optJSONObject("popular")?.let { Popular(it.getString("tree"), it.getString("photo"), it.getInt("hearts")) },
                j.optJSONArray("ambassador")?.let { a -> (0 until a.length()).map { i -> a.getJSONObject(i).let { Looks(it.getString("place"), it.getString("since")) } } }.orEmpty())
        }.getOrNull()

        /** Most trees first, then A to Z. A tree without the fact is left out. */
        private fun kinds(trees: List<Tree>, fact: (Tree) -> String): List<Kind> =
            trees.filter { fact(it).isNotEmpty() }.groupBy(fact).map { Kind(it.key, it.value) }
                .sortedWith(compareByDescending<Kind> { it.trees.size }.thenBy { it.name })
        fun countries(trees: List<Tree>): List<Kind> = kinds(trees) { it.country }
        /** "Unknown species" is not a species somebody collected. */
        fun species(trees: List<Tree>): List<Kind> = kinds(trees) { if (it.commonName.startsWith("Unknown") || it.commonName == "Mixed species") "" else it.commonName }
        /**
         * The species still to collect, drawn grey, most common first: ten trees or
         * more on the map, one with a photograph, never a genus alone (ProfileStats.swift missing).
         */
        fun missing(all: List<Tree>, collected: List<Kind>): List<Kind> {
            val have = collected.map { it.name }.toSet()
            return species(all.filter { "(" in it.species && " sp." !in it.species })
                .filter { k -> k.trees.size >= 10 && k.name !in have && k.trees.any { it.photo != null } }
        }

        /** The age the oldest is ranked by: the top of its range, else the bottom. */
        fun years(t: Tree): Int? = t.ageMax ?: t.ageMin
        /** The three oldest, oldest first. */
        fun oldest(trees: List<Tree>): List<Tree> =
            trees.filter { (years(it) ?: 0) > 0 }.sortedWith(compareByDescending<Tree> { years(it) ?: 0 }.thenBy { it.id }).take(3)

        /** The last answer per person, in memory only; asked again after ten minutes or on a refresh. */
        private val last = HashMap<String, Pair<Long, ProfileStats>>()
        fun cached(userId: String): ProfileStats? = last[userId]?.second

        suspend fun load(userId: String, fresh: Boolean, profiles: Profiles, token: suspend () -> String?): ProfileStats? {
            val now = System.currentTimeMillis()
            last[userId]?.let { if (!fresh && now - it.first < 600_000) return it.second }
            val s = profiles.stats(userId, token()) ?: return cached(userId)
            last[userId] = now to s
            return s
        }
    }
}
