package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

class FeedHeaderTest {
    @Test
    fun aFingerTurningRoundMovesTheHeaderOnlyAsFarAsTheList() {
        // Read down 30, back up 4: the old header flipped fully back in.
        var s = FeedHeader.follow(0f, -30f, 200f)
        s = FeedHeader.follow(s, 4f, 200f)
        assertEquals(-26f, s, 0.01f)
    }

    @Test
    fun itNeverGoesFurtherThanFullyInOrOut() {
        assertEquals(-200f, FeedHeader.follow(-190f, -50f, 200f), 0.01f)
        assertEquals(0f, FeedHeader.follow(-10f, 50f, 200f), 0.01f)
    }

    @Test
    fun letGoItSettlesToTheNearerEnd() {
        assertEquals(0f, FeedHeader.settle(-60f, 200f, nearTop = false), 0.01f)
        assertEquals(-200f, FeedHeader.settle(-140f, 200f, nearTop = false), 0.01f)
        assertEquals(0f, FeedHeader.settle(-140f, 200f, nearTop = true), 0.01f)
    }
}
