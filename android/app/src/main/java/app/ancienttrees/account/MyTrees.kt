// My trees' server half: your own finds (the `sightings` table and the private
// `sightings` bucket), the trees you sent through the website (`submissions`),
// and your own profile row for the header. Ported from ios Kit/Sightings.swift
// (yoursOnly, newestShotByTree, asTree), Kit/SightingSync.swift (merge, remove,
// publish), Kit/Submissions.swift (Submission.mine) and Kit/Profiles.swift (load).
//
// THE ONE DIFFERENCE FROM THE iPHONE, and it is hard rule 11 rather than taste:
// the iPhone keeps your photographs in a file store and syncs it; Android keeps
// nothing a person did on the device (data/cross-device.json), so every list here
// is read from the account when My trees opens and held in memory only. A
// photograph is fetched with your token when a tile draws it and kept in a
// memory cache that dies with the app.

package app.ancienttrees.account

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import app.ancienttrees.feed.Precision
import app.ancienttrees.feed.Tree
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.text.SimpleDateFormat
import java.util.Locale
import java.util.TimeZone

/** Sightings.Sighting: a photograph you took, of one of ours or of a tree only you have. */
data class OwnSighting(
    val id: String,
    /** Our tree, when it is one of ours; null when only you have it. */
    val treeId: String?,
    val name: String,
    val note: String = "",
    val species: String? = null,
    val age: String? = null,
    val girthCm: Int? = null,
    val lat: Double,
    val lng: Double,
    /** taken_at, in milliseconds. */
    val date: Long,
    /** created_at, when it reached the account: My trees shows newest upload first (Sightings.addedAt, 2026-11-26). */
    val addedAt: Long? = null,
    /** The path in the private bucket, or null with no photograph. */
    val photo: String? = null,
    /** mine, sent, checking, published, declined. */
    val status: String = "mine",
    val extras: List<String> = emptyList(),
    /** extra_photo_months: the month of each of [extras], null where unknown. */
    val extraMonths: List<Int?> = emptyList(),
    val sign: String? = null,
    /** "It is one of these": belongs to no tree yet, so not one of your own finds. */
    val unsure: Boolean = false,
    /** -mine-demo only: which drawn stand-in to show instead of a download. */
    val demo: Int? = null,
) {
    val published: Boolean get() = status == "published"

    /**
     * Sightings.awaitsLook: a tree only you have, not yet looked at, shows
     * "Pending" to its owner (Hidde, 2026-12-14). Once the reader judge has
     * looked (checking, declined) it is simply yours again.
     */
    val awaitsLook: Boolean get() = treeId == null && !unsure && (status == "mine" || status == "sent")

    /** Sightings.onlyYours: looked at, not on the map; said on its own page only (Hidde, 2026-12-14). */
    val onlyYours: Boolean get() = treeId == null && !unsure && (status == "checking" || status == "declined")

    /** Sightings.asTree: the same page as ours with your fields in it. */
    fun asTree(): Tree = Tree(
        id = "mine-$id",
        name = oneLine(name),
        species = species.orEmpty(),
        age = age,
        ageShort = null,
        lat = lat,
        lng = lng,
        city = "",
        citySlug = "",
        country = "",
        neighbourhood = "",
        access = "",
        // Your own tree never stands behind a ticket: you were there.
        paidEntry = false,
        transport = "",
        story = note,
        storyLatin = emptyList(),
        howToRecognise = "",
        url = "",
        // You photographed it where you stood.
        precision = Precision.CONFIRMED,
        photo = null,
        saves = 0,
        mini = false,
        girthCm = girthCm,
    )

    companion object {
        /**
         * Sightings.pending (Edit tree, 2026-11-30): your row differs from what we last took
         * in from it (the feed's `seen`), so the page says "Your changes are pending".
         */
        fun pending(s: OwnSighting, seen: app.ancienttrees.feed.Tree.Seen?): Boolean {
            if (seen == null) return false
            fun same(a: String?, b: String?) = (a ?: "").trim() == (b ?: "").trim()
            fun near(a: Double, b: Double?) = b == null || kotlin.math.abs(a - b) <= 0.00005
            return !same(s.name, seen.name) || !same(s.species, seen.species) || !same(s.age, seen.age) ||
                (s.girthCm ?: 0) != (seen.girthCm ?: 0) || !near(s.lat, seen.lat) || !near(s.lng, seen.lng)
        }

        /** Sightings.oneLine: a name that arrived on two lines reads as one. */
        fun oneLine(raw: String): String =
            raw.split('\n', '\r', '\t').map { it.trim() }.filter { it.isNotEmpty() }.joinToString(" ")
    }
}

