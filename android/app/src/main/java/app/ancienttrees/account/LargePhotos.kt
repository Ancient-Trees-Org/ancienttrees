// A LARGE COPY OF A PHOTOGRAPH, beside the one the app has always sent (Hidde,
// 2026-12-23: "gewoon voor de toekomst van het product"; iOS Kit/LargePhotos.swift).
// Everything else keeps using the 1600 pixel photograph. This is a second file of 3000
// pixels, sent after the small one landed and only over a connection that costs
// nothing, into a bucket of its own (supabase/large-photos.sql). It is never a reason
// for a tree to wait, and one that fails says nothing.
//
// IN MEMORY ONLY (hard rule 11): the iPhone keeps a folder and tries again days later;
// here a copy that has not gone when Android ends the app is simply not there.
//
// OFF until the feed says "large_photos", and then for the accounts under
// large_photos_share: 0 is our own alone, as push_share does it.

package app.ancienttrees.account

import android.content.Context
import app.ancienttrees.ui.AppSwitches
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Deferred
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.async
import kotlinx.coroutines.launch
import java.util.WeakHashMap

object LargePhotos {
    const val BUCKET = "sightings-large"
    const val MAX_SIDE = 3000
    /** Not worth a second file when it is hardly larger than the first. */
    private const val WORTH = 2000
    /** Room for two trees with all their photographs; past it no new ones are kept. */
    private const val MAX_WAITING = 8

    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)
    private var context: Context? = null
    private var account: Account? = null
    /** This account's number, 0 to 99, -1 for our own, 100 while unknown. */
    private var bucket = 100
    private var bucketOf: String? = null
    private var sending = false
    /** The large copy of a small one, found by the small one itself (identity, as arrays compare). */
    private val copies = WeakHashMap<ByteArray, Deferred<ByteArray?>>()
    private val waiting = LinkedHashMap<String, ByteArray>()
    /** Removed by their owner while they were on their way. */
    private val gone = HashSet<String>()

    val on: Boolean get() = AppSwitches.largePhotos && open(bucket, AppSwitches.largePhotosShare)

    /** Pure, tested: a share of 0 is our own accounts alone, which carry -1. */
    fun open(bucket: Int, share: Int) = bucket < share
    fun worth(width: Int, height: Int) = maxOf(width, height) >= WORTH
    /** The server's bare number, or null. Pure, tested. */
    fun number(body: String): Int? = body.trim().toIntOrNull()

    /** At launch, on every return and on a sign-in: may this account, and what still waits. */
    suspend fun refresh(context: Context, account: Account) {
        this.context = context.applicationContext
        this.account = account
        val s = if (AppSwitches.largePhotos && !account.standIn) account.fresh() else null
        if (s == null) { bucket = 100; return }
        if (bucketOf != s.userId) {
            bucket = 100
            val r = Supa.send("/rest/v1/rpc/large_photo_bucket", token = s.accessToken, body = "{}")
            bucket = (if (r.ok) number(r.body) else null) ?: return
            bucketOf = s.userId
        }
        send()
    }

    /** Collector.downsized made [small] out of [raw]: keep a large one beside it. */
    fun keep(raw: ByteArray, small: ByteArray) {
        if (!on) return
        scope.launch { copies[small] = scope.async(Dispatchers.Default) { Collector.shrink(raw, MAX_SIDE, ::worth) } }
    }

    /** The small copy reached the account as [path]; its large one may go now. */
    fun landed(small: ByteArray, path: String) {
        if (!on) return
        scope.launch {
            val big = copies.remove(small)?.await() ?: return@launch
            if (!on || waiting.size >= MAX_WAITING) return@launch
            gone.remove(path)
            waiting[path] = big
            send()
        }
    }

    private fun send() {
        if (sending || waiting.isEmpty()) return
        sending = true
        scope.launch {
            try {
                while (waiting.isNotEmpty() && on) {
                    val c = context ?: break
                    val s = account?.fresh() ?: break
                    if (!Connection.unmetered(c)) break
                    val (path, jpeg) = waiting.entries.first().toPair()
                    if (!path.startsWith(s.userId + "/")) { waiting.remove(path); continue }
                    val ok = Collector.upload(BUCKET, path, jpeg, s.accessToken)
                    Measure.event("large_photo", mapOf("sent" to if (ok) "yes" else "no", "kb" to (jpeg.size / 1000).toString()))
                    if (!ok) break
                    waiting.remove(path)
                    // Its tree was removed while it was on its way: it goes again, there too.
                    if (path in gone) delete(path, s.accessToken)
                }
            } finally {
                sending = false
            }
        }
    }

    /** Signed out: nothing of this account waits here any more. */
    fun forget() { waiting.clear(); copies.clear(); bucket = 100; bucketOf = null }

    /** The tree is gone: every large file it may have ([photo] is its own path), here and there. */
    suspend fun deleteAll(photo: String, token: String) {
        for (p in listOf(photo) + extras(photo)) { drop(p); if (AppSwitches.largePhotos) delete(p, token) }
    }

    /**
     * A further photograph was removed, so the numbers of the ones after it may be given
     * out again: every large extra of this tree goes, or one would be the wrong picture.
     */
    suspend fun deleteExtras(photo: String, token: String) {
        for (p in extras(photo)) { drop(p); if (on) delete(p, token) }
    }

    private fun drop(path: String) { waiting.remove(path); gone.add(path) }

    /** "<uid>/<id>.jpg" and its further ones, "<uid>/<id>-extra-1.jpg" and on. Pure, tested. */
    fun extras(photo: String): List<String> =
        (1..Collector.MAX_EXTRAS).map { photo.removeSuffix(".jpg") + "-extra-$it.jpg" }

    private suspend fun delete(path: String, token: String) {
        Supa.send("/storage/v1/object/$BUCKET/$path", method = "DELETE", token = token)
    }
}
