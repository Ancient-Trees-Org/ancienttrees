package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/** TreeDetail.swift heroFrame: your own photograph keeps its own shape. */
class OwnHeroShapeTest {
    @Test fun itsOwnShapeBetweenAPortraitAndThreeByTwo() {
        assertEquals(1.5f, ownHeroShape(16f / 9f)!!, 0f)
        assertEquals(1.5f, ownHeroShape(1.4f)!!, 0f)
        assertEquals(1.2f, ownHeroShape(1.2f)!!, 0f)
        assertEquals(0.8f, ownHeroShape(0.5f)!!, 0f)
        assertNull(ownHeroShape(null))
    }
}