/** Submission.Sent: a tree you sent through the website's form, one per tree. */
data class SentTip(
    val id: Int,
    val tree: String,
    val city: String,
    val outcome: String?,
    val sentAt: Long?,
    val times: Int = 1,
) {
    val title: String get() = tree.ifEmpty { city }
}

/** Your own profile row and the counts beside it (Profiles.load, for "me" only). */
data class MyProfile(
    val displayName: String?,
    val avatarUrl: String?,
    val country: String?,
    val followers: Int,
    val following: Int,
    /** The places you are an ambassador of: (slug, name). */
    val places: List<Pair<String, String>>,
)

class MyTrees(private val account: Account) {
    /** Every sighting the account holds, newest first. */
    var all by mutableStateOf<List<OwnSighting>>(emptyList())
        private set
    var sent by mutableStateOf<List<SentTip>>(emptyList())
        private set
    /** Our trees you added that we took into the map: Approved on your grid (2026-11-12). */
    var approved by mutableStateOf<Set<String>>(emptySet())
        private set
    var profile by mutableStateOf<MyProfile?>(null)
        private set
    /** Bumped on every change, so a page holding a copy reads the new one. */
    var version by mutableIntStateOf(0)
        private set

    /** The ids of the catalogue on this phone, null until it is read (MainActivity keeps it). */
    var mapped by mutableStateOf<Set<String>?>(null)

    /** Sightings.yoursOnly: only the ones nobody else has, newest first. */
    val yoursOnly: List<OwnSighting> get() = yoursOnly(all, mapped)

    /** Sightings.newestShotByTree: your newest photograph of each of our trees. */
    val newestShotByTree: Map<String, OwnSighting>
        get() {
            val out = LinkedHashMap<String, OwnSighting>()
            for (s in all) {
                val id = s.treeId ?: continue
                if ((s.photo != null || s.demo != null) && id !in out) out[id] = s
            }
            return out
        }

    fun byId(id: String): OwnSighting? = all.firstOrNull { it.id.equals(id, ignoreCase = true) }

    /** The last read did not arrive: "No trees yet" would be a guess. */
    var missed by mutableStateOf(false)
        private set

    private var loadedFor: String? = null
    private var loadedAt = 0L

    /**
     * What the account holds, read again for another account, after ten minutes,
     * or when asked to (Collect.swift's once-per-account load, 2026-11-04).
     */
    suspend fun load(force: Boolean = false) {
        // The stand-in account (-signed-in) asks the server nothing, as its saves do.
        if (demoSeeded || account.standIn) return
        val s = account.fresh() ?: run { forget(); return }
        if (!force && loadedFor == s.userId && System.currentTimeMillis() - loadedAt < 600_000) return
        val rows = Supa.rowsOrNull("/rest/v1/sightings?select=*", s.accessToken)
        val yours = mine(s.accessToken)
        val taken = Supa.rowsOrNull("/rest/v1/sightings?select=tree_id&added=is.true&status=eq.published&tree_id=not.is.null", s.accessToken)
            ?.mapNotNull { it.str("tree_id") }?.toSet()
        // -mine-demo seeded while the server was asked: the demo stays (a slow CI
        // catalogue let this answer land on top of it, and own-tree opened nothing).
        if (demoSeeded) return
        // A READ THAT DID NOT ARRIVE CHANGES NOTHING: what was on the screen stays, and
        // the next look asks again instead of waiting ten minutes.
        missed = rows == null || yours == null
        if (yours != null) sent = yours
        if (taken != null) approved = taken
        if (rows != null) all = rows.mapNotNull(::parse).sortedByDescending { it.date }
        version++
        if (missed) return
        // Your name, face, flag and counts come from account/Profiles.kt (MainActivity loads it).
        loadedFor = s.userId
        loadedAt = System.currentTimeMillis()
    }

