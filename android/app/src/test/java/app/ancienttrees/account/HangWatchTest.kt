package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class HangWatchTest {
    @Test fun aHangNamesItsTopLinesAndOurs() {
        val f = arrayOf(
            StackTraceElement("java.util.Formatter", "format", "Formatter.java", 2702),
            StackTraceElement("java.lang.String", "format", "String.java", 4754),
            StackTraceElement("android.os.Handler", "handleCallback", "Handler.java", 1),
            StackTraceElement("app.ancienttrees.map.Stacks", "spotKey", "Stacks.kt", 18),
        )
        assertEquals("hang @ Formatter.format:2702 | String.format:4754 | Stacks.spotKey:18", HangWatch.trace(f))
        assertTrue(HangWatch.trace(Array(400) { f[3] }).length <= 600)
    }

    @Test fun secondsAreRounded() {
        assertEquals("2", HangWatch.secs(2_400))
        assertEquals("13", HangWatch.secs(12_600))
    }
}
