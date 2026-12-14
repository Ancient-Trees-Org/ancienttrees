package app.ancienttrees.ui

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

// Text()'s push-out (2026-12-14): Discover's tile tag "Cadiz · 1.3 km" wrapped
// to "Cadiz · 1.3 k / m" at 320 dp, because the push-out read "1.3 km" as one
// word and tied the last break the tag had.
class PushOutTest {
    @Test fun aWordTiedWithANoBreakSpaceIsNotALoneWord() {
        assertFalse(endsOnOneWord("1.3 km"))
        assertFalse(endsOnOneWord(" 21 km "))
    }

    @Test fun aLoneWordStillPushes() {
        assertTrue(endsOnOneWord("notice."))
        assertTrue(endsOnOneWord("Trees? "))
        assertFalse(endsOnOneWord("  "))
    }

    @Test fun aBreakAtASpaceIsAllowed() {
        val t = "Cadiz · 1.3 km"
        assertFalse(brokeInsideAWord(t, listOf(t.indexOf("1.3"))))
    }

    @Test fun aBreakInsideTheDistanceIsCaught() {
        val t = "Cadiz · 1.3 km"
        assertTrue(brokeInsideAWord(t, listOf(t.indexOf("m"))))
        assertTrue(brokeInsideAWord(t, listOf(t.indexOf(".3"))))
    }

    @Test fun japaneseMayBreakBetweenAnyTwoLetters() {
        val t = "古い木を見つける"
        assertFalse(brokeInsideAWord(t, listOf(3)))
    }
}
