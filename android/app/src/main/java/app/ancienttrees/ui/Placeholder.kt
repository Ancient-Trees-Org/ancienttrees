package app.ancienttrees.ui

import android.provider.Settings
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/**
 * A block that stands where server content will land, in its final shape:
 * the iPhone's Kit/Placeholder.swift LoadingBlock.
 *
 * CONVENTIONS.md "A row that loads from the server" (Hidde, 2026-11-29: "yes
 * build placeholder but benchmark how"). Airbnb's `dls-shimmer`: a pulse of the
 * block's own colour, full at 0%, 40% at 25%, full again by 80% and held; 1.3 s
 * a cycle; each next block 100 ms later. Still when the phone's animations are
 * off (Settings > Accessibility > Remove animations), as iOS under Reduce
 * Motion. The grey a photograph shows while it loads (surfaceMuted).
 */
@Composable
fun LoadingBlock(width: Dp, height: Dp, modifier: Modifier = Modifier, corner: Dp = 6.dp, index: Int = 0, circle: Boolean = false) {
    val context = LocalContext.current
    val still = remember {
        Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) == 0f
    }
    // An INFINITE animation's frame clock, not withFrameMillis: tests (ButtonWalk,
    // FlowWalk) wait for the app to be idle, and only this kind of endless loop is
    // left out of that wait (InfiniteAnimationPolicy). With the plain clock Discover
    // never went idle while a row was loading (2026-11-29).
    val ms by produceState(0L, still) {
        if (!still) while (true) androidx.compose.animation.core.withInfiniteAnimationFrameMillis { value = it }
    }
    Box(
        modifier
            .size(width, height)
            .alpha(if (still) 1f else LoadingPulse.at(ms - index * LoadingPulse.DELAY_MS))
            .clip(if (circle) CircleShape else RoundedCornerShape(corner))
            .background(Brand.colors.surfaceMuted),
    )
}

object LoadingPulse {
    const val CYCLE_MS = 1300L
    const val DELAY_MS = 100L

    /** Airbnb's keyframes: 1 at 0, 0.4 at 0.25, 1 at 0.8, held to 1. */
    fun at(ms: Long): Float {
        val p = (((ms % CYCLE_MS) + CYCLE_MS) % CYCLE_MS).toFloat() / CYCLE_MS
        return when {
            p < 0.25f -> 1f - 0.6f * (p / 0.25f)
            p < 0.8f -> 0.4f + 0.6f * ((p - 0.25f) / 0.55f)
            else -> 1f
        }
    }
}
