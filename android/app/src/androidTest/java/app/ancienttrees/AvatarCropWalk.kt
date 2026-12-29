// MOVE AND SCALE, after picking a profile picture (AvatarCropper.kt): Cancel keeps nothing,
// Choose puts the picture in the editor. Walked by nothing until 2026-12-29. -avatar-crop
// opens it on a photograph of ours; Save is never tapped. The iPhone's twin has the same
// name; how the picture follows the finger is AvatarCropTest's.

package app.ancienttrees

import android.content.Intent
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.After
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AvatarCropWalk {
    @get:Rule val rule = walkRule()
    private var scenario: ActivityScenario<MainActivity>? = null

    @After fun close() { scenario?.close() }

    private fun cropper() {
        open("-signed-in", "-tab=2", "-profile-edit", "-avatar-crop")
        rule.waitUntil(90_000) { there(hasTestTag("avatar-crop-choose")) }
    }

    @Test fun chooseKeepsThePicture() {
        cropper()
        tap(hasTestTag("avatar-crop-choose"))
        rule.waitUntil(10_000) { !there(hasTestTag("avatar-cropper")) && there(hasText("Change photo")) }
    }

    @Test fun cancelKeepsNothing() {
        cropper()
        tap(hasTestTag("avatar-crop-cancel"))
        rule.waitUntil(10_000) { !there(hasTestTag("avatar-cropper")) && there(hasText("Choose a photo")) }
    }

    private fun open(vararg args: String) {
        scenario = openApp(Intent(ApplicationProvider.getApplicationContext(), MainActivity::class.java)
            .putExtra("args", arrayOf("-no-wall", "-AppleLocale=en_NL", "-no-location-ask", "-no-cover", "-no-review-prompt") + args))
    }

    private fun there(m: SemanticsMatcher) = rule.onAllNodes(m).fetchSemanticsNodes().isNotEmpty()
    private fun tap(m: SemanticsMatcher) = rule.onAllNodes(m).onFirst().performClick()
}
