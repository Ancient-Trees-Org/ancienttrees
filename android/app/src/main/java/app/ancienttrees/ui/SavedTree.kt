// THE CARD TO SHARE, OVER YOUR OWN TREES (Screens/SavedTreeSheet.swift; Hidde,
// 2026-12-30: "your profile at the background of that overlay ... not the editing
// screen of the tree"). The root has closed the draft's page and gone to your trees.
package app.ancienttrees.ui

import android.graphics.BitmapFactory
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.account.Collector
import app.ancienttrees.account.Measure
import app.ancienttrees.account.MyTrees
import app.ancienttrees.account.Push
import app.ancienttrees.feed.Catalogue
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/** "Nara, Japan" under the name, or the species where nobody could name the place. */
private fun placeLine(d: Collector.Draft, catalogue: Catalogue): String? =
    minePlace(catalogue, d.lat, d.lng)?.let { p -> ShareCard.place(p.first, catalogue.trees.firstOrNull { it.citySlug == p.second }?.country) }
        ?: d.species?.substringBefore("(")?.trim()?.ifEmpty { null }

/** The link and the card beside it (OwnTree's share); false when the link did not come. */
suspend fun shareSaved(context: android.content.Context, d: Collector.Draft, mine: MyTrees, catalogue: Catalogue): Boolean {
    val url = mine.publish(d.id) ?: return false
    Measure.event("share_tapped", mapOf("where" to "your_photo"))
    ShareCard.send(context, d.jpeg?.takeIf { it.size > 1 }, d.name, place = placeLine(d, catalogue), words = url, species = d.species, evenWithout = true)
    return true
}

@Composable
fun SavedTreeSheet(d: Collector.Draft, catalogue: Catalogue, onDone: () -> Unit, onShare: () -> Unit) {
    val context = LocalContext.current
    val place = remember(d.id, catalogue) { placeLine(d, catalogue) }
    val card by produceState<android.graphics.Bitmap?>(null, d.id) {
        value = withContext(Dispatchers.Default) {
            runCatching {
                ShareCard.render(context, d.jpeg?.takeIf { it.size > 1 }?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }, d.name, place, d.species)
            }.getOrNull()
        }
    }
    // Put away without sharing: the question about hearing when this tree is on the
    // map (account/Push.kt Why).
    fun putAway() { onDone(); Push.did(Push.Why.ADDED, d.name) }
    BrandSheet(
        title = stringResource(R.string.cf_added_title),
        onDismiss = { putAway() },
        buttons = listOf(
            // Done in green, Share grey: a reader took Share for the save (Hidde, 2026-12-29).
            SheetButton(stringResource(R.string.cf_done), SheetKind.PRIMARY, tag = "saved-done") { putAway() },
            SheetButton(stringResource(R.string.cf_share_yours), SheetKind.SECONDARY, Sym.ShareSemibold, tag = "saved-share") { onDone(); onShare() },
        ),
        extra = {
            // Small enough that the new tree shows on your page above it (SavedTreeSheet.swift).
            val tall = 220.dp
            Box(Modifier.padding(top = 18.dp).height(tall), contentAlignment = Alignment.Center) {
                card?.let {
                    Image(it.asImageBitmap(), null, contentScale = ContentScale.Fit,
                        modifier = Modifier.height(tall).shadow(10.dp, RoundedCornerShape(18.dp)).clip(RoundedCornerShape(18.dp)).testTag("saved-card"))
                }
            }
            // What happens next (Hidde, 2026-12-14).
            Text(
                stringResource(R.string.ot_added_next), fontSize = 15.sp, color = Brand.colors.ink, textAlign = TextAlign.Center,
                modifier = Modifier.fillMaxWidth().padding(top = 14.dp).testTag("saved-next"),
            )
        },
    )
}
