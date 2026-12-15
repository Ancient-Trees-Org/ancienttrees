// Where the catalogue comes from, the twin of ios Kit/CatalogueStore.swift, with
// its three rules: a failed refresh is a non-event; a download is all or nothing;
// the bundled copy is the floor and is never touched.
//
// Only OUR catalogue lands on disk ("device" in data/cross-device.json: nobody's
// data, the same on every phone, replaced on the next refresh).

package app.ancienttrees.feed

import android.content.Context
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.coroutines.async
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import java.io.File
import java.net.HttpURLConnection
import java.net.URL

class CatalogueStore(private val context: Context) {

    private val downloads = File(context.filesDir, "catalogue")

    private fun bundled(name: String): String? =
        runCatching { context.assets.open(name).bufferedReader().use { it.readText() } }.getOrNull()

    /** The downloaded copy where there is one and the bundled one for the rest, per file. */
    private fun read(name: String): String? {
        val f = File(downloads, name)
        if (f.exists()) runCatching { return f.readText() }
        return bundled(name)
    }

    /** The trees file as a stream: 15 MB is read row by row, never held whole (RowScanner). */
    private fun stream(name: String, bundledOnly: Boolean = false): java.io.Reader {
        val f = File(downloads, name)
        if (!bundledOnly && f.exists()) return f.bufferedReader()
        return context.assets.open(name).bufferedReader()
    }

    private val snapshot = File(context.filesDir, "snapshot/trees.bin")

    /** Which trees file a snapshot was made from: the download, or this build's bundled copy. */
    private fun sourceKey(): String {
        val f = File(downloads, TREES)
        if (f.exists()) return "dl:${f.length()}:${f.lastModified()}"
        val built = runCatching { context.packageManager.getPackageInfo(context.packageName, 0).lastUpdateTime }.getOrDefault(0L)
        return "apk:$built"
    }

    suspend fun load(): Catalogue? = withContext(Dispatchers.IO) {
        try {
            val key = sourceKey()
            val kept = Snapshot.read(snapshot, key)
            val parsed = kept?.let { Parsed(it.first, it.second, 0) }
                ?: stream(TREES).use { FeedParser.trees(it) }.also { p ->
                    // For the next launch; this one goes on without waiting.
                    Thread { Snapshot.write(snapshot, key, p.version, p.rows) }.start()
                }
            FeedParser.catalogue(parsed, read(WALKS)!!, read(SPECIES), read(BROWSE))
        } catch (_: Throwable) {
            // A download that no longer reads would fail on every launch, because
            // the version has not changed and nothing would replace it.
            downloads.deleteRecursively()
            snapshot.delete()
            runCatching {
                stream(TREES, bundledOnly = true).use {
                    FeedParser.catalogue(it, bundled(WALKS)!!, bundled(SPECIES), bundled(BROWSE))
                }
            }.getOrNull()
        }
    }

    /** A newer catalogue, or null when there is none or anything went wrong. */
    suspend fun refresh(current: String?): Catalogue? = withContext(Dispatchers.IO) { oneAtATime.withLock {
        // ONE AT A TIME (2026-12-15): a launch, a return and a screen made again each ask,
        // and a read already under way does not stop with the screen that asked. Side by
        // side they filled the memory and wrote the same file. Who waited gets what the
        // one before brought, without fetching anything.
        CataloguePreload.newerThan(current)?.let { return@withLock it }
        runCatching {
            val remote = FeedParser.version(get("/api/version.json"))
            if (remote == current || triedLately(remote)) return@runCatching null
            // To the disk first and read from there row by row: the catalogue on
            // screen is in memory already, and the whole text of a second one beside
            // it filled a phone's memory and froze the app (feedback 2557, 2026-12-15).
            downloads.mkdirs()
            val newTrees = File(downloads, "$TREES.tmp")
            download("/api/$TREES", newTrees)
            val walks = get("/api/$WALKS")
            val species = runCatching { get("/api/$SPECIES") }.getOrNull()
            val browse = runCatching { get("/api/$BROWSE") }.getOrNull()
            val fresh = newTrees.bufferedReader().use { FeedParser.catalogue(it, walks, species, browse) }
            tried.writeText(remote)
            // Written only after everything read, each file by rename so a kill
            // mid-write leaves the previous file rather than half a file.
            check(newTrees.renameTo(File(downloads, TREES)))
            write(WALKS, walks)
            species?.let { write(SPECIES, it) }
            browse?.let { write(BROWSE, it) }
            // Kept here and not by the screen that asked, which may be gone by now.
            CataloguePreload.keep(fresh)
            fresh
        }.getOrNull()
    } }

