// A tapped pin's tree page, grown out of its card on the map itself.
//
// ios Screens/TreeRise.swift (Hidde, 2026-12-09, "Ja, start verbouwing"; on
// Android 2026-12-10, "doe ze allemaal"). Google Maps' place card: the card is
// the foot of one surface that follows the finger up and becomes the page;
// pulled down, or its back arrow, or the system back, it goes back into the
// card. No pushed page from a pin's card any more; the live map stays under it.
//
// Pages opened anywhere else (a list, Discover, a link) are still pushed.

package app.ancienttrees.ui

import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.animation.core.animate
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.core.Spring
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.Stable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.nestedscroll.NestedScrollConnection
import androidx.compose.ui.input.nestedscroll.NestedScrollSource
import androidx.compose.ui.input.nestedscroll.nestedScroll
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.hideFromAccessibility
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.unit.Velocity
import androidx.compose.ui.unit.dp
import app.ancienttrees.feed.Tree
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.launch

/** Where the rising page stands (TreeRise.swift). Px from the top of the screen. */
@Stable
class TreeRise {
    /** The chosen tree, whose page is built under its card once the finger moves. */
    var tree by mutableStateOf<Tree?>(null)
    /** The page's top; null while it waits hidden. */
    var top by mutableStateOf<Float?>(null)
    /** The card's top as it stands, where every way down ends. */
    var cardTop by mutableFloatStateOf(0f)
    /** True once the page has reached the top: from then it takes touches. */
    var standing by mutableStateOf(false)
    /** On its way down: the tab bar comes back as the fall starts. */
    var falling by mutableStateOf(false)
    /** The page covers the map: the tab bar stays away while it does. */
    val covers: Boolean get() = top != null && !falling
    /** Bumped by every rise and fall, so an old fall never hides a new rise. */
    private var turn by mutableIntStateOf(0)

    /** From a swipe up on the card: the page's top under the finger (raw negative up). */
    fun follow(raw: Float) {
        if (standing) return
        top = maxOf(0f, cardTop + minOf(0f, raw))
    }

    /** Up to the top, from the card or from under the finger. */
    fun rise(scope: CoroutineScope) {
        val mine = ++turn
        falling = false
        val from = top ?: cardTop
        top = from
        scope.launch {
            animate(from, 0f, animationSpec = spring(dampingRatio = Spring.DampingRatioNoBouncy, stiffness = 420f)) { v, _ ->
                if (mine == turn) top = v
            }
            if (mine == turn) standing = true
        }
    }

    /** Down into the card, then hidden again. Eased out to a stop, no spring tail. */
    fun fall(scope: CoroutineScope, millis: Int = 300) {
        val mine = ++turn
        standing = false
        falling = true
        val from = top ?: return run { falling = false }
        scope.launch {
            animate(from, cardTop, animationSpec = tween(millis, easing = CubicBezierEasing(0.05f, 0.7f, 0.1f, 1f))) { v, _ ->
                if (mine == turn) top = v
            }
            if (mine == turn) { top = null; falling = false }
        }
    }

    /** At once: the tree went (another pin, a closed card). */
    fun reset() {
        turn++
        standing = false
        falling = false
        top = null
    }
}

/**
 * The page itself, over the map, its sheet and the chrome on it. [page] draws the
 * tree's page with [close] as its back arrow.
 */
@Composable
fun TreeRiseLayer(rise: TreeRise, backEnabled: Boolean = true, page: @Composable (tree: Tree, close: () -> Unit) -> Unit) {
    val tree = rise.tree ?: return
    val top = rise.top ?: return
    val scope = rememberCoroutineScope()
    val density = LocalDensity.current
    val close = { rise.fall(scope) }
    BackHandler(enabled = rise.standing && backEnabled) { close() }
    // 0 at the card, 1 sixty up: the page comes in over the card in its first 60 dp.
    val fade = with(density) { 60.dp.toPx() }
    val shown = ((rise.cardTop - top) / fade).coerceIn(0f, 1f)
    val round = with(density) { 40.dp.toPx() }
    val corner = 16.dp * minOf(1f, top / round)
    // THE PULL DOWN RIDES THE PAGE'S OWN SCROLL (TreeRise.swift ScrollPullHook): what
    // the page's list cannot scroll at its top moves the page instead.
    val pulling = remember { mutableStateOf(false) }
    val connection = remember(rise) {
        object : NestedScrollConnection {
            override fun onPreScroll(available: Offset, source: NestedScrollSource): Offset {
                if (!pulling.value || source != NestedScrollSource.UserInput) return Offset.Zero
                val now = (rise.top ?: 0f) + available.y
                if (now <= 0f) {
                    rise.top = 0f
                    pulling.value = false
                    return Offset(0f, available.y - now)
                }
                rise.top = now
                return available
            }

            override fun onPostScroll(consumed: Offset, available: Offset, source: NestedScrollSource): Offset {
                if (source != NestedScrollSource.UserInput || !rise.standing || available.y <= 0f) return Offset.Zero
                pulling.value = true
                rise.top = (rise.top ?: 0f) + available.y
                return available
            }

            override suspend fun onPreFling(available: Velocity): Velocity {
                if (!pulling.value) return Velocity.Zero
                pulling.value = false
                val y = rise.top ?: 0f
                if (CardSwipe.closes(dragDp = y / density.density, velocityDp = available.y / density.density)) {
                    rise.fall(scope, 280)
                } else {
                    val from = y
                    scope.launch { animate(from, 0f, animationSpec = spring(stiffness = 500f)) { v, _ -> if (rise.standing) rise.top = v } }
                }
                return available
            }
        }
    }
    Box(
        Modifier
            .fillMaxSize()
            .graphicsLayer {
                translationY = top
                alpha = shown
            }
            .shadow((10f * shown).dp, RoundedCornerShape(topStart = corner, topEnd = corner))
            .clip(RoundedCornerShape(topStart = corner, topEnd = corner))
            // Not standing: touches go to the card and the map under it.
            .then(if (!rise.standing) Modifier.semantics { hideFromAccessibility() } else Modifier)
            .nestedScroll(connection)
            .testTag("tree-rise"),
    ) {
        if (rise.standing || rise.top != null) page(tree, close)
    }
}