    /** Signed out: what this phone showed goes with the account. */
    fun forget() {
        if (demoSeeded) return
        all = emptyList()
        sent = emptyList()
        approved = emptySet()
        profile = null
        loadedFor = null
        missed = false
        version++
    }

    // MARK: - changing your own tree (TreeDetail's editor and menu)

    /** One field of your tree, changed here at once and on the server; back if it says no. */
    suspend fun update(
        id: String,
        name: String? = null,
        species: String? = null,
        age: String? = null,
        girthCm: Int? = null,
        note: String? = null,
        /** Moved by its owner on the map (PlacePin, ESC-2026-11-28): both or neither. */
        at: Pair<Double, Double>? = null,
    ): Boolean {
        val was = byId(id) ?: return false
        val now = was.copy(
            lat = at?.first ?: was.lat,
            lng = at?.second ?: was.lng,
            name = name ?: was.name,
            species = species ?: was.species,
            age = age ?: was.age,
            // 0 clears it, as Sightings.update(girthCm: 0) does.
            girthCm = if (girthCm == null) was.girthCm else girthCm.takeIf { it > 0 },
            note = note ?: was.note,
        )
        replace(now)
        if (demoSeeded) return true
        val s = account.fresh() ?: run { replace(was); return false }
        val body = JSONObject().put("updated_at", Collector.iso())
        if (name != null) body.put("name", name)
        if (species != null) body.put("species", species)
        if (age != null) body.put("age", age)
        if (girthCm != null) body.put("girth_cm", if (girthCm > 0) girthCm else JSONObject.NULL)
        if (note != null) body.put("note", note)
        if (at != null) body.put("lat", at.first).put("lng", at.second)
        suspend fun patch() = Supa.send(
            "/rest/v1/sightings?user_id=eq.${s.userId}&id=eq.${enc(was.id)}",
            method = "PATCH",
            token = s.accessToken,
            body = body.toString(),
            prefer = "return=minimal",
        ).ok
        // Words longer than the table takes: cut to size rather than refused (Collector.fit).
        val ok = patch() || (Collector.fit(body) && patch())
        if (!ok) replace(was)
        return ok
    }

    /**
     * Sightings.fold: a tree you added that turns out to be one of ours becomes your
     * photograph of that tree. Nothing is deleted: the row keeps its id, photographs,
     * note and date, and only gains the tree it belongs to and that tree's name.
     */
    suspend fun fold(id: String, treeId: String, name: String): Boolean {
        val was = byId(id) ?: return false
        replace(was.copy(treeId = treeId, name = name))
        if (demoSeeded) return true
        val s = account.fresh() ?: run { replace(was); return false }
        val body = JSONObject().put("updated_at", Collector.iso()).put("tree_id", treeId).put("name", name)
        val ok = Supa.send(
            "/rest/v1/sightings?user_id=eq.${s.userId}&id=eq.${enc(was.id)}",
            method = "PATCH",
            token = s.accessToken,
            body = body.toString(),
            prefer = "return=minimal",
        ).ok
        if (!ok) replace(was)
        return ok
    }

    /** Told when a tree of yours is removed, so the same photograph may be added again (PhotoSends). */
    var onRemoved: (String) -> Unit = {}

