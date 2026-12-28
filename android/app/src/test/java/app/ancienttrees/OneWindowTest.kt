package app.ancienttrees

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Which start is handed to the app's own window (OneWindow.kt); OneWindowWalk does it for real. */
class OneWindowTest {
    private val view = "android.intent.action.VIEW"

    @Test fun a_link_inside_another_window_is_sent_home() = assertTrue(OneWindow.shouldSend(view, hasLink = true, isRoot = false, openElsewhere = false))

    /** Or it would send itself on for ever. */
    @Test fun a_link_that_started_the_app_stays() = assertFalse(OneWindow.shouldSend(view, hasLink = true, isRoot = true, openElsewhere = false))

    /** What opened the link closed itself, so this copy is the root of a window that is not ours. */
    @Test fun a_root_beside_the_apps_own_window_is_sent_home() =
        assertTrue(OneWindow.shouldSend(view, hasLink = true, isRoot = true, openElsewhere = true))

    @Test fun the_icon_is_left_alone() {
        assertFalse(OneWindow.shouldSend("android.intent.action.MAIN", hasLink = false, isRoot = false, openElsewhere = false))
        assertFalse(OneWindow.shouldSend("android.intent.action.MAIN", hasLink = false, isRoot = true, openElsewhere = true))
        assertFalse(OneWindow.shouldSend(null, hasLink = false, isRoot = false, openElsewhere = false))
    }
}
