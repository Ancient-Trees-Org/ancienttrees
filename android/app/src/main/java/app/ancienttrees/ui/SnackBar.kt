// THE ONE-LINE CONFIRMATION at the bottom of the screen, ported from the iPhone's
// SnackBar (Screens/SaveHeart.swift) and Navigator.Snack (Hidde, 2026-10-10: "when
// pressing the bookmark sign a confirmation ... this tree was added to want to
// visit list would be nice"). Airbnb's "Saved to ...", Material's acknowledgement:
// one line, non-modal, gone by itself (four seconds, ten with an action), at most one action.
// Removing something you can get back is done at once and offers Undo.

package app.ancienttrees.ui

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.defaultMinSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.animation.core.tween
import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.delay

/** What the bar says and what its one action does (Navigator.Snack). */
data class Snack(
    val text: String,
    val icon: ImageVector = Sym.BookmarkFill,
    /** "View": My trees on Want to visit. */
    val onView: (() -> Unit)? = null,
    /** "Undo": puts back what was just removed. */
    val onUndo: (() -> Unit)? = null,
    /** Undo is the only way back (a deleted note, a collected tree's first day): it stays longer. */
    val onlyWayBack: Boolean = false,
    val id: Long = System.nanoTime(),
)

/** How long a snack stays before the accessibility stretch (Navigator.Snack.seconds):
 *  4 s, and 10 s when its Undo is the only way back. */
fun snackMillis(s: Snack): Long = if (s.onlyWayBack) 10_000L else 4_000L

/** Any screen posts a snack through this; the app root draws it. */
/** How tall a tapped pin's card stands, per tab (0 the map, 2 the profile's map), and
 *  nothing while no pin is chosen: the bar stands above it (Hidde, 2026-12-24: it
 *  covered the card and the bookmark just tapped; RootSnackLift). In pixels. */
val pinCardHeight = androidx.compose.runtime.mutableStateMapOf<Int, Int>()

/** The bar is up: over a pin's card the location button steps aside for it. */
var snackUp by mutableStateOf(false)

/** 16 above a pin's card, the margin at its sides, from the system bar's top. [card]
 *  includes the 14 its shadow has on top; under it lie TreePlaceBody's point and the
 *  bar's depth + 8 (MapSheet), and on the map tab the 9 more its header keeps ([under]). */
@Composable
fun snackLiftAbove(card: Dp, under: Dp = 0.dp): Dp = card - 14.dp + 1.dp + TabBar.floatDepth + 8.dp + 16.dp + under

val LocalSnack = compositionLocalOf<(Snack) -> Unit> { {} }

/** SwiftUI's .easeIn. */
private val EaseIn = CubicBezierEasing(0.42f, 0f, 1f, 1f)

val SignedInIcon: ImageVector = Sym.CheckCircleFill

@Composable
fun SnackBar(snack: Snack?, lift: Dp, viewLabel: String, undoLabel: String, dismiss: () -> Unit, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    val a11y = androidx.compose.ui.platform.LocalAccessibilityManager.current
    androidx.compose.runtime.SideEffect { snackUp = snack != null }
    LaunchedEffect(snack?.id) {
        if (snack == null) return@LaunchedEffect
        // Four seconds, ten when Undo is the only way back (2026-12-23, the iPhone's
        // Navigator.Snack.seconds). Android's accessibility manager stretches it for
        // a person who asked for more time (TalkBack: until answered), as
        // Compose's own SnackbarHost does.
        val ms = snackMillis(snack)
        val wait = a11y?.calculateRecommendedTimeoutMillis(
            ms, containsIcons = true, containsText = true,
            containsControls = snack.onUndo != null || snack.onView != null) ?: ms
        if (wait == Long.MAX_VALUE) return@LaunchedEffect
        delay(wait)
        dismiss()
    }
    // The last one stays drawn while it leaves, so the exit is seen (it vanished).
    var last by remember { mutableStateOf(snack) }
    if (snack != null) last = snack
    // SaveHeart.swift: .move(edge: .bottom) with .opacity; in 0.2 s ease-out,
    // out 0.2 s ease-in after four seconds.
    AnimatedVisibility(
        visible = snack != null,
        enter = slideInVertically(tween(200, easing = Motion.EaseOut)) { it } + fadeIn(tween(200, easing = Motion.EaseOut)),
        exit = slideOutVertically(tween(200, easing = EaseIn)) { it } + fadeOut(tween(200, easing = EaseIn)),
        modifier = modifier,
    ) {
        val s = last ?: return@AnimatedVisibility
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(12.dp),
            modifier = Modifier
                .padding(horizontal = 16.dp)
                .padding(bottom = lift)
                .fillMaxWidth()
                .testTag("snack")
                .defaultMinSize(minHeight = 52.dp)
                .shadow(14.dp, RoundedCornerShape(14.dp), ambientColor = Color.Black.copy(alpha = 0.16f), spotColor = Color.Black.copy(alpha = 0.16f))
                .background(brand.surface, RoundedCornerShape(14.dp))
                .border(1.dp, brand.hairline, RoundedCornerShape(14.dp))
                .padding(start = 16.dp, end = 8.dp)
                // Two lines (German, large text) keep their air.
                .padding(vertical = 6.dp),
        ) {
            Icon(s.icon, null, tint = brand.moss, modifier = Modifier.size(20.dp))
            Text(s.text, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 2, modifier = Modifier.weight(1f))
            s.onUndo?.let { undo ->
                SnackAction(undoLabel, "snack-undo") { dismiss(); undo() }
            }
            s.onView?.let { view ->
                SnackAction(viewLabel, "snack-view") { dismiss(); view() }
            }
        }
    }
}

@Composable
private fun SnackAction(label: String, tag: String, onClick: () -> Unit) {
    Box(
        contentAlignment = Alignment.Center,
        modifier = Modifier.defaultMinSize(minWidth = 44.dp, minHeight = 44.dp).clickable(onClick = onClick).padding(horizontal = 8.dp).testTag(tag),
    ) {
        Text(label, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = Brand.colors.moss)
    }
}