    /** SightingSync.remove: the public copy first, the one anybody with the address can open
     *  (2026-12-23), then the private files, then the row. */
    suspend fun remove(id: String): Boolean {
        val was = byId(id) ?: return false
        all = all.filterNot { it.id == was.id }
        version++
        if (demoSeeded) return true
        val s = account.fresh() ?: run { all = (all + was).sortedByDescending { it.date }; return false }
        // The shared copy lives at the private photo's own path (Collector.send uploads
        // both there); rebuilt from the row id it was lowercase against an uppercase file.
        was.photo?.let { deleteObject("shared-sightings", it, s.accessToken) }
        val files = listOfNotNull(was.photo, was.sign) + was.extras
        for (f in files) deleteObject("sightings", f, s.accessToken)
        was.photo?.let { LargePhotos.deleteAll(it, s.accessToken) }
        val ok = Supa.delete("/rest/v1/sightings?id=eq.${enc(was.id)}", s.accessToken)
        if (!ok) {
            all = (all + was).sortedByDescending { it.date }
            version++
        } else onRemoved(was.id)
        return ok
    }

    /**
     * SightingSync.publish: the unlisted page anybody with the link can open, made
     * only when Share is tapped. The photograph is already in the shared bucket
     * (Collector.send puts it there), so this flips the row and returns the link.
     */
    suspend fun publish(id: String): String? {
        val was = byId(id) ?: return null
        if (!demoSeeded) {
            val s = account.fresh() ?: return null
            val ok = Supa.send(
                "/rest/v1/sightings?user_id=eq.${s.userId}&id=eq.${enc(was.id)}",
                method = "PATCH",
                token = s.accessToken,
                body = JSONObject().put("shared", true).toString(),
                prefer = "return=minimal",
            ).ok
            if (!ok) return null
        }
        return shareUrl(was.id)
    }

    /**
     * A further photograph on your own tree (morePhotosRow): to the private bucket
     * beside the first, then the row's extra_photos, as SightingSync.push sends it.
     */
    suspend fun addExtra(id: String, jpeg: ByteArray, month: Int? = null): Boolean {
        val was = byId(id) ?: return false
        if (was.extras.size >= MAX_EXTRAS || demoSeeded) return false
        val s = account.fresh() ?: return false
        val path = Collector.freeExtraPath(s.userId, was.id, was.extras)
        val up = upload(path, jpeg, s.accessToken)
        if (!up) return false
        LargePhotos.landed(jpeg, path)
        app.ancienttrees.ui.OwnPhotoMemory.forget(path)
        val extras = was.extras + path
        // The month of each, in step with the files (2026-11-20, Sightings.addExtra).
        val months = was.extras.indices.map { was.extraMonths.getOrNull(it) } + month
        suspend fun patch(withMonths: Boolean) = Supa.send(
            "/rest/v1/sightings?user_id=eq.${s.userId}&id=eq.${enc(was.id)}",
            method = "PATCH",
            token = s.accessToken,
            body = JSONObject().put("extra_photos", JSONArray(extras)).put("updated_at", Collector.iso()).apply {
                if (withMonths) put("extra_photo_months", JSONArray(months.map { it ?: JSONObject.NULL }))
            }.toString(),
            prefer = "return=minimal",
        ).ok
        // Without the months until supabase/sighting-photo-dates.sql is pasted.
        val hasMonth = months.any { it != null }
        val ok = (hasMonth && patch(true)) || patch(false)
        if (ok) replace(was.copy(extras = extras, extraMonths = months))
        return ok
    }

