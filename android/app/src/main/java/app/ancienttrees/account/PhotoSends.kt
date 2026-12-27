// WHERE A PHOTOGRAPH OF ONE OF OUR TREES IS ON ITS WAY (iOS Sightings.sendState and
// SightingSync.retryUnsent; Hidde, 2026-12-03, after a reader tapped Save again because
// nothing said the photograph had left the phone). The payoff shows it: sending, sent,
// or waiting for a connection. What waits goes by itself when the connection returns or
// the app comes back in front.
//
// IN MEMORY ONLY (hard rule 11, Hidde 2026-11-26: "NOOIT IETS LOKAALS OPSLAAN"): the
// iPhone keeps the file and sends it days later, Android does not. So the waiting line
// says to keep the app open, and one that waits lasts as long as the app does.

package app.ancienttrees.account

import androidx.compose.runtime.mutableStateMapOf
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch

class PhotoSends(private val scope: CoroutineScope, var landed: () -> Unit = {}) {
    enum class State { SENDING, SENT, WAITING }

    private class Item(val id: String, val key: String, val work: suspend () -> Boolean, val failed: () -> Unit) {
        var told = false
    }

    private val states = mutableStateMapOf<String, State>()
    private val items = LinkedHashMap<String, Item>()
    private val jobs = HashMap<String, Job>()
    /** The photographs already saved, by [key]: the same one of the same tree is saved once. */
    private val saved = HashMap<String, String>()

    fun state(id: String): State = states[id] ?: State.WAITING

    /** The sighting this photograph of this tree already is, or null for a new one. */
    fun already(key: String): String? = saved[key]

    /**
     * Send [work] as [id]. The same photograph again ([key]) is the one already on its
     * way: its id comes back, nothing new is written, and one that waits tries at once.
     * [failed] is told once, the first time it has to wait.
     */
    fun start(id: String, key: String, failed: () -> Unit = {}, work: suspend () -> Boolean): String {
        saved[key]?.let { same -> items[same]?.let(::run); return same }
        saved[key] = id
        val item = Item(id, key, work, failed)
        items[id] = item
        run(item)
        return id
    }

    /** Everything that waits, once more. */
    fun retry() { for (i in items.values.toList()) if (states[i.id] == State.WAITING) run(i) }

    /** Its owner removed it: the same photograph may be added again. */
    fun removed(id: String) { saved.entries.removeAll { it.value.equals(id, ignoreCase = true) } }

    /** Signed out: nothing of this account may leave under the next one. */
    fun forget() {
        jobs.values.toList().forEach { it.cancel() }
        jobs.clear(); items.clear(); saved.clear(); states.clear()
    }

    private fun run(item: Item) {
        if (jobs[item.id]?.isActive == true) return
        states[item.id] = State.SENDING
        jobs[item.id] = scope.launch {
            val ok = item.work()
            if (items[item.id] !== item) return@launch
            jobs.remove(item.id)
            if (ok) { items.remove(item.id); states[item.id] = State.SENT; landed() }
            else {
                states[item.id] = State.WAITING
                if (!item.told) { item.told = true; item.failed() }
            }
        }
    }

    companion object {
        /**
         * The app's own, for as long as the process lives: a phone turned on its side builds
         * the screens anew, and a photograph on its way must not go with the old ones.
         */
        val shared by lazy { PhotoSends(CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)) }
        /** The account of the screens that are up now, which holds the newest session. */
        var account: Account? = null

        /** One photograph of one tree, byte for byte: the downsizing is the same every time. */
        fun key(treeId: String, jpeg: ByteArray): String =
            treeId + "/" + java.security.MessageDigest.getInstance("SHA-256").digest(jpeg)
                .joinToString("") { "%02x".format(it) }
    }
}
