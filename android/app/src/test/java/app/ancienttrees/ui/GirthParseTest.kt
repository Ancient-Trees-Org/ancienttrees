package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/**
 * A girth typed in centimetres reaches the account, as on the iPhone
 * (Sightings.girthCm(parsing:)). Found in the build 46 round, 2026-11-30:
 * Android read "350" and "350 cm" as metres, refused them, and Edit tree and
 * the new-tree page saved nothing for the girth.
 */
class GirthParseTest {
    @Test fun metresAsTyped() {
        assertEquals(420, girthCm("4.2"))
        assertEquals(420, girthCm("4,2 m"))
        assertEquals(150, girthCm("1.5"))
    }

    @Test fun centimetresAsTyped() {
        assertEquals(350, girthCm("350"))
        assertEquals(350, girthCm("350 cm"))
        assertEquals(80, girthCm("80cm"))
    }

    @Test fun nonsenseIsNothing() {
        assertNull(girthCm(""))
        assertNull(girthCm("big"))
        assertNull(girthCm("0"))
        assertNull(girthCm("90000"))
    }
}
