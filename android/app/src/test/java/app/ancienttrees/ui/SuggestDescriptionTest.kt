package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/** The page's own text in Edit tree and Suggest an edit (2026-12-15), as the iPhone's EditTreeTests. */
class SuggestDescriptionTest {
    @Test fun leftAloneOrEmptiedIsNoEdit() {
        assertNull(changedStory("An old chestnut.", "An old chestnut.\n"))
        assertNull(changedStory("An old chestnut.", "  "))
    }

    @Test fun aNewTextGoesWhole() {
        assertEquals("One.\n\nTwo.", changedStory("An old chestnut.", "One.\n\nTwo. "))
        assertEquals("description:\nOne.\n\nTwo.", storyLine("One.\n\nTwo."))
    }
}
