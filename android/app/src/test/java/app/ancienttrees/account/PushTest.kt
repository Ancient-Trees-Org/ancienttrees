// The iPhone's PushTests.swift: where a tapped notification goes, and push_state()'s answer.
package app.ancienttrees.account

import app.ancienttrees.feed.WebLink
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class PushTest {
    private val lookup = WebLink.Lookup(
        treeId = { if (it == "/lisbon/the-weeping-cedar") "lis_001" else null },
        isCity = { it == "lisbon" },
    )

    @Test fun aTapOpensWhatItIsAbout() {
        assertEquals(Push.To.TreeAt("lis_001"), Push.route("/lisbon/the-weeping-cedar", lookup))
        assertEquals(Push.To.Activity, Push.route("/activity", lookup))
        assertEquals(Push.To.Add, Push.route("/add", lookup))
        assertEquals(Push.To.Visitors, Push.route("/visitors", lookup))
        assertEquals(Push.To.TreeAt("lis_044"), Push.route("/lisbon#tree=lis_044", lookup))
    }

    /** Two trees in one notification: Activity lists both. An older sender sends no list. */
    @Test fun severalNewTreesOpenTheListOfThem() {
        assertEquals("/activity", Push.link(mapOf("link" to "/lisbon#tree=lis_044", "list" to "/activity")))
        assertEquals("/lisbon#tree=lis_044", Push.link(mapOf("link" to "/lisbon#tree=lis_044")))
        assertEquals("/activity", Push.link(emptyMap()))
    }

    /** Nil, never its city: the app then asks for the new list first. */
    @Test fun anUnknownTreeIsNotItsCity() {
        assertNull(Push.route("/lisbon/brand-new-oak", lookup))
        assertNull(Push.route("", lookup))
        // Several new trees at once name their place.
        assertEquals(Push.To.CityAt("lisbon"), Push.route("/lisbon", lookup))
    }

    /** About ten kilometres, also south and west. */
    @Test fun onlyARoughPlaceLeavesThePhone() {
        assertEquals(52.2 to 5.3, Push.rough(52.21234, 5.28765))
        assertEquals(-33.9 to -70.7, Push.rough(-33.86882, -70.66931))
    }

    /** Opened for a few first (PushTests.swift testAShareOfAccounts). */
    @Test fun aShareOfAccounts() {
        assertEquals(7, Push.parse(JSONObject("""{"bucket":7}""")).third)
        assertTrue(Push.within(-1, 0))
        assertFalse(Push.within(0, 0))
        assertTrue(Push.within(4, 5))
        assertFalse(Push.within(5, 5))
        assertTrue(Push.within(99, 100))
        assertFalse(Push.within(Push.parse(JSONObject("{}")).third, 100))
    }

    /** Four switches for six columns: none forgotten, none twice. */
    @Test fun everyKindHasOneSwitch() {
        assertEquals(Push.Kind.entries.sorted(), Push.Topic.entries.flatMap { it.kinds }.sorted())
    }

    /** "Tree suggestions" only for who gets them (PushTests.swift). */
    @Test fun onlyWhoHearsAboutTreesSeesTheirSwitch() {
        val en = setOf("en")
        assertTrue(Push.hearsTrees(-1, false, 0, en, "en"))
        assertTrue(Push.hearsTrees(9, false, 10, en, "en"))
        assertFalse(Push.hearsTrees(10, false, 10, en, "en"))
        assertFalse(Push.hearsTrees(9, true, 10, en, "en"))
        assertFalse(Push.hearsTrees(9, false, 10, en, "nl"))
        assertFalse(Push.hearsTrees(100, false, 100, en, "en"))
    }

    /** Who just signed in is asked after a tree, or an hour on (PushTests.swift). */
    @Test fun whoJustSignedInSeesATreeFirst() {
        assertTrue(Push.stillNew(1_000L, 3_600_999L))
        assertFalse(Push.stillNew(1_000L, 3_601_000L))
        assertFalse(Push.stillNew(null, 1_000L))
    }

    /** Three moments, each once; a server that does not keep them yet asks only the general
     *  one (PushTests.swift testWhichQuestionComes). */
    @Test fun whichQuestionComes() {
        val first = Push.Why.FIRST; val saved = Push.Why.SAVED; val added = Push.Why.ADDED
        assertEquals(first, Push.due(true, emptySet(), null))
        assertEquals("what was just done goes first", saved, Push.due(true, emptySet(), saved))
        assertEquals("closed once, asked once more", added, Push.due(false, setOf("first"), added))
        assertNull(Push.due(false, setOf("first", "saved"), saved))
        assertNull("after any question the general one never comes", Push.due(false, setOf("saved"), null))
        assertNull(Push.due(false, null, saved))
        assertEquals(setOf("first"), Push.asked(JSONObject("""{"asked":["first"]}""")))
        assertNull(Push.asked(JSONObject("{}")))
    }

    @Test fun theServersAnswer() {
        val (on, ask) = Push.parse(JSONObject("""{"tree_live":true,"reactions":false,"ask":true}"""))
        assertEquals(mapOf(Push.Kind.TREE_LIVE to true, Push.Kind.REACTIONS to false,
            Push.Kind.FOLLOWERS to true, Push.Kind.FOLLOWING to true,
            Push.Kind.SAVED_PHOTO to true, Push.Kind.NEARBY to true), on)
        assertTrue(ask)
        assertFalse(Push.parse(JSONObject("{}")).second)
    }
}
