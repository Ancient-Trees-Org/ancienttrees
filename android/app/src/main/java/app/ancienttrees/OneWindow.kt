package app.ancienttrees

import android.app.Activity
import android.app.ActivityManager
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
 *
 * What opened the link may close itself at once, and then this copy is the first of a
 * window that is not ours: Android calls it the root, so it stayed (release check of
 * build 18, 2026-12-28). So a root also looks whether the app's own window is open.
 */
object OneWindow {
    /** True when the link went on to the app's own window and this copy is closing. */
    fun sendHome(activity: Activity): Boolean {
        val intent = activity.intent ?: return false
        // Never sent on twice, whatever Android says about its windows.
        if (intent.getBooleanExtra(SENT, false)) return false
        if (!shouldSend(intent.action, intent.data != null, activity.isTaskRoot, openElsewhere(activity))) return false
        activity.startActivity(
            Intent(Intent.ACTION_VIEW, intent.data, activity, MainActivity::class.java).putExtra(SENT, true).addFlags(
                Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP),
        )
        activity.finish()
        return true
    }

    private const val SENT = "sent_home"

    /** The app's own window stands open and this copy is not in it. Android lists only the
     *  windows the app itself began, so the one a mail app began is never among them. */
    private fun openElsewhere(activity: Activity): Boolean = runCatching {
        activity.getSystemService(ActivityManager::class.java).appTasks.any {
            it.taskInfo.id != activity.taskId && it.taskInfo.baseActivity?.className == MainActivity::class.java.name
        }
    }.getOrDefault(false)

    internal fun shouldSend(action: String?, hasLink: Boolean, isRoot: Boolean, openElsewhere: Boolean): Boolean =
        action == Intent.ACTION_VIEW && hasLink && (!isRoot || openElsewhere)
}
