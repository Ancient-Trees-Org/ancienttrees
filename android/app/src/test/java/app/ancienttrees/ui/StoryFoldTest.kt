// A story folds past 150 words, never at or under it (Hidde, 2026-12-22;
// data/story-fold.json; ios StoryFoldTests).
package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

class StoryFoldTest {
    private fun story(n: Int) = List(n) { "olive" }.joinToString(" ") + "."

    @Test fun onlyALongStoryFolds() {
        assertEquals(Int.MAX_VALUE, StoryFold.limit(""))
        assertEquals(Int.MAX_VALUE, StoryFold.limit(story(150)))
        assertEquals(5, StoryFold.limit(story(151)))
    }

    @Test fun punctuationIsNotAWord() = assertEquals(4, StoryFold.wordCount("Old, hollow; still alive."))
}