    /**
     * Sightings.setMonth (Edit tree, 2026-11-30): the month a photograph of your own tree
     * was taken. [extra] null is the lead photograph (its taken_at, the year kept),
     * otherwise the n-th further one (extra_photo_months).
     */
    suspend fun setMonth(id: String, extra: Int?, month: Int): Boolean {
        val was = byId(id) ?: return false
        if (month !in 1..12) return false
        val now = if (extra == null) {
            val c = java.util.Calendar.getInstance().apply { timeInMillis = was.date }
            c.set(java.util.Calendar.DAY_OF_MONTH, minOf(c.get(java.util.Calendar.DAY_OF_MONTH), 28))
            c.set(java.util.Calendar.MONTH, month - 1)
            was.copy(date = c.timeInMillis)
        } else {
            if (extra !in was.extras.indices) return false
            val months = was.extras.indices.map { was.extraMonths.getOrNull(it) }.toMutableList()
            months[extra] = month
            was.copy(extraMonths = months)
        }
        replace(now)
        if (demoSeeded) return true
        val s = account.fresh() ?: run { replace(was); return false }
        val body = JSONObject().put("updated_at", Collector.iso())
        if (extra == null) {
            val f = java.text.SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss'Z'", Locale.US).apply { timeZone = TimeZone.getTimeZone("UTC") }
            body.put("taken_at", f.format(java.util.Date(now.date))).put("taken_basis", "photo")
        } else {
            body.put("extra_photo_months", JSONArray(now.extraMonths.map { it ?: JSONObject.NULL }))
        }
        val ok = Supa.send(
            "/rest/v1/sightings?user_id=eq.${s.userId}&id=eq.${enc(was.id)}",
            method = "PATCH", token = s.accessToken, body = body.toString(), prefer = "return=minimal",
        ).ok
        if (!ok) replace(was)
        return ok
    }

    /** Sightings.removeExtra: a further photograph off your own tree; the lead goes only with the tree. */
    suspend fun removeExtra(id: String, n: Int): Boolean {
        val was = byId(id) ?: return false
        if (n !in was.extras.indices) return false
        val extras = was.extras.filterIndexed { i, _ -> i != n }
        val months = was.extras.indices.map { was.extraMonths.getOrNull(it) }.filterIndexed { i, _ -> i != n }
        replace(was.copy(extras = extras, extraMonths = months))
        if (demoSeeded) return true
        val s = account.fresh() ?: run { replace(was); return false }
        val ok = Supa.send(
            "/rest/v1/sightings?user_id=eq.${s.userId}&id=eq.${enc(was.id)}",
            method = "PATCH", token = s.accessToken,
            body = JSONObject().put("extra_photos", JSONArray(extras))
                .put("extra_photo_months", JSONArray(months.map { it ?: JSONObject.NULL }))
                .put("updated_at", Collector.iso()).toString(),
            prefer = "return=minimal",
        ).ok
        if (ok) {
            deleteObject("sightings", was.extras[n], s.accessToken)
            was.photo?.let { LargePhotos.deleteExtras(it, s.accessToken) }
        } else replace(was)
        return ok
    }

    private fun replace(s: OwnSighting) {
        all = all.map { if (it.id == s.id) s else it }
        version++
    }

    // MARK: - -mine-demo

    private var demoSeeded = false

    /**
     * Sightings.seedDemo: two of your own trees with a drawn photograph each,
     * behind -mine-demo, at the fixed ids -open=mine: addresses. Debug builds
     * only (LaunchArgs reads nothing from a release build); nothing is sent.
     */
    /** -approved=<id,id>: Approved on the demo grid, for the sweep (Collect.swift's argument). */
    fun demoApproved(ids: Set<String>) { approved = ids }

    fun seedDemo(lat: Double, lng: Double, name: String? = "test", status: String = "mine", of: String? = null, here: Boolean = false) {
        if (demoSeeded) return
        demoSeeded = true
        val now = System.currentTimeMillis()
        all = DEMO_IDS.mapIndexed { i, id ->
            OwnSighting(
                id = id,
                treeId = null,
                name = listOf("The oak on my street", "The lime by the water")[i],
                lat = lat + 0.004 * (if (here) i else i + 1),
                lng = lng + 0.006 * (if (here) i else i + 1),
                date = now + i,
                demo = i,
                status = if (i == 0) status else "mine",
            )
        } + (0 until if (of == null) 0 else 2).map { i ->
            // On its page already, so "Share your photo" shows.
            OwnSighting(
                id = "00000000-0000-0000-0000-0000000000b$i", treeId = of, name = "Demo", lat = lat, lng = lng,
                date = now - 86_400_000L * i, photo = "demo/$i.jpg", demo = i, status = "published",
            )
        }
        profile = MyProfile(name, null, null, 0, 0, emptyList())
        version++
    }

