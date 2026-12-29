package app.ancienttrees.ui

import android.icu.text.MeasureFormat.FormatWidth
import org.junit.Assert.assertEquals
import org.junit.Test

/** The feed said "2h" and "1w" to a Japanese phone (2026-12-29): Android's narrow form there is the English letter. */
class SentAgoTest {
    @Test fun japaneseTakesTheFormWithTheWord() {
        assertEquals(FormatWidth.SHORT, SentAgo.width("ja"))
        for (l in listOf("en", "nl", "de", "fr", "es", "it", "pt", "ko")) assertEquals(l, FormatWidth.NARROW, SentAgo.width(l))
    }
}
