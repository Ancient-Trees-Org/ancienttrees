package app.ancienttrees.ui

import android.provider.Settings
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.keyframes
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.foundation.text.TextAutoSize
import androidx.compose.material3.Icon
import androidx.compose.material3.LocalTextStyle
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R

/**
 * "First find" on a tree a person added that we put on the map: the iPhone's
 * FirstFindPill (CollectedTile.swift). Hidde, 2026-11-30, "Ja, bouw het",
 * design G2b; it was "Approved", which talked about our check rather than
 * their find. The moss capsule at the city pill's size (10 sp semibold, 3 by
 * 7 padding, 6 in from the tile's corner, CONVENTIONS.md 2026-11-12); only the
 * seal is gold with a white tick and glints now and then. CONVENTIONS.md
 * "First find". [large] is the size beside a tree's name; [feed] the Feed's, FeedPill's
 * 12 semibold and 9 by 5, so it matches the place pill below it (FirstFindPill(feed:)).
 * [oneLine] keeps a long language on one line beside the save on a Feed tile, a step smaller
 * (minimumScaleFactor on the iPhone).
 */
@Composable
fun FirstFindPill(modifier: Modifier = Modifier, large: Boolean = false, feed: Boolean = false, oneLine: Boolean = false) {
    val brand = Brand.colors
    val label = stringResource(R.string.profile_approved)
    Row(
        modifier
            .semantics(mergeDescendants = true) { contentDescription = label }
            .background(brand.moss, CircleShape)
            .padding(start = if (feed) 7.dp else if (large) 6.dp else 5.dp, end = if (feed) 9.dp else if (large) 8.dp else 7.dp,
                top = if (feed) 5.dp else if (large) 4.dp else 3.dp, bottom = if (feed) 5.dp else if (large) 4.dp else 3.dp),
        horizontalArrangement = Arrangement.spacedBy(if (feed || large) 4.dp else 3.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        FirstFindSeal(if (feed) 15.dp else if (large) 14.dp else 12.dp)
        if (oneLine) BasicText(label, maxLines = 1, softWrap = false,
            style = LocalTextStyle.current.merge(color = brand.onMoss, fontWeight = FontWeight.SemiBold, lineHeight = 12.sp),
            autoSize = TextAutoSize.StepBased(minFontSize = 8.sp, maxFontSize = 10.sp, stepSize = 0.25.sp))
        else Text(label, fontSize = if (feed) 12.sp else if (large) 11.sp else 10.sp, fontWeight = FontWeight.SemiBold,
            color = brand.onMoss, maxLines = 2, lineHeight = if (feed) 14.sp else if (large) 13.sp else 12.sp)
    }
}

/**
 * The gold seal with a white tick: a white disc behind the seal, whose tick is
 * cut out, so it shows white on any ground (FirstFindSeal on the iPhone). Every
 * 3.6 s it grows a little, turns 12 degrees and glows; still when the phone's
 * animations are off (Settings > Accessibility > Remove animations), as iOS
 * under Reduce Motion. An infinite transition, which the walks' idle wait
 * leaves out (Placeholder.kt).
 */
@Composable
fun FirstFindSeal(size: Dp, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    val context = LocalContext.current
    val still = remember {
        Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) == 0f
    }
    var scale = 1f
    var turn = 0f
    var glow = 0f
    if (!still) {
        val t = rememberInfiniteTransition(label = "first-find-glint")
        fun track(peak: Float) = infiniteRepeatable<Float>(
            keyframes {
                durationMillis = GLINT_MS
                0f at 0 using LinearEasing
                0f at 2000
                peak at 2500
                0f at 3000
            },
            RepeatMode.Restart,
        )
        val p by t.animateFloat(0f, 0f, track(1f), label = "glint")
        scale = 1f + 0.2f * p
        turn = 12f * p
        glow = 0.95f * p
    }
    val gold = brand.gold
    Box(
        modifier
            .size(size)
            .graphicsLayer { scaleX = scale; scaleY = scale; rotationZ = turn }
            .drawBehind {
                if (glow > 0f) drawCircle(
                    Brush.radialGradient(listOf(Color(0xFFFFDC80).copy(alpha = glow), Color.Transparent)),
                    radius = this.size.minDimension * 0.9f,
                )
            },
        contentAlignment = Alignment.Center,
    ) {
        Box(Modifier.size(size * 0.56f).background(Color.White, CircleShape))
        Icon(Sym.VerifiedFill, null, tint = gold, modifier = Modifier.size(size))
    }
}

private const val GLINT_MS = 3600