    /**
     * A saved draft under -signed-in's stand-in (Account.useStandIn): kept in
     * memory as the iPhone's Sightings.commit keeps it, so the page turns into
     * your tree and the walk sees the confirmation. Nothing is sent.
     */
    fun keepStandIn(d: Collector.Draft) {
        if (!account.standIn) return
        demoSeeded = true
        all = listOf(OwnSighting(id = d.id, treeId = null, name = d.name, lat = d.lat, lng = d.lng, date = System.currentTimeMillis(),
            note = d.note, species = d.species, age = d.age, girthCm = d.girthCm,
            photo = if ((d.jpeg?.size ?: 0) > 1) "demo/${d.id}.jpg" else null)) + all
        version++
    }

    // MARK: - reading

    private fun parse(o: JSONObject): OwnSighting? {
        val id = o.optString("id").ifEmpty { return null }
        if (!o.has("lat") || !o.has("lng") || o.isNull("lat") || o.isNull("lng")) return null
        val unsure = o.optJSONArray("unsure_of")?.length()?.let { it > 0 } ?: false
        return OwnSighting(
            id = id,
            treeId = o.str("tree_id"),
            name = o.str("name") ?: Unnamed.photographed,
            note = o.str("note").orEmpty(),
            species = o.str("species"),
            age = o.str("age"),
            girthCm = if (o.isNull("girth_cm")) null else o.optInt("girth_cm", 0).takeIf { it > 0 },
            lat = o.optDouble("lat"),
            lng = o.optDouble("lng"),
            date = stamp(o.str("taken_at")) ?: 0L,
            addedAt = stamp(o.str("created_at")),
            photo = o.str("photo"),
            status = o.str("status") ?: "mine",
            extras = o.optJSONArray("extra_photos")?.let { a -> (0 until a.length()).mapNotNull { a.optString(it).ifEmpty { null } } }.orEmpty(),
            extraMonths = o.optJSONArray("extra_photo_months")?.let { a ->
                (0 until a.length()).map { if (a.isNull(it)) null else a.optInt(it).takeIf { m -> m in 1..12 } }
            }.orEmpty(),
            sign = o.str("sign_photo"),
            unsure = unsure,
        )
    }

    /**
     * Submission.mine: yours, newest first, one per tree. Not the rows this app
     * writes beside a sighting of its own (page "app..."): the sighting is that tree.
     */
    private suspend fun mine(token: String): List<SentTip>? {
        val rows = Supa.rowsOrNull(
            "/rest/v1/submissions?select=id,kind,city,tree,outcome,created_at,page&kind=in.(tree,city)&order=created_at.desc",
            token,
        ) ?: return null
        val order = ArrayList<String>()
        val byKey = HashMap<String, SentTip>()
        for (r in rows) {
            if (r.str("page").orEmpty().startsWith("app")) continue
            val tree = r.str("tree").orEmpty()
            val city = r.str("city").orEmpty()
            val key = (tree + "|" + city).lowercase().filter { it.isLetterOrDigit() || it == '|' }
            val outcome = r.str("outcome")
            val have = byKey[key]
            if (have != null) {
                byKey[key] = have.copy(times = have.times + 1, outcome = have.outcome ?: outcome)
                continue
            }
            order.add(key)
            byKey[key] = SentTip(r.optInt("id", 0), tree, city, outcome, stamp(r.str("created_at")))
        }
        return order.mapNotNull { byKey[it] }
    }


    private suspend fun deleteObject(bucket: String, path: String, token: String) {
        Supa.send("/storage/v1/object/$bucket/$path", method = "DELETE", token = token)
    }

