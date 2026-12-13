// A PHOTOGRAPH CHOSEN WHILE ANDROID ENDED US (2026-12-13). The gallery is
// another app (Android's documents UI, GalleryPick.kt), so while a person
// chooses a photo ours sits in the background, and on a phone short of memory
// Android ends it there (app_exit_abnormal "memory", 4 of 65 phones on build
// 13, never on screen). Android hands the chosen photo back to the app it
// starts again, but what it was for lived in plain `remember`: the sheet that
// opened the gallery was gone and the root's "for which tree" was null, so the
// photo was dropped and the person stood on the map with nothing. Same lesson
// as the camera (Collector.rescueShot), the library's half.
//
// So every gallery pick goes through the root's one launcher, which is always
// composed, and what it is for is this small record in Android's saved state
// (the same bundle that keeps the tab and the open page, Pages.kt navSaver).
// The photo itself is never kept: it stays where it is, in the phone's gallery.
// When the sheet that asked is still open, the photos go back to it; when the
// app was started again, the add flow opens at the photo, for the same tree.

package app.ancienttrees.ui

import androidx.compose.runtime.saveable.listSaver
import app.ancienttrees.feed.Here

data class PendingPick(
    val about: String? = null,
    val knownTree: String? = null,
    val addsPhoto: Boolean = false,
    val droppedLat: Double? = null,
    val droppedLng: Double? = null,
) {
    /** The add flow that opens with the photos when the sheet that asked is gone. */
    fun start(
        picked: app.ancienttrees.account.Collector.Picked,
        more: List<ByteArray>,
        months: List<Int?>,
    ): CollectStart = CollectStart(
        about = about,
        addsPhoto = addsPhoto,
        knownTree = knownTree,
        pickedIn = picked,
        pickedMore = more,
        pickedMoreMonths = months,
        droppedAt = if (droppedLat != null && droppedLng != null) Here(droppedLat, droppedLng) else null,
    )

    companion object {
        fun of(start: CollectStart) = PendingPick(
            about = start.about,
            knownTree = start.knownTree,
            addsPhoto = start.addsPhoto,
            droppedLat = start.droppedAt?.lat,
            droppedLng = start.droppedAt?.lng,
        )

        fun toList(p: PendingPick): List<Any?> =
            listOf(p.about, p.knownTree, p.addsPhoto, p.droppedLat, p.droppedLng)

        fun fromList(l: List<Any?>): PendingPick = PendingPick(
            about = l.getOrNull(0) as String?,
            knownTree = l.getOrNull(1) as String?,
            addsPhoto = l.getOrNull(2) as Boolean? ?: false,
            droppedLat = l.getOrNull(3) as Double?,
            droppedLng = l.getOrNull(4) as Double?,
        )

        /** For rememberSaveable; `null` (nothing being chosen) saves as nothing. */
        val saver = listSaver<PendingPick?, Any?>(
            save = { it?.let(::toList) ?: emptyList() },
            restore = { if (it.isEmpty()) null else fromList(it) },
        )
    }
}