    private fun write(name: String, text: String) {
        val tmp = File(downloads, "$name.tmp")
        tmp.writeText(text)
        tmp.renameTo(File(downloads, name))
    }

    /** The version last fetched in full, and by its date when. */
    private val tried = File(downloads, "fetched-version")

    /**
     * NOT THE SAME CATALOGUE AGAIN ON EVERY RETURN (2026-12-15). The website's version
     * and the one inside the file it serves should be one word (lib/catalogue-version.ts);
     * from 2026-08-28 they were not, so every return to the app fetched and read all of
     * it again. Should they ever differ again, the same version is fetched at most once
     * an hour; an hour and not for good, because a trees file can trail version.json for
     * some minutes while a deploy settles.
     */
    private fun triedLately(remote: String): Boolean =
        runCatching { fetchedLately(remote, tried.readText(), tried.lastModified(), System.currentTimeMillis()) }
            .getOrDefault(false)

    private fun download(path: String, to: File) = open(path) { input -> to.outputStream().use { input.copyTo(it) } }

    private fun get(path: String): String = open(path) { input -> input.bufferedReader().readText() }

    private fun <T> open(path: String, read: (java.io.InputStream) -> T): T {
        val c = URL(HOST + path).openConnection() as HttpURLConnection
        c.connectTimeout = 30_000
        c.readTimeout = 30_000
        try {
            check(c.responseCode in 200..299) { "HTTP ${c.responseCode}" }
            return c.inputStream.use(read)
        } finally {
            c.disconnect()
        }
    }

    internal companion object {
        private val oneAtATime = Mutex()
        private const val HOST = "https://ancienttrees.app"
        private const val TREES = "trees.json"
        private const val WALKS = "walks.json"
        private const val SPECIES = "species.json"
        private const val BROWSE = "browse.json"
        private const val AGAIN_MS = 60 * 60 * 1000L

        /** Whether [remote] is the version fetched at [at], less than an hour before [now]. */
        fun fetchedLately(remote: String, fetched: String, at: Long, now: Long): Boolean =
            fetched == remote && now - at in 0 until AGAIN_MS
    }
}

/**
 * THE CATALOGUE, STARTED WITH THE PROCESS (cold-start measurement 2026-11-12):
 * loading from the screen's first composition began 1.6 to 3.0 s after the
 * process started on the emulator, half of the wait before the first pins.
 * MainActivity starts it in onCreate, before setContent; the screen awaits the
 * same load, and a recreated activity reuses it.
 */
object CataloguePreload {
    private var job: kotlinx.coroutines.Deferred<Catalogue?>? = null
    private var refreshed: Catalogue? = null

    /** The catalogue a refresh brought in this process, when [current] is not it. */
    @Synchronized
    fun newerThan(current: String?): Catalogue? = refreshed?.takeIf { it.version != current }

    @Synchronized
    fun start(context: Context): kotlinx.coroutines.Deferred<Catalogue?> =
        job ?: @OptIn(kotlinx.coroutines.DelicateCoroutinesApi::class)
        kotlinx.coroutines.GlobalScope.async(Dispatchers.IO) { CatalogueStore(context.applicationContext).load() }
            .also { job = it }

    suspend fun await(context: Context): Catalogue? = start(context).await()

    /**
     * A refresh's newer catalogue, for the next activity in this process: kept as
     * the first load, it handed the next screen the old version, whose refresh
     * then swapped catalogues under it (PR 57's walk, a tree pushed twice).
     */
    @Synchronized
    fun keep(catalogue: Catalogue) {
        refreshed = catalogue
        job = kotlinx.coroutines.CompletableDeferred(catalogue)
    }
}
