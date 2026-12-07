package app.ancienttrees.ui

import app.ancienttrees.feed.ViewBox
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/**
 * Android ends the app in the background when it needs the memory (142 times on 53
 * of 228 Android phones in 30 days, 2026-12-07, most often right after a pin or a tree
 * was opened). The tab, every tab's pages, the chosen tree and the map's view go into
 * Android's saved state and come back the same.
 */
class RestoreAfterKillTest {
    @Test fun everyPageComesBack() {
        val pages = listOf(
            Page.TreePage("lis_004"),
            Page.Mine("a1b2"),
            Page.Shared("s9"),
            Page.Species("Pedunculate Oak"),
            Page.TreeMap("lon_057"),
            Page.Settings,
            Page.Privacy,
            Page.Person("00000000-0000-0000-0000-000000000001"),
            Page.People(PeopleSource.FOLLOWERS, "u1"),
            Page.People(PeopleSource.SEARCH, null),
            Page.Discover(DiscoverPage.Collection("lisbon-walk")),
            Page.Discover(DiscoverPage.Index(IndexKind.OLDEST)),
            Page.Discover(DiscoverPage.Visitors),
            Page.Discover(DiscoverPage.Activity),
        )
        for (p in pages) assertEquals(p, decodePage(encodePage(p)!!))
    }

    @Test fun theTabAndItsStacksComeBack() {
        val nav = Nav(0)
        nav.push(Page.TreePage("lis_004"), onTab = 0)
        nav.push(Page.Species("Cork Oak"), onTab = 0)
        nav.push(Page.Discover(DiscoverPage.Index(IndexKind.CITIES)), onTab = 1)
        nav.push(Page.TreePage("prt_001"), onTab = 1)
        nav.push(Page.Settings, onTab = 2)
        nav.tab = 1
        val back = Nav.fromSaved(nav.toSaved(), fallbackTab = 0)
        assertEquals(1, back.tab)
        for (i in 0 until 5) assertEquals(nav.stacks[i].map { it.page }, back.stacks[i].map { it.page })
    }

    @Test fun aFeedPostIsLeftOutAndThePageUnderItStays() {
        val nav = Nav(4)
        nav.push(Page.Person("u2"), onTab = 4)
        val post = app.ancienttrees.account.FeedPosts.Post(
            key = "k", kind = "photo", treeId = null, treeName = "Oak", place = "Bath", url = "",
            latitude = null, longitude = null, photoUrl = null, photoW = null, photoH = null,
            publishedAt = "2026-12-07", authorName = null, authorAvatar = null, authorId = null,
        )
        nav.push(Page.FeedTree(post), onTab = 4)
        val back = Nav.fromSaved(nav.toSaved(), fallbackTab = 0)
        assertEquals(listOf<Page>(Page.Person("u2")), back.stacks[4].map { it.page })
    }

    @Test fun nonsenseFallsBackToAFreshStart() {
        val back = Nav.fromSaved(listOf("3", "junk", "tree\u001E"), fallbackTab = 0)
        assertEquals(0, back.tab)   // 3 is the camera, never a tab
        assertEquals(0, back.stacks.sumOf { it.size })
        assertEquals(2, Nav.fromSaved(emptyList(), fallbackTab = 2).tab)
    }

    @Test fun theMapsViewComesBack() {
        val b = ViewBox(38.70, -9.16, 38.73, -9.12)
        assertEquals(b, MapRestore.box(MapRestore.list(b)))
        assertNull(MapRestore.box(listOf(1.0, 2.0)))
        assertNull(MapRestore.box(listOf(50.0, 4.0, 40.0, 5.0)))
        assertNull(MapRestore.box(listOf(Double.NaN, 4.0, 40.0, 5.0)))
    }
}
