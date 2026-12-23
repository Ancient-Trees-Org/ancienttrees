package app.ancienttrees.account

import android.os.Handler
import android.os.Looper
import android.os.SystemClock

// A FREEZE THAT PASSES (2026-12-15). Android only keeps a record of a freeze that ends
// the app (ExitWatch.kt). One that passes, or that a reader ends by leaving and coming
// back, left nothing, and feedback 2557 ("appears to freeze regularly") came in while
// every count said zero. The convention (Sentry's and Bugsnag's app hangs, Apple's
// MetricKit hangs on the iPhone): while the app is in front a second thread asks the
// main one for a sign of life, and no answer for two seconds is a hang.
//
// One `app_hang` event once it is over: how long it held and the line it held on, the
// shape of the crash note. Nothing about the person, nothing kept on the phone.
object HangWatch {
    private const val EVERY_MS = 1_000L
    /** The start is where the screen holds longest, so it is asked more often. */
    private const val START_EVERY_MS = 250L
    private const val START_MS = 20_000L
    internal const val HANG_MS = 2_000L
    /** A phone that keeps freezing has said so; the rest is the same news. */
    private const val MOST = 5

    private val main by lazy { Handler(Looper.getMainLooper()) }
    private var thread: Thread? = null
    private var sent = 0

    fun resume() {
        if (thread != null) return
        thread = Thread(::watch, "hang-watch").apply { isDaemon = true; start() }
    }

    fun pause() {
        thread?.interrupt()
        thread = null
    }

    private fun watch() {
        try {
            while (!Thread.currentThread().isInterrupted) {
                val asked = SystemClock.uptimeMillis()
                val answered = java.util.concurrent.CountDownLatch(1)
                main.post { answered.countDown() }
                // From Play's own line for a frozen frame the place is noted (FrameWatch);
                // only two seconds is a hang.
                val first = if (answered.await(FrameWatch.FROZEN_MS, java.util.concurrent.TimeUnit.MILLISECONDS)) null
                    else Looper.getMainLooper().thread.stackTrace
                val late = first != null &&
                    !answered.await(HANG_MS - FrameWatch.FROZEN_MS, java.util.concurrent.TimeUnit.MILLISECONDS)
                val where = if (late) Looper.getMainLooper().thread.stackTrace else first
                if (where != null) {
                    answered.await()
                    val held = SystemClock.uptimeMillis() - asked
                    FrameWatch.held(held, trace(where))
                    if (!late) continue
                    android.util.Log.i("AncientTrees", "held ${held} ms, ${trace(where)}")
                    if (sent < MOST && !android.os.Debug.isDebuggerConnected()) {
                        sent++
                        Measure.event("app_hang", mapOf("secs" to secs(held), "trace" to trace(where), "tab" to Measure.tab))
                    }
                }
                val sinceStart = SystemClock.elapsedRealtime() - android.os.Process.getStartElapsedRealtime()
                Thread.sleep(if (sinceStart < START_MS) START_EVERY_MS else EVERY_MS)
            }
        } catch (_: InterruptedException) {
            // The app went to the back.
        }
    }

    internal fun secs(ms: Long): String = ((ms + 500) / 1000).toString()

    /** The top two lines and up to five of ours, as ExitWatch writes a crash. */
    internal fun trace(frames: Array<StackTraceElement>): String {
        val ours = frames.filter { it.className.startsWith("app.ancienttrees") }.take(5)
        val lines = (frames.take(2) + ours).distinct().joinToString(" | ") {
            it.className.substringAfterLast('.') + "." + it.methodName + ":" + it.lineNumber
        }
        return "hang @ $lines".take(600)
    }
}

/**
 * A TAPPED PIN WITH NO ANSWER (2026-12-15, feedback 2557: "tap on tree and nothing
 * happens until you leave the app and come back in"). `pin_tapped` said a tree was
 * tapped and nothing said whether its card came. A card later than three seconds, or
 * none in ten, is one `tap_unanswered` event with the tree and the tab; a card in time
 * says nothing. Leaving the app ends the wait: that, too, is a tap without an answer.
 */
object TapWatch {
    internal const val LATE_MS = 3_000L
    private const val NEVER_MS = 10_000L

    private val main by lazy { Handler(Looper.getMainLooper()) }
    private var tree: String? = null
    private var at = 0L
    private val never = Runnable { close("never") }

    fun tapped(id: String) {
        main.removeCallbacks(never)
        tree = id
        at = SystemClock.uptimeMillis()
        main.postDelayed(never, NEVER_MS)
    }

    fun answered() = close("late")

    fun pause() = close("left")

    private fun close(how: String) {
        val id = tree ?: return
        tree = null
        main.removeCallbacks(never)
        val waited = SystemClock.uptimeMillis() - at
        if (waited < LATE_MS) return
        Measure.event("tap_unanswered", mapOf("tree" to id, "how" to how, "secs" to HangWatch.secs(waited), "tab" to Measure.tab))
    }
}
