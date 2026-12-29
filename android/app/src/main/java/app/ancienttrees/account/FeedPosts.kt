// THE FEED, FROM THE SERVER ONLY (Hidde, 2026-11-26), the Android twin of ios
// Kit/FeedPosts.swift, read from that source. Every post comes whole from
// public.feed() (supabase/feed.sql): name, place, pin and a picture in the public
// `feed` bucket, so the Feed tab never waits on a deploy. Nothing kept on the device.

package app.ancienttrees.account

import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Photo
import app.ancienttrees.feed.Precision
import app.ancienttrees.feed.Tree
import org.json.JSONArray
import org.json.JSONObject

object FeedPosts {
    data class Post(
        val key: String,
        val kind: String,
        /** Null on a post not checked yet: no tree of ours exists. */
        val treeId: String?,
        val treeName: String,
        val place: String,
        val url: String,
        val latitude: Double?,
        val longitude: Double?,
        val photoUrl: String?,
        val photoW: Int?,
        val photoH: Int?,
        val publishedAt: String,
        val authorName: String?,
        val authorAvatar: String?,
        /** Only to a signed-in caller, only for a public profile. */
        val authorId: String?,
        /**
         * LIVE FIRST, THEN CHECKED (supabase/feed-live.sql, 2026-11-26): false on a post a
         * reader shared that the judge has not looked at yet. The reader's own name, no place,
         * no position (hard rule 10), the share page as link, nothing to save or like. Missing
         * in an older answer means checked. FeedPosts.Post.checked in ios.
         */
        val checked: Boolean = true,
    ) {
        /** A tree somebody added, against a photograph on one of ours; only once checked. */
        val isNewTree: Boolean get() = kind == "tree" && checked

        /**
         * The like on a visitor's photograph, keyed by the post's own key: a sightings uuid, "tip-<n>"
         * (the website's form) or "tree:<id>" (a tree sent by mail). Every checked post carries one
         * (Hidde, 2026-12-14: 51 of 1085 posts had none); FeedPosts.Post.likeId in ios.
         */
        val likeId: String?
            get() = if (checked && key.isNotEmpty()) key.lowercase() else null

        /**
         * The 400 pixel copy for a tile of the grid, a quarter of the bytes (Hidde, 2026-12-29);
         * a post not checked yet has none and keeps its own file. FeedPosts.Post.tilePhoto in ios.
         */
        val tilePhoto: String?
            get() {
                val mark = "/object/public/feed/"
                val u = photoUrl ?: return null
                return if (mark in u && '/' !in u.substringAfter(mark)) u.replace(mark, mark + "s/") else u
            }

        /** The shared sighting behind an unchecked post (its key). */
        val sharedId: String? get() = if (!checked && UUID_RE.matches(key)) key.lowercase() else null
    }

    enum class Filter { EVERYONE, FOLLOWING, NEAR }

    /** Near you is a day out: within 100 km (FeedPosts.nearKm in ios). */
    const val NEAR_KM = 100.0
    const val PAGE_SIZE = 24

    /**
     * Where the grid breaks for People you may know (FeedPosts.evenCut on the iPhone,
     * Hidde 2026-11-26: "hier zit een raar gat"): between four and eight tiles, where
     * the two columns, filled shorter first, end most nearly level.
     */
    fun evenCut(heights: List<Float>, lo: Int = 4, hi: Int = 8): Int {
        if (heights.size <= lo) return heights.size
        val cols = floatArrayOf(0f, 0f)
        var best = minOf(6, heights.size)
        var bestGap = Float.MAX_VALUE
        heights.take(hi).forEachIndexed { i, h ->
            val c = if (cols[1] < cols[0]) 1 else 0
            cols[c] += h
            val n = i + 1
            val gap = kotlin.math.abs(cols[0] - cols[1])
            if (n >= lo && gap < bestGap - 0.5f) { best = n; bestGap = gap }
        }
        return best
    }

    private val UUID_RE = Regex("^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")

    private fun JSONObject.text(k: String): String? = if (isNull(k)) null else (opt(k) as? String)
    private fun JSONObject.num(k: String): Double? = if (isNull(k) || !has(k)) null else optDouble(k).takeIf { !it.isNaN() }

    fun parse(body: String): List<Post>? = runCatching {
        val a = JSONArray(body)
        (0 until a.length()).mapNotNull { i ->
            val o = a.optJSONObject(i) ?: return@mapNotNull null
            Post(
                key = o.text("key") ?: return@mapNotNull null,
                kind = o.text("kind") ?: "photo",
                treeId = o.text("tree_id"),
                treeName = o.text("tree_name").orEmpty(),
                place = o.text("place").orEmpty(),
                url = o.text("url").orEmpty(),
                latitude = o.num("latitude"),
                longitude = o.num("longitude"),
                photoUrl = o.text("photo_url"),
                photoW = o.num("photo_w")?.toInt(),
                photoH = o.num("photo_h")?.toInt(),
                publishedAt = o.text("published_at").orEmpty(),
                authorName = o.text("author_name"),
                authorAvatar = o.text("author_avatar"),
                authorId = o.text("author_id"),
                checked = if (o.has("checked") && !o.isNull("checked")) o.optBoolean("checked", true) else true,
            )
        }
    }.getOrNull()

