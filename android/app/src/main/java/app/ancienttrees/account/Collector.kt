// Sending what the collect flow made, ported from ios Kit/SightingSync.swift
// (push), Kit/Sightings.swift (record, commit) and Kit/Submissions.swift (offer):
// the photograph into the sightings bucket (and the shared one, as every sighting
// is shared from the start), the further photographs beside it, a `sightings` row
// with WHERE THE PHONE STOOD, a `visited` row for a tick, and a `submissions` row
// for a tree only you have. Signed in for real (hard rule 11): nothing is kept on
// the phone afterwards, and a draft lives in memory until Save.

package app.ancienttrees.account

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Matrix
import android.net.Uri
import androidx.exifinterface.media.ExifInterface
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone
import java.util.UUID

object Collector {
    private const val MAX_SIDE = 1600

    /** Sightings.maxExtras: further photographs chosen with the first. */
    const val MAX_EXTRAS = 3

    // A PHOTOGRAPH THE CAMERA TOOK WHILE ANDROID KILLED US (2026-11-25, report
    // 1686, "Not able to add trees"). The system camera is another app; on a
    // phone short of memory Android ends ours behind it (that reader's phone
    // logged app_exit_abnormal "memory" twice, each right before they came back
    // and searched the tabs). The camera still writes into cacheDir/photos/
    // collect.jpg, but the flow that waited for it is gone, so the photograph
    // was never read and the reader met an app that had forgotten their tree.
    // The callbacks delete the file once read, so a file still there when the
    // app starts is a photograph nobody took in. [rescueShot] hands it back,
    // once, and only when it is recent: an old one is thrown away.

    /** How long a left-behind camera shot stays worth handing back. */
    const val RESCUE_MS = 2 * 60 * 60 * 1000L

    /** The one file both camera launchers write into. */
    fun shotFile(cacheDir: java.io.File): java.io.File =
        java.io.File(cacheDir, "photos").apply { mkdirs() }.let { java.io.File(it, "collect.jpg") }

    /** Whether a left-behind shot is one to hand back: written, and recent. */
    fun rescuable(length: Long, modifiedMs: Long, nowMs: Long): Boolean =
        length > 0 && modifiedMs <= nowMs + 60_000 && nowMs - modifiedMs < RESCUE_MS

    /** The left-behind shot's bytes, taken out of the cache so it is handed back once; null when none. */
    fun rescueShot(file: java.io.File, nowMs: Long = System.currentTimeMillis()): ByteArray? {
        if (!file.exists()) return null
        val ok = rescuable(file.length(), file.lastModified(), nowMs)
        val raw = if (ok) runCatching { file.readBytes() }.getOrNull() else null
        file.delete()
        return raw?.takeIf { it.isNotEmpty() }
    }

    /** A photograph off the phone: its bytes, and what the file itself says. */
    data class Picked(val raw: ByteArray, val lat: Double?, val lng: Double?, val taken: Date?)

    /** Sightings.photoDate / .fallbackDate: what a row's taken_at rests on (taken_basis). */
    const val PHOTO_DATE = "photo"
    const val FALLBACK_DATE = "fallback"

    /**
     * Sightings.dated: the date to file a new photograph under and what it rests on.
     * The camera's moment and a file's own date are the photograph's; a library photo
     * whose file says nothing gets the moment it was picked, marked as such (audit,
     * 2026-11-20: a summer photo picked in November was filed under autumn).
     */
    data class Dated(val date: Date, val basis: String)

    fun dated(taken: Date?, fromCamera: Boolean, now: Date = Date()): Dated =
        if (taken != null) Dated(taken, PHOTO_DATE) else Dated(now, if (fromCamera) PHOTO_DATE else FALLBACK_DATE)

    /** Sightings.month(of:): 1 to 12 in the phone's own calendar, null when unknown. */
    fun month(date: Date?): Int? =
        date?.let { java.util.Calendar.getInstance().apply { time = it }.get(java.util.Calendar.MONTH) + 1 }

