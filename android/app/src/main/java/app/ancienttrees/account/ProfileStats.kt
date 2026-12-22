package app.ancienttrees.account

import app.ancienttrees.feed.Tree
import org.json.JSONObject

/**
 * What somebody added, as numbers (Kit/ProfileStats.swift, Hidde 2026-12-22): the
 * row on a profile and the page behind it. The counts are the server's,
 * profile_stats(), which counts only what is live; places, species and the oldest
 * tree are read from the trees' ids and the catalogue.
 */
data class ProfileStats(
    val found: Int,
    val photos: Int,
    /** Hearts other people gave their photographs; null until the server counts them. */
    val hearts: Int?,
    val collected: Int,
    /** Trees they visited or put on the map. No dates, no order. */
    val trees: List<String>,
) {
    /** Nothing to show yet: the profile then has no row of zeros. */
    val isEmpty: Boolean get() = found == 0 && photos == 0 && collected == 0

    data class Place(val name: String, val trees: Int)

    companion object {
        fun parse(body: String): ProfileStats? = runCatching {
            val j = JSONObject(body)
            val t = j.getJSONArray("trees")
            ProfileStats(j.getInt("found"), j.getInt("photos"), if (j.isNull("hearts")) null else j.getInt("hearts"), j.getInt("collected"),
                (0 until t.length()).map { t.getString(it) })
        }.getOrNull()

        /** Every place, most trees first, then A to Z. */
        fun places(trees: List<Tree>): List<Place> =
            trees.groupBy { it.city }.map { Place(it.key, it.value.size) }
                .sortedWith(compareByDescending<Place> { it.trees }.thenBy { it.name })

        fun species(trees: List<Tree>): Int = trees.filter { it.species.isNotEmpty() }.map { it.commonName }.toSet().size

        /** The age the oldest is ranked by: the top of its range, else the bottom. */
        fun years(t: Tree): Int? = t.ageMax ?: t.ageMin
        fun oldest(trees: List<Tree>): Tree? =
            trees.filter { years(it) != null }.sortedBy { it.id }.maxByOrNull { years(it) ?: 0 }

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