    /** The posts after [after], newest first, by the server's keyset paging. Null when it did not answer. */
    suspend fun page(after: Post?, token: String?, n: Int = PAGE_SIZE): List<Post>? {
        if (DemoNames.on && DemoNames.pick.isNotEmpty()) return if (after != null) emptyList() else picked(token)
        return fetch(after, token, n)
    }

    /** -demo-pick: the chosen trees' newest posts, in the chosen order (DemoNames.pick). */
    private suspend fun picked(token: String?): List<Post>? {
        val want = DemoNames.pick
        val found = LinkedHashMap<String, Post>()
        var cursor: Post? = null
        for (i in 0 until DemoNames.PICK_PAGES) {
            val list = fetch(cursor, token, 48) ?: break
            list.forEach { p -> p.treeId?.takeIf { it in want && it !in found && p.photoUrl != null }?.let { found[it] = p } }
            if (found.size == want.size || list.size < 48) break
            cursor = list.last()
        }
        return want.mapNotNull { found[it] }.mapIndexed { i, p ->
            p.copy(authorName = DemoNames.feed[i % DemoNames.feed.size], authorAvatar = null, authorId = null)
        }
    }

    private suspend fun fetch(after: Post?, token: String?, n: Int): List<Post>? {
        val body = JSONObject().put("n", n)
        if (after != null) body.put("before_at", after.publishedAt).put("before_key", after.key)
        val r = Supa.send("/rest/v1/rpc/feed", token = token, body = body.toString())
        // A session the server no longer accepts still gets the public feed (FeedPosts.page in ios).
        if ((r.code == 401 || r.code == 403) && token != null) return fetch(after, null, n)
        if (!r.ok) return null
        val rows = parse(r.body) ?: return null
        if (DemoNames.on) return rows.mapIndexed { i, p ->
            p.copy(authorName = DemoNames.feed[i % DemoNames.feed.size], authorAvatar = null, authorId = null)
        }
        return rows
    }

    /** Whose post this is, asked again signed in: the post before it is the cursor that returns exactly it. */
    suspend fun author(post: Post, prev: Post?, token: String?): String? =
        page(prev, token, n = 1)?.firstOrNull { it.key == post.key }?.authorId

    /**
     * The story's first sentence: cut at a full stop followed by a space and a capital or a
     * quote, never after a short abbreviation ("St.", "c."). FeedPosts.firstSentence in ios.
     */
    fun firstSentence(story: String): String {
        val s = story.trim()
        var i = 0
        while (i < s.length) {
            val c = s[i]
            if (c == '.' || c == '!' || c == '?') {
                var j = i + 1
                while (j < s.length && (s[j] == '"' || s[j] == '”' || s[j] == '’')) j++
                if (j >= s.length) return s
                if (s[j] == ' ' && j + 1 < s.length) {
                    val next = s[j + 1]
                    val prevWord = s.substring(0, i).split(' ').lastOrNull().orEmpty()
                    val abbreviation = (prevWord.length <= 2 && prevWord.firstOrNull()?.isUpperCase() == true) ||
                        prevWord in setOf("c", "ca", "St", "Mt", "Dr", "Mr", "Mrs", "approx")
                    if ((next.isUpperCase() || next == '"' || next == '“') && !abbreviation) return s.substring(0, j)
                }
            }
            i++
        }
        return s
    }

    /** Posts read without a session: a named post with no account id (FeedPosts.readSignedOut
     *  in the iOS app, 2026-12-08). Following matched nothing in such a list; it reads it again. */
    fun readSignedOut(posts: List<Post>): Boolean = posts.any { it.authorName != null && it.authorId == null }

    fun passes(p: Post, f: Filter, following: Set<String>, origin: Pair<Double, Double>?): Boolean = when (f) {
        Filter.EVERYONE -> true
        Filter.FOLLOWING -> p.authorId?.lowercase()?.let { it in following } == true
        Filter.NEAR -> {
            val lat = p.latitude
            val lng = p.longitude
            origin != null && lat != null && lng != null && Geo.km(origin.first, origin.second, lat, lng) <= NEAR_KM
        }
    }

    /** A tree the server has and this phone's catalogue does not yet: its page from the post. */
    fun stub(p: Post): Tree {
        val slug = p.url.trim('/').substringBefore('/')
        val photo = p.photoUrl?.let {
            Photo(url = it, license = null, attribution = null, attributionShort = null, thumb = it, hero = it,
                creditRequired = false, creditLine = null, creditUrl = null, frame = null,
                width = p.photoW, height = p.photoH)
        }
        return Tree(
            id = p.treeId ?: "shared:${p.key}", name = p.treeName, species = "", age = null, ageShort = null,
            lat = p.latitude ?: 0.0, lng = p.longitude ?: 0.0, city = p.place, citySlug = slug, country = "",
            neighbourhood = "", access = "", paidEntry = false, transport = "", story = "", storyLatin = emptyList(),
            howToRecognise = "", url = p.url, precision = Precision.APPROXIMATE, photo = photo, saves = 0, mini = false,
        )
    }
}
