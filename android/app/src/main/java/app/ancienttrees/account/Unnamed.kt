package app.ancienttrees.account

import android.content.Context
import app.ancienttrees.R

/**
 * The words a tree without a name of its own is shown by, in the phone's language.
 * Read where the rows are parsed (MyTrees, Profiles), away from any screen, so
 * MainActivity sets them once at launch; the English stands until then.
 */
object Unnamed {
    @Volatile var photographed: String = "A tree you photographed"
        private set
    @Volatile var aTree: String = "A tree"
        private set

    fun load(context: Context) {
        photographed = context.getString(R.string.own_unnamed_photographed)
        aTree = context.getString(R.string.shared_a_tree)
    }
}