    /** The file's own EXIF date, null when it has none. */
    fun takenIn(raw: ByteArray): Date? = runCatching {
        ExifInterface(ByteArrayInputStream(raw)).getAttribute(ExifInterface.TAG_DATETIME_ORIGINAL)?.let {
            SimpleDateFormat("yyyy:MM:dd HH:mm:ss", Locale.ROOT).parse(it)
        }
    }.getOrNull()

    /** A photograph's own GPS, or null when it has none. 0,0 is what a cleared GPS
     *  block reads as, a spot in the Atlantic, so it is no place (iOS
     *  LibraryPicker.exifCoordinate; sighting 3b94cd2e, 2026-12-13). */
    fun place(latLong: DoubleArray?): DoubleArray? =
        latLong?.takeIf { it.size >= 2 && !(it[0] == 0.0 && it[1] == 0.0) }

    /** Photographs chosen together are of one tree: when the first does not say where
     *  it was taken, the next one that does answers for all (LibraryPicker.swift
     *  `place`, 2026-12-27). */
    fun placed(first: Picked, rest: List<Picked>): Picked {
        if (first.lat != null && first.lng != null) return first
        val knows = rest.firstOrNull { it.lat != null && it.lng != null } ?: return first
        return first.copy(lat = knows.lat, lng = knows.lng)
    }

    /** A library file read with its own GPS and date, when the picker left them in. */
    suspend fun read(context: Context, uri: Uri): Picked? = withContext(Dispatchers.IO) {
        runCatching {
            // The original, GPS included, where the gallery gave a MediaStore item and
            // the place may be read (ui/GalleryPick.kt); otherwise the file as handed over.
            // A document from the documents UI names its MediaStore item; that item opens
            // as the original, GPS kept, when the place may be read.
            val media = if (android.os.Build.VERSION.SDK_INT >= 29 && uri.authority == "com.android.providers.media.documents")
                runCatching { android.provider.MediaStore.getMediaUri(context, uri) }.getOrNull() ?: uri else uri
            val original = if (android.os.Build.VERSION.SDK_INT >= 29 && media.authority == android.provider.MediaStore.AUTHORITY &&
                app.ancienttrees.ui.mayReadPhotoPlace(context)
            ) runCatching { android.provider.MediaStore.setRequireOriginal(media) }.getOrNull() else null
            val fromOriginal = original?.let { o -> runCatching { context.contentResolver.openInputStream(o)?.use { it.readBytes() } }.getOrNull() }
            val raw = fromOriginal
                ?: context.contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: return@runCatching null
            val exif = ExifInterface(ByteArrayInputStream(raw))
            val ll = place(exif.latLong)
            val taken = exif.getAttribute(ExifInterface.TAG_DATETIME_ORIGINAL)?.let {
                runCatching { SimpleDateFormat("yyyy:MM:dd HH:mm:ss", Locale.ROOT).parse(it) }.getOrNull()
            }
            android.util.Log.i("AncientTrees", "picked photo place: ${ll != null}")
            Picked(raw, ll?.get(0), ll?.get(1), taken)
        }.getOrNull()
    }

    /** A camera file as a JPEG no longer than 1600 on its long side, upright. */
    suspend fun downsized(raw: ByteArray): ByteArray? =
        withContext(Dispatchers.Default) { shrink(raw, MAX_SIDE) }?.also { LargePhotos.keep(raw, it) }

