package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

// The crash note (ExitWatch.note): the types, our own code lines, no addresses,
// one bounded line (Hidde, 2026-11-20, after five crashes arrived with no line).
class ExitWatchTest {
    private fun frame(cls: String, fn: String, line: Int) = StackTraceElement(cls, fn, "SourceFile", line)

    @Test
    fun namesTheTypesAndOurOwnLines() {
        val cause = OutOfMemoryError("Failed to allocate 48000000 byte allocation")
        cause.stackTrace = arrayOf(
            frame("android.graphics.BitmapFactory", "nativeDecodeByteArray", 0),
            frame("android.graphics.BitmapFactory", "decodeByteArray", 1),
            frame("app.ancienttrees.ui.MyTreesKt", "photo", 950),
            frame("androidx.compose.runtime.Composer", "apply", 10),
        )
        val e = IllegalStateException("wrapped", cause)
        e.stackTrace = arrayOf(frame("app.ancienttrees.ui.MyTreesKt", "MyTrees", 120))
        val n = ExitWatch.note(e, mainThread = true)
        assertTrue(n, n.startsWith("IllegalStateException < OutOfMemoryError"))
        assertTrue(n, n.contains("MyTreesKt.photo:950"))
        assertTrue(n, n.contains("MyTreesKt.MyTrees:120"))
        assertFalse(n, n.contains("48000000"))
        assertFalse(n, n.contains("[bg]"))
        assertTrue(n.length <= 600)
    }

    @Test
    fun aBackgroundThreadIsMarked() {
        val e = RuntimeException("x")
        e.stackTrace = arrayOf(frame("app.ancienttrees.feed.Feed", "load", 3))
        assertTrue(ExitWatch.note(e, mainThread = false).contains("[bg]"))
    }

    @Test
    fun scrubTakesOutAddressesAndMail() {
        assertEquals(
            "open <address> for <mail> failed",
            ExitWatch.scrub("open https://x.supabase.co/a?token=abc for someone@example.com failed"),
        )
        assertEquals(80, ExitWatch.scrub("a".repeat(200)).length)
    }

    @Test
    fun theFirstLookSetsTheMarkEvenWithNoExits() {
        // A clean install has no exits on record: the mark must still move off 0,
        // or the first real crash afterwards is taken for "first look" and dropped.
        assertEquals(1_000L, ExitWatch.nextMark(seen = 0L, newestExit = 0L, now = 1_000L))
        assertEquals(2_000L, ExitWatch.nextMark(seen = 0L, newestExit = 2_000L, now = 1_000L))
    }

    @Test
    fun laterLooksFollowTheExitsNotTheClock() {
        assertEquals(1_000L, ExitWatch.nextMark(seen = 1_000L, newestExit = 900L, now = 5_000L))
        assertEquals(3_000L, ExitWatch.nextMark(seen = 1_000L, newestExit = 3_000L, now = 5_000L))
    }

    // The freeze's own dump (2026-12-01, Bucharest, build 9): the main thread's
    // state and lines, ours named, the other threads left out.
    @Test
    fun aFreezeNamesTheMainThreadsLines() {
        val dump = """
----- pid 12345 at 2026-12-01 02:32:10.123 -----
Cmd line: app.ancienttrees.map

"Signal Catcher" daemon prio=10 tid=7 Runnable
  at java.lang.Object.wait(Native method)

"main" prio=5 tid=1 Blocked
  | group="main" sCount=1 ucsCount=0 flags=1 obj=0x72a1c3e8 self=0xb400007a2c
  - waiting to lock <0x0a1b2c3d> (a java.lang.Object) held by thread 23
  at org.maplibre.android.maps.NativeMapView.addImages(NativeMapView.java:812)
  at org.maplibre.android.maps.Style.addImage(Style.java:240)
  at app.ancienttrees.map.TreeMapViewKt.drawPins(SourceFile:612)
  at app.ancienttrees.map.TreeMapViewKt${'$'}TreeMapView${'$'}3.invokeSuspend(SourceFile:410)
  at android.os.Looper.loop(Looper.java:288)

"DefaultDispatcher-worker-1" prio=5 tid=23 Runnable
  at app.ancienttrees.feed.FeedParser.parse(SourceFile:90)
""".trimIndent()
        val t = ExitWatch.mainThread(dump)!!
        assertTrue(t, t.startsWith("main Blocked (held by thread 23) @ "))
        assertTrue(t, t.contains("NativeMapView.addImages:812"))
        assertTrue(t, t.contains("TreeMapViewKt.drawPins:612"))
        assertFalse(t, t.contains("FeedParser"))
        assertFalse(t, t.contains("0x"))
        assertTrue(t.length <= 600)
    }

    @Test
    fun aDumpWithoutAMainThreadSaysNothing() {
        assertEquals(null, ExitWatch.mainThread("\"worker\" prio=5 tid=9 Runnable\n  at a.B.c(B.java:1)\n"))
    }

    @Test
    fun aCauseLoopEnds() {
        val a = RuntimeException("a")
        val b = RuntimeException("b", a)
        a.initCause(b)
        assertTrue(ExitWatch.note(b, true).length <= 600)
    }
}
