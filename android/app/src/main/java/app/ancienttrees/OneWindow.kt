package app.ancienttrees

import android.app.Activity
import android.content.Intent

/**
 * ONE COPY OF THE APP (2026-12-28, PostHog, build 16). A mail app opens our link inside
 * its own window, and Chrome opens the one from its sign-in tab on top of the app, so
 * Android made a second MainActivity with an account of its own. The link signed that one
 * in; the first still stood on Check your email, and back in the app people typed a code
 * the link had already used: 8 of the 22 phones whose code was refused in two weeks. A
 * second copy also holds a second map in memory.
 *
 * So a link that did not start the app's own window is handed to that window: Android
 * brings it forward, clears what stands over it and gives the copy already there the link
 * (onNewIntent). Without one, the link starts it, as the root, and stops here. Only for
 * links: singleTask would do it too, but it also clears the camera and the photo picker
 * at a tap on the app's icon. OneWindowWalk.
 */
object OneWindow {
    /** True when the link went on to the app's own window and this copy is closing. */
    fun sendHome(activity: Activity): Boolean {
        val intent = activity.intent ?: return false
        if (!shouldSend(intent.action, intent.data != null, activity.isTaskRoot)) return false
        activity.startActivity(
            Intent(Intent.ACTION_VIEW, intent.data, activity, MainActivity::class.java).addFlags(
                Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP),
        )
        activity.finish()
        return true
    }

    internal fun shouldSend(action: String?, hasLink: Boolean, isRoot: Boolean): Boolean =
        action == Intent.ACTION_VIEW && hasLink && !isRoot
}