    /** [raw] no longer than [max] on its long side, upright; null when it is not [worth] it. */
    internal fun shrink(raw: ByteArray, max: Int, worth: (Int, Int) -> Boolean = { _, _ -> true }): ByteArray? =
        runCatching {
            val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
            BitmapFactory.decodeByteArray(raw, 0, raw.size, bounds)
            if (!worth(bounds.outWidth, bounds.outHeight)) return@runCatching null
            var sample = 1
            while (maxOf(bounds.outWidth, bounds.outHeight) / (sample * 2) >= max) sample *= 2
            var bmp = BitmapFactory.decodeByteArray(raw, 0, raw.size, BitmapFactory.Options().apply { inSampleSize = sample })
                ?: return@runCatching null
            val side = maxOf(bmp.width, bmp.height)
            if (side > max) {
                val s = max.toFloat() / side
                bmp = Bitmap.createScaledBitmap(bmp, (bmp.width * s).toInt(), (bmp.height * s).toInt(), true)
            }
            val turn = when (ExifInterface(ByteArrayInputStream(raw)).getAttributeInt(
                ExifInterface.TAG_ORIENTATION, ExifInterface.ORIENTATION_NORMAL,
            )) {
                ExifInterface.ORIENTATION_ROTATE_90 -> 90f
                ExifInterface.ORIENTATION_ROTATE_180 -> 180f
                ExifInterface.ORIENTATION_ROTATE_270 -> 270f
                else -> 0f
            }
            if (turn != 0f) {
                bmp = Bitmap.createBitmap(bmp, 0, 0, bmp.width, bmp.height, Matrix().apply { postRotate(turn) }, true)
            }
            ByteArrayOutputStream().use { out ->
                bmp.compress(Bitmap.CompressFormat.JPEG, 80, out)
                out.toByteArray()
            }
        }.getOrNull()

    /** The day as the `visited` table keeps it. */
    fun day(now: Date = Date()): String = SimpleDateFormat("yyyy-MM-dd", Locale.ROOT).format(now)

    fun iso(now: Date = Date()): String =
        SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss'Z'", Locale.ROOT).apply { timeZone = TimeZone.getTimeZone("UTC") }.format(now)

    /** The sightings row, the same keys the iPhone sends (SightingSync.push). */
    fun row(
        userId: String,
        id: String,
        treeId: String?,
        name: String,
        lat: Double,
        lng: Double,
        photo: String?,
        now: Date = Date(),
        taken: Date = now,
        status: String = "mine",
        note: String = "",
        species: String? = null,
        extras: List<String> = emptyList(),
        age: String? = null,
        girthCm: Int? = null,
        /** PHOTO_DATE or FALLBACK_DATE; see [dated]. */
        takenBasis: String? = null,
        /** The month of each of [extras], same order, null where unknown. */
        extraMonths: List<Int?> = emptyList(),
        /** "device", "photo" or "placed": CollectRules.basis. */
        locationBasis: String? = null,
    ): JSONObject =
        JSONObject()
            .put("user_id", userId)
            .put("id", id)
            .put("tree_id", treeId ?: JSONObject.NULL)
            .put("name", name)
            .put("note", note)
            .put("lat", lat)
            .put("lng", lng)
            .put("taken_at", iso(taken))
            .put("status", status)
            .put("updated_at", iso(now))
            .put("shared", true)
            .put("photo", photo ?: JSONObject.NULL)
            // The one key the iPhone does not send: the digest tells Android's photographs
            // from the iPhone's by it (Hidde, 2026-11-12). No value means the iPhone.
            .put("client", "android")
            .apply {
                if (species != null) put("species", species)
                if (age != null) put("age", age)
                if (girthCm != null) put("girth_cm", girthCm)
                if (extras.isNotEmpty()) put("extra_photos", JSONArray(extras))
                // supabase/sighting-photo-dates.sql, as the iPhone sends them (2026-11-20).
                if (takenBasis != null) put("taken_basis", takenBasis)
                // supabase/sighting-location-basis.sql: where lat and lng came from.
                if (locationBasis != null) put("location_basis", locationBasis)
                if (extras.isNotEmpty() && extraMonths.any { it != null }) {
                    put("extra_photo_months", JSONArray(extras.indices.map { extraMonths.getOrNull(it) ?: JSONObject.NULL }))
                }
            }

    /** Sightings.extraFile: the further photographs beside the first, private like the sign. */
    fun extraPath(userId: String, id: String, n: Int) = "$userId/$id-extra-$n.jpg"

