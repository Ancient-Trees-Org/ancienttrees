package app.ancienttrees.feed

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertSame
import org.junit.Test

class CataloguePreloadTest {
    /** Two asks at once: the second gets what the first brought and fetches nothing (2026-12-15). */
    @Test fun whoWaitedGetsWhatTheOneBeforeBrought() {
        val fresh = FeedParser.catalogue(
            """{"version":"new","trees":[{"id":"a1","name":"The Oak","species":"Pedunculate Oak (Quercus robur)","lat":52.1,"lng":5.2,
                "city":"Baarn","city_slug":"baarn","country":"Netherlands","story":"Old.","url":"/baarn/oak"}]}""",
            """{"version":"w","walks":[]}""", null, null,
        )
        assertEquals("new", fresh.version)
        CataloguePreload.keep(fresh)
        assertSame(fresh, CataloguePreload.newerThan("old"))
        assertSame(fresh, CataloguePreload.newerThan(null))
        assertNull("the newest is already on screen", CataloguePreload.newerThan("new"))
    }
}