    private suspend fun upload(path: String, jpeg: ByteArray, token: String): Boolean = withContext(Dispatchers.IO) {
        runCatching {
            val c = URL("${Supa.URL_BASE}/storage/v1/object/sightings/$path").openConnection() as HttpURLConnection
            c.requestMethod = "POST"
            c.connectTimeout = 20_000
            c.readTimeout = 60_000
            c.doOutput = true
            c.setRequestProperty("apikey", Supa.KEY)
            c.setRequestProperty("Authorization", "Bearer $token")
            c.setRequestProperty("Content-Type", "image/jpeg")
            c.setRequestProperty("x-upsert", "true")
            try {
                c.outputStream.use { it.write(jpeg) }
                c.responseCode in 200..299
            } finally {
                c.disconnect()
            }
        }.getOrDefault(false)
    }

    /** -mine-of's photograph: a drawn one, so "Share your photo" has a picture to send. */
    private fun demoBytes(): ByteArray {
        val b = android.graphics.Bitmap.createBitmap(1200, 1600, android.graphics.Bitmap.Config.ARGB_8888)
        val c = android.graphics.Canvas(b)
        c.drawColor(android.graphics.Color.rgb(184, 212, 230))
        c.drawOval(120f, 160f, 1080f, 1280f, android.graphics.Paint().apply { color = android.graphics.Color.rgb(74, 107, 51) })
        return java.io.ByteArrayOutputStream().also { b.compress(android.graphics.Bitmap.CompressFormat.JPEG, 90, it) }.toByteArray()
    }

    /** The photograph's bytes, from the private bucket with your token. */
    suspend fun photoBytes(path: String): ByteArray? {
        if (path.startsWith("demo/")) return withContext(Dispatchers.Default) { demoBytes() }
        val s = account.fresh() ?: return null
        return withContext(Dispatchers.IO) {
            runCatching {
                val c = URL("${Supa.URL_BASE}/storage/v1/object/sightings/$path").openConnection() as HttpURLConnection
                c.connectTimeout = 20_000
                c.readTimeout = 30_000
                c.setRequestProperty("apikey", Supa.KEY)
                c.setRequestProperty("Authorization", "Bearer ${s.accessToken}")
                try {
                    if (c.responseCode !in 200..299) null else c.inputStream.use { it.readBytes() }
                } finally {
                    c.disconnect()
                }
            }.getOrNull()
        }
    }

    companion object {
        val MAX_EXTRAS: Int get() = Collector.MAX_EXTRAS

        /**
         * A tree we took into the map stays yours until this phone has ours
         * (2026-12-15): publishing files it under our tree's id at once, and our
         * tree reaches the phone with a later catalogue. In between it was on
         * neither list, and a reader in Perth wrote "it seems to have disappeared".
         */
        internal fun yoursOnly(all: List<OwnSighting>, mapped: Set<String>?): List<OwnSighting> =
            all.filter { !it.unsure && (it.treeId == null || (it.published && mapped != null && it.treeId !in mapped)) }

        val DEMO_IDS = listOf("00000000-0000-0000-0000-0000000000A1", "00000000-0000-0000-0000-0000000000A2")

        /** SightingSync.url: /t and not /t/, the id in lower case. */
        fun shareUrl(id: String) = "https://ancienttrees.app/t?id=" + id.lowercase()

        private fun enc(s: String) = URLEncoder.encode(s, "UTF-8")

        private fun JSONObject.str(key: String): String? =
            if (!has(key) || isNull(key)) null else optString(key).ifEmpty { null }

        /** SightingSync.stamp: a timestamp in either shape Postgres sends, or a bare day. */
        fun stamp(raw: String?): Long? {
            val s = raw?.trim().orEmpty()
            if (s.isEmpty()) return null
            val utc = TimeZone.getTimeZone("UTC")
            val cut = s.replace(Regex("\\.\\d+"), "").replace("+00:00", "Z")
            for (f in listOf("yyyy-MM-dd'T'HH:mm:ssX", "yyyy-MM-dd'T'HH:mm:ss'Z'", "yyyy-MM-dd")) {
                val parsed = runCatching {
                    SimpleDateFormat(f, Locale.ROOT).apply { timeZone = utc }.parse(if (f == "yyyy-MM-dd") cut.take(10) else cut)
                }.getOrNull()
                if (parsed != null) return parsed.time
            }
            return null
        }
    }
}