    /**
     * The first number none of [taken] has. Counting them gave a photograph the file of one
     * still there once an earlier one was removed, so it wrote over it (2026-12-27).
     */
    fun freeExtraPath(userId: String, id: String, taken: List<String>): String =
        (1..taken.size + 1).map { extraPath(userId, id, it) }.first { it !in taken }

    /**
     * What `sightings` takes at most, in characters as Postgres counts them (the checks in
     * supabase/sightings.sql before sighting-longer-words.sql). SightingSync.words.
     */
    val WORDS = mapOf("name" to 120, "species" to 120, "age" to 60, "note" to 2000)

    /** Cuts what is too long in [row] to size; true when something was (SightingSync.fitted). */
    fun fit(row: JSONObject): Boolean {
        var cut = false
        for ((key, most) in WORDS) {
            val text = row.opt(key) as? String ?: continue
            if (text.codePointCount(0, text.length) <= most) continue
            row.put(key, text.substring(0, text.offsetByCodePoints(0, most)))
            cut = true
        }
        return cut
    }

    /** A new sighting's id, upper case as the iPhone's UUID().uuidString writes it. */
    fun newId(): String = UUID.randomUUID().toString().uppercase()

    internal suspend fun upload(bucket: String, path: String, jpeg: ByteArray, token: String): Boolean =
        withContext(Dispatchers.IO) {
            Supa.testAnswer?.invoke("/storage/v1/object/$bucket/$path")?.let { return@withContext it.ok }
            runCatching {
                val c = URL("${Supa.URL_BASE}/storage/v1/object/$bucket/$path").openConnection() as HttpURLConnection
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

    /**
     * One sighting to the account, as SightingSync.push sends it: the photograph
     * first, so a row never points at nothing (to the private bucket, and to the
     * shared one because every sighting is shared from the start), the further
     * photographs to the private bucket only, then the row. One retry without
     * `extra_photos`, the least valuable thing in it, as the iPhone does.
     */
    suspend fun send(
        account: Account,
        id: String,
        treeId: String?,
        name: String,
        lat: Double,
        lng: Double,
        jpeg: ByteArray?,
        extras: List<ByteArray> = emptyList(),
        taken: Date = Date(),
        status: String = "mine",
        note: String = "",
        species: String? = null,
        /** The photograph already uploaded, when only the row changes. */
        storedPath: String? = null,
        age: String? = null,
        girthCm: Int? = null,
        takenBasis: String? = null,
        extraMonths: List<Int?> = emptyList(),
        /** "camera" or "library" (Sightings.record photoFrom), for the event only. */
        photoFrom: String? = null,
        /** The Fix note this coordinate carries; only its kind is sent. */
        fixNote: String = "",
        /** Asked when the row landed: false on a retry, which is the same sighting again. */
        first: () -> Boolean = { true },
        /** True only when every further photograph landed too, so a retry brings the rest. */
        whole: Boolean = false,
    ): Boolean {
        val s = account.fresh() ?: return false
        // -signed-in's stand-in (Account.useStandIn): the iPhone keeps the row on the
        // phone and its sync fails quietly; here nothing is sent and the flow goes on.
        if (account.standIn) return true
        var stored: String? = storedPath
        if (jpeg != null) {
            val path = "${s.userId}/$id.jpg"
            if (!upload("sightings", path, jpeg, s.accessToken)) return false
            stored = path
            upload("shared-sightings", path, jpeg, s.accessToken)
            LargePhotos.landed(jpeg, path)
        }
        // Each one that landed with its month, in step (2026-11-20).
        val landed = extras.mapIndexedNotNull { i, data ->
            val path = extraPath(s.userId, id, i + 1)
            (path to extraMonths.getOrNull(i)).takeIf { upload("sightings", path, data, s.accessToken) }
                ?.also { LargePhotos.landed(data, path) }
        }
        val extrasStored = landed.map { it.first }
        val full = row(s.userId, id, treeId, name, lat, lng, stored, taken = taken, status = status,
            note = note, species = species, extras = extrasStored, age = age, girthCm = girthCm,
            takenBasis = takenBasis, extraMonths = landed.map { it.second },
            locationBasis = app.ancienttrees.feed.CollectRules.basis(fixNote))
        val url = "/rest/v1/sightings?on_conflict=user_id,id"
        // Until supabase/sightings.sql's `client` column is live, a row carrying it is
        // refused; the photograph matters more than the label, so it goes again without.
        val ok = Supa.upsert(url, s.accessToken, JSONArray().put(full)) ||
            // Words longer than the table takes refuse the whole tree (2026-12-29).
            (fit(full) && Supa.upsert(url, s.accessToken, JSONArray().put(full))) ||
            // Until supabase/sighting-location-basis.sql is pasted: first without that key alone.
            (full.has("location_basis") &&
                Supa.upsert(url, s.accessToken, JSONArray().put(full.apply { remove("location_basis") }))) ||
            Supa.upsert(url, s.accessToken, JSONArray().put(full.apply { remove("client") })) ||
            // Until supabase/sighting-photo-dates.sql is pasted: without the date's basis
            // and the extras' months, every older field kept (SightingSync.push).
            ((full.has("taken_basis") || full.has("extra_photo_months")) &&
                Supa.upsert(url, s.accessToken, JSONArray().put(full.apply { remove("taken_basis"); remove("extra_photo_months") }))) ||
            (full.has("extra_photos") && Supa.upsert(url, s.accessToken, JSONArray().put(full.apply { remove("extra_photos") })))
        // A NEW sighting, not a row changed afterwards (Sightings.record and .commit). The
        // name, note and coordinates of somebody's own tree are deliberately not sent;
        // whether the photograph came from the camera or the camera roll is (2026-12-03).
        if (ok && storedPath == null && first()) Measure.event("sighting_recorded", mapOf(
            "known_tree" to if (treeId == null) "no" else "yes",
            "photo" to if (jpeg == null) "none" else (photoFrom ?: "unknown"),
        ))
        return ok && (!whole || landed.size == extras.size)
    }

    /** The tick: one `visited` row, today. */
    suspend fun tick(account: Account, treeId: String): Boolean {
        val s = account.fresh() ?: return false
        if (account.standIn) return true
        val ok = Supa.upsert(
            "/rest/v1/visited?on_conflict=user_id,tree_id",
            s.accessToken,
            JSONArray().put(JSONObject().put("user_id", s.userId).put("tree_id", treeId).put("visited_at", day())),
        )
        Measure.event(if (ok) "tree_visited" else "sync_failed",
            if (ok) mapOf("tree" to treeId) else mapOf("tree" to treeId, "why" to "visited"))
        return ok
    }

    /**
     * CollectSheet.claim: the photograph on one of our trees, filed WHERE THE
     * PHONE STOOD, and the tick. The answer is work PhotoSends may run again: true only
     * when every photograph, the row and the tick landed. The same [id] each time, so a
     * second try writes over the first instead of beside it.
     */
    fun collecting(
        account: () -> Account?,
        id: String,
        treeId: String,
        name: String,
        jpeg: ByteArray,
        lat: Double,
        lng: Double,
        extras: List<ByteArray> = emptyList(),
        taken: Date = Date(),
        takenBasis: String? = null,
        extraMonths: List<Int?> = emptyList(),
        photoFrom: String? = null,
        fixNote: String = "",
    ): suspend () -> Boolean {
        var up = false
        var ticked = false
        var told = false
        return work@{
            val account = account() ?: return@work false
            up = up || send(account, id, treeId, name, lat, lng, jpeg, extras, taken,
                takenBasis = takenBasis, extraMonths = extraMonths, photoFrom = photoFrom, fixNote = fixNote,
                first = { !told.also { told = true } }, whole = true)
            // The tick does not wait for the photograph: you stood there either way.
            ticked = ticked || tick(account, treeId)
            up && ticked
        }
    }

    /**
     * Save pressed on a draft (Sightings.commit, then Submissions.offer): the tree
     * goes to the account, then to us as a `tree` submission from "app:collect",
     * and the row turns `sent` when that landed.
     */
    suspend fun saveDraft(account: Account, d: Draft, city: String?): Boolean {
        if (account.standIn) return true
        if (!send(account, d.id, null, d.name, d.lat, d.lng, d.jpeg, d.extras, d.taken, note = d.note, species = d.species,
                age = d.age, girthCm = d.girthCm, takenBasis = d.takenBasis, extraMonths = d.extraMonths, photoFrom = d.photoFrom, fixNote = d.fixNote)) {
            return false
        }
        val hint = String.format(Locale.ROOT, "%.5f, %.5f (%s)", d.lat, d.lng, d.fixNote)
        val offered = Submission.tree(city.orEmpty(), d.id, hint, d.note, account.fresh()?.accessToken)
        if (offered) {
            val uid = account.fresh()?.userId
            send(account, d.id, null, d.name, d.lat, d.lng, null, taken = d.taken, status = "sent", note = d.note,
                species = d.species, age = d.age, girthCm = d.girthCm, takenBasis = d.takenBasis, fixNote = d.fixNote, storedPath = if (d.jpeg != null && uid != null) "$uid/${d.id}.jpg" else null)
        }
        return true
    }

    /**
     * "I'm not sure which", sent from its page (Hidde, 2026-12-01: "dan moet je
     * gewoon doorgaan met de flow"): the photograph and whatever the person added
     * (species, age, girth, more photos, a line that tells it apart) as one row, no
     * tree named and nothing ticked, and the "could not tell which tree" report with
     * the shortlist, their line beside it, from "app:collect-unsure" as before. No
     * new tree is offered, so no duplicate; a run settles which trunk it is.
     */
    suspend fun saveUnsure(account: Account, d: Draft, city: String?, among: List<Pair<String, String>>): Boolean {
        if (account.standIn) return true
        if (!send(account, d.id, null, d.name, d.lat, d.lng, d.jpeg, d.extras, d.taken, note = d.note, species = d.species,
                age = d.age, girthCm = d.girthCm, takenBasis = d.takenBasis, extraMonths = d.extraMonths, photoFrom = d.photoFrom, fixNote = d.fixNote)) {
            return false
        }
        val hint = String.format(Locale.ROOT, "%.5f, %.5f (%s)", d.lat, d.lng, d.fixNote)
        val why = "could not tell which tree: " + among.joinToString("; ") { (id, name) -> "$name ($id)" } +
            (if (d.note.isNotBlank()) "\nTells it apart: ${d.note.trim()}" else "")
        Submission.correction(city.orEmpty(), d.id, hint, why, "app:collect-unsure", account.fresh()?.accessToken)
        return true
    }

    /** A tree only you have, still being added: in memory until Save (Sighting.draft). */
    data class Draft(
        val id: String,
        val name: String,
        val lat: Double,
        val lng: Double,
        val jpeg: ByteArray?,
        val extras: List<ByteArray>,
        val taken: Date,
        val fixNote: String,
        val place: String?,
        val note: String = "",
        val species: String? = null,
        val age: String? = null,
        val girthCm: Int? = null,
        /** What [taken] rests on: PHOTO_DATE or FALLBACK_DATE (Sighting.dateBasis). */
        val takenBasis: String? = null,
        /** The month of each of [extras], same order, null where unknown. */
        val extraMonths: List<Int?> = emptyList(),
        /** "I'm not sure which": the ids of the trees it may be; empty for a new tree. */
        val unsureOf: List<String> = emptyList(),
        /** "camera" or "library", for the "sighting_recorded" event only (2026-12-03). */
        val photoFrom: String? = null,
    )
}
