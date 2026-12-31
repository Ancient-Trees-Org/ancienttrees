package app.ancienttrees.account

import android.app.Activity
import android.os.Handler
import android.os.HandlerThread
import android.os.Process
import android.os.SystemClock
import android.view.FrameMetrics

// FROZEN FRAMES, AS PLAY COUNTS THEM (2026-12-23). Play Console said 11.93% of visits had
// too many frames over 700 ms and could not say which screen or build, and HangWatch only
// speaks after two seconds. Android's own frame timing (Window.addOnFrameMetricsAvailable-
// Listener, the source Play and Google's JankStats read) is counted here, and a visit with
// a frozen frame sends one `frames_frozen` when the app leaves the front: how many, out of
// how many, the longest, when and on what screen, and the line the longest one held on
// (HangWatch). A visit without one sends nothing. Nothing about the person or the phone's
// model, nothing kept. Read with `python3 scripts/posthog.py --frozen`.
object FrameWatch {
    internal const val FROZEN_MS = 700L

    /** What lies over the tab: "cover", "wall", or null when nothing does. */
    @Volatile var over: String? = null

    private val handler by lazy { Handler(HandlerThread("frame-watch").apply { start() }.looper) }
    private var visit = Visit()

    fun watch(activity: Activity) {
        runCatching {
            activity.window.addOnFrameMetricsAvailableListener({ _, m, _ ->
                val ms = m.getMetric(FrameMetrics.TOTAL_DURATION) / 1_000_000
                val at = SystemClock.elapsedRealtime() - Process.getStartElapsedRealtime()
                synchronized(this) { visit.frame(ms, at, over ?: Measure.tab) }
            }, handler)
        }
    }

    /** HangWatch saw the main thread held this long, on this line. */
    fun held(ms: Long, trace: String) = synchronized(this) { visit.held(ms, trace) }

    /** The app leaves the front: the visit is over. */
    fun pause() {
        val props = synchronized(this) { visit.props().also { visit = Visit() } } ?: return
        android.util.Log.i("AncientTrees", "frames_frozen $props")
        Measure.event("frames_frozen", props)
    }

    /** One visit's count; pure, for the unit test. */
    internal class Visit {
        private var frames = 0
        private var frozen = 0
        private var worst = 0L
        private var at = 0L
        private var screen = ""
        private var heldFor = 0L
        private var trace: String? = null

        fun frame(ms: Long, sinceStart: Long, on: String) {
            // Android's "no value" for a frame it never timed reads as 292 million years: one phone
            // on build 21 sent ten such visits (2026-12-31). No frame outlasts the app that drew it.
            if (ms < 0 || ms > sinceStart) return
            frames++
            if (ms <= FROZEN_MS) return
            frozen++
            if (ms > worst) { worst = ms; at = sinceStart; screen = on }
        }

        fun held(ms: Long, line: String) {
            if (ms > heldFor) { heldFor = ms; trace = line }
        }

        fun props(): Map<String, String>? {
            if (frozen == 0) return null
            return buildMap {
                put("frozen", frozen.toString())
                put("frames", frames.toString())
                put("worst_ms", worst.toString())
                put("at_secs", (at / 1000).toString())
                put("screen", screen)
                trace?.let { put("trace", it) }
            }
        }
    }
}
