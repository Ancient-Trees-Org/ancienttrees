// The photograph, full screen, ported from ios Kit/PhotoViewer.swift (Hidde,
// 2026-09-03: the picture opens at its original size, on web and in the app).
// Black, the picture fitted; pinch or double tap to zoom (the original file is
// fetched once you zoom past 1.2), drag down to close, swipe sideways for the
// next photograph; a tap hides and shows the chrome: the cross top right, and at
// the foot "2 of 5" and the credit.

package app.ancienttrees.ui

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.awaitEachGesture
import androidx.compose.foundation.gestures.awaitFirstDown
import androidx.compose.foundation.gestures.calculatePan
import androidx.compose.foundation.gestures.calculateZoom
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.navigationBarsIgnoringVisibility
import androidx.compose.foundation.layout.statusBarsIgnoringVisibility
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.statusBarsIgnoringVisibility
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.animation.core.tween
import androidx.compose.foundation.layout.BoxWithConstraints
import kotlinx.coroutines.launch
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.input.pointer.positionChange
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.feed.Photo
import kotlin.math.abs

/**
 * How far a magnified photograph may be moved: PhotoViewer.swift's `PanBounds`,
 * the same arithmetic (Hidde, 2026-12-14: "alle kanten opschuiven tot je m
 * kwijt bent en een zwart scherm heb"). Apple Photos' and Google Photos' way:
 * the picture's edge stops at the screen's edge, past it only rubber that stays
 * under one screen, and it springs back to the edge on release.
 */
object PanBounds {
    /** The picture fitted into the box; an unknown picture is taken as the box. */
    fun fitted(imgW: Float, imgH: Float, boxW: Float, boxH: Float): Pair<Float, Float> {
        if (imgW <= 0f || imgH <= 0f || boxW <= 0f || boxH <= 0f) return boxW to boxH
        val s = minOf(boxW / imgW, boxH / imgH)
        return imgW * s to imgH * s
    }

    fun limit(imgW: Float, imgH: Float, boxW: Float, boxH: Float, scale: Float): Offset {
        val (fw, fh) = fitted(imgW, imgH, boxW, boxH)
        return Offset(maxOf(0f, (fw * scale - boxW) / 2f), maxOf(0f, (fh * scale - boxH) / 2f))
    }

    fun clamp(o: Offset, l: Offset) = Offset(o.x.coerceIn(-l.x, l.x), o.y.coerceIn(-l.y, l.y))

    /** UIScrollView's rubber band, (1 - 1 / (x * 0.55 / d + 1)) * d. */
    fun rubber(o: Offset, l: Offset, boxW: Float, boxH: Float): Offset {
        fun band(v: Float, lim: Float, d: Float): Float {
            val over = abs(v) - lim
            if (over <= 0f || d <= 0f) return v
            val eased = (1f - 1f / (over * 0.55f / d + 1f)) * d
            return (if (v < 0f) -1f else 1f) * (lim + eased)
        }
        return Offset(band(o.x, l.x, boxW), band(o.y, l.y, boxH))
    }
}

/**
 * PINCH THE PHOTOGRAPH WHERE IT STANDS (a reader, 2026-12-18, asked for photographs
 * you can zoom, while the full-screen viewer had it all along). Instagram's pinch on
 * a photo in the feed; CONVENTIONS.md "Pinching a photograph on its page". Spreading
 * two fingers opens the viewer, already magnified; a tap still opens it whole.
 * PhotoViewer.swift `HeroPinch` is the same number.
 */
internal object HeroPinch {
    /** Spread this far before it counts, so two resting fingers open nothing. */
    const val OPENS_AT = 1.1f
    fun opens(magnification: Float): Boolean = magnification >= OPENS_AT
}

/** As far as a double tap magnifies, and a pinch on the page opens. */
private const val DOUBLE_TAP_ZOOM = 2.5f

/** Runs once per pinch, the moment it counts as one (PhotoViewer.swift opensOnPinch). */
internal fun Modifier.opensOnPinch(key: Any?, open: () -> Unit): Modifier = pointerInput(key) {
    awaitEachGesture {
        // Initial pass: a second finger is ours before the pager or the page scroll
        // takes it; one finger is never touched, so a swipe and a tap stay theirs.
        awaitFirstDown(requireUnconsumed = false, pass = androidx.compose.ui.input.pointer.PointerEventPass.Initial)
        var spread = 1f
        var fired = false
        do {
            val event = awaitPointerEvent(androidx.compose.ui.input.pointer.PointerEventPass.Initial)
            if (event.changes.count { it.pressed } > 1 || fired) {
                spread *= event.calculateZoom()
                if (!fired && HeroPinch.opens(spread)) { fired = true; open() }
                event.changes.forEach { it.consume() }
            }
        } while (event.changes.any { it.pressed })
    }
}

@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
@Composable
fun PhotoViewer(
    photos: List<Photo>,
    startAt: Int,
    /** Your own photograph (Kit/PhotoViewer.swift onDelete): a trash beside the X, asked first. */
    onDelete: ((Int) -> Unit)? = null,
    /** Who sent each visitor's photograph, by Photo.by (Kit/PhotoViewer.swift authors); empty elsewhere. */
    authors: Map<String, app.ancienttrees.account.PhotoAuthors.Row> = emptyMap(),
    /** The tree's page, shared from beside the X (Kit/PhotoViewer.swift shareURL; Hidde,
     *  2026-11-24: Google Maps' and Airbnb's viewers carry one). Null: no button. */
    onShare: (() -> Unit)? = null,
    /** Told which picture is on screen as you page, so the page behind shows the same
     *  one when the viewer closes (Kit/PhotoViewer.swift onPage; walk 2026-11-25: closed
     *  on 2 of 4, the tree page was back on 1). Apple Photos and Airbnb's gallery do. */
    onPage: ((Int) -> Unit)? = null,
    /** Opened by a pinch on the page's own photograph: already magnified (Kit/PhotoViewer.swift startZoomed). */
    startZoomed: Boolean = false,
    onClose: () -> Unit,
) {
    if (photos.isEmpty()) return
    var confirmingDelete by remember { mutableStateOf(false) }
    // A FULL-SCREEN COVER, as .fullScreenCover (TreeDetail.swift:577-585): it slides
    // up from the bottom over the page, and down again however it is closed.
    val scope = androidx.compose.runtime.rememberCoroutineScope()
    val rise = remember { androidx.compose.animation.core.Animatable(0f) }
    var closing by remember { mutableStateOf(false) }
    fun close() {
        if (closing) return
        closing = true
        scope.launch {
            rise.animateTo(0f, Motion.push())
            onClose()
        }
    }
    // In the app's own window, not a Dialog: a Dialog is a second window that
    // appears late, so its first half-second of motion was never seen.
    Box(Modifier.fillMaxSize()) {
        BackHandler { close() }
        // .statusBarHidden(): the photograph has the whole screen, for as long as it is open.
        val view = androidx.compose.ui.platform.LocalView.current
        androidx.compose.runtime.DisposableEffect(Unit) {
            val w = (view.context as? android.app.Activity)?.window
            val bars = w?.let { androidx.core.view.WindowCompat.getInsetsController(it, view) }
            bars?.hide(androidx.core.view.WindowInsetsCompat.Type.statusBars())
            onDispose { bars?.show(androidx.core.view.WindowInsetsCompat.Type.statusBars()) }
        }
        androidx.compose.runtime.LaunchedEffect(Unit) { rise.animateTo(1f, Motion.push()) }
        var at by remember { mutableIntStateOf(startAt.coerceIn(0, photos.size - 1)) }
        LaunchedEffect(at) { onPage?.invoke(at) }
        var scale by remember { mutableFloatStateOf(if (startZoomed) DOUBLE_TAP_ZOOM else 1f) }
        var offset by remember { mutableStateOf(Offset.Zero) }
        var dragDown by remember { mutableFloatStateOf(0f) }
        var chrome by remember { mutableStateOf(true) }
        var wantsOriginal by remember { mutableStateOf(startZoomed) }
        // How far the row of pictures follows the finger sideways (PhotoViewer.swift
        // `swipe`, 2026-11-26: "Je verwacht dat het gewoon opzij swipet").
        var swipe by remember { mutableFloatStateOf(0f) }
        // PhotoViewer.swift's timings: snap back 0.2 s ease-out, double-tap zoom
        // 0.2 s ease-in-out, a page 0.18 s ease-in-out, the chrome 0.15 s.
        fun snapBack() {
            scope.launch {
                androidx.compose.animation.core.animate(dragDown, 0f, animationSpec = tween(200, easing = Motion.EaseOut)) { v, _ -> dragDown = v }
            }
        }
        fun zoomTo(target: Float) {
            val from = scale
            val fromOffset = offset
            scope.launch {
                androidx.compose.animation.core.animate(0f, 1f, animationSpec = tween(200, easing = Motion.EaseInOut)) { f, _ ->
                    scale = from + (target - from) * f
                    if (target == 1f) offset = fromOffset * (1f - f)
                }
            }
        }
        fun reset() {
            scale = 1f; offset = Offset.Zero
        }
        fun page(by: Int) {
            if (photos.size < 2) return
            reset()
            wantsOriginal = false
            at = ((at + by) % photos.size + photos.size) % photos.size
        }
        val shown = photos[at.coerceIn(0, photos.size - 1)]
        // The picture on screen, from the memory RemoteImage drew it from;
        // until it lands PanBounds bounds by the screen.
        fun panLimit(boxW: Float, boxH: Float): Offset {
            val b = (if (wantsOriginal) cachedImage(shown.url) else null) ?: cachedImage(shown.full)
            return PanBounds.limit(b?.width?.toFloat() ?: 0f, b?.height?.toFloat() ?: 0f, boxW, boxH, scale)
        }
        BoxWithConstraints(
            Modifier
                .fillMaxSize()
                .graphicsLayer { translationY = (1f - rise.value) * size.height }
                .background(Color.Black.copy(alpha = 1f - minOf(dragDown / 400f, 0.6f))),
        ) {
            val viewW = constraints.maxWidth.toFloat()
            Box(
                Modifier
                    .fillMaxSize()
                    .pointerInput(at, photos.size) {
                        detectTapGestures(
                            onDoubleTap = {
                                if (scale > 1f) zoomTo(1f) else { zoomTo(DOUBLE_TAP_ZOOM); wantsOriginal = true }
                            },
                            onTap = { chrome = !chrome },
                        )
                    }
                    .pointerInput(at, photos.size) {
                        awaitEachGesture {
                            awaitFirstDown(requireUnconsumed = false)
                            var total = Offset.Zero
                            var pinched = false
                            do {
                                val event = awaitPointerEvent()
                                val zoom = event.calculateZoom()
                                val pan = event.calculatePan()
                                if (event.changes.size > 1 || zoom != 1f) {
                                    pinched = true
                                    scale = (scale * zoom).coerceIn(1f, 6f)
                                }
                                if (scale > 1f) {
                                    // Bounded by the picture's own edge (PanBounds): a
                                    // pinch out pulls it back in, a drag past the edge
                                    // only stretches.
                                    val l = panLimit(size.width.toFloat(), size.height.toFloat())
                                    offset = if (zoom != 1f) PanBounds.clamp(offset + pan, l)
                                        else PanBounds.rubber(offset + pan, l, size.width.toFloat(), size.height.toFloat())
                                } else if (!pinched) {
                                    total += pan
                                    if (abs(total.x) > abs(total.y)) {
                                        dragDown = 0f
                                        if (photos.size > 1) swipe = total.x
                                    } else {
                                        swipe = 0f
                                        dragDown = maxOf(0f, total.y)
                                    }
                                }
                                if (scale > 1f || pinched) event.changes.forEach { if (it.positionChange() != Offset.Zero) it.consume() }
                            } while (event.changes.any { it.pressed })
                            if (scale > 1f) {
                                // Back to the edge, the way a scroll view springs (0.3 s, as on iOS).
                                val edge = PanBounds.clamp(offset, panLimit(size.width.toFloat(), size.height.toFloat()))
                                if (edge != offset) {
                                    val from = offset
                                    scope.launch {
                                        androidx.compose.animation.core.animate(0f, 1f, animationSpec = tween(300, easing = Motion.EaseOut)) { f, _ ->
                                            offset = from + (edge - from) * f
                                        }
                                    }
                                }
                            }
                            if (pinched) {
                                if (scale > 1.2f) wantsOriginal = true
                                if (scale <= 1f) reset()
                            } else if (scale <= 1f) {
                                val w = size.width.toFloat()
                                when {
                                    abs(total.x) > abs(total.y) && abs(total.x) > w * 0.25f && photos.size > 1 -> {
                                        // The neighbour slides in, then becomes the picture.
                                        val by = if (total.x < 0) 1 else -1
                                        scope.launch {
                                            androidx.compose.animation.core.animate(swipe, if (by == 1) -w else w,
                                                animationSpec = tween(220, easing = Motion.EaseOut)) { v, _ -> swipe = v }
                                            page(by)
                                            swipe = 0f
                                        }
                                    }
                                    abs(total.x) > abs(total.y) -> scope.launch {
                                        androidx.compose.animation.core.animate(swipe, 0f, animationSpec = tween(200, easing = Motion.EaseOut)) { v, _ -> swipe = v }
                                    }
                                    // Down far enough: the cover goes down from where the finger left it.
                                    total.y > 90 * density -> close()
                                    else -> snapBack()
                                }
                            }
                        }
                    },
            ) {
                val layer = Modifier.fillMaxSize().graphicsLayer {
                    scaleX = scale
                    scaleY = scale
                    translationX = offset.x
                    translationY = offset.y + dragDown
                }
                // The neighbours beside the picture, the row following the finger.
                val wpx = viewW
                if (photos.size > 1) for (k in listOf(-1, 1)) {
                    val n = photos[((at + k) % photos.size + photos.size) % photos.size]
                    RemoteImage(n.full, null, Modifier.fillMaxSize().graphicsLayer { translationX = k * wpx + swipe }, fit = true)
                }
                run {
                    // The list can shrink while a slide still holds the old page
                    // (crash 2026-11-25: Index 3 out of bounds for length 3).
                    val i = at
                    val p = photos[i.coerceIn(0, photos.size - 1)]
                    Box(Modifier.fillMaxSize().graphicsLayer { translationX = swipe }) {
                        // Until it lands: the white spinner on black (TreePhoto's ProgressView().tint(.white)).
                        RemoteImage(p.full, null, layer, fit = true, fallback = {
                            Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                                androidx.compose.material3.CircularProgressIndicator(color = Color.White, strokeWidth = 2.dp, modifier = Modifier.size(28.dp))
                            }
                        })
                        if (wantsOriginal && i == at) RemoteImage(p.url, null, layer, fit = true, placeholder = false)
                    }
                }
            }
            androidx.compose.animation.AnimatedVisibility(
                visible = chrome,
                enter = androidx.compose.animation.fadeIn(tween(150, easing = Motion.EaseInOut)),
                exit = androidx.compose.animation.fadeOut(tween(150, easing = Motion.EaseInOut)),
                modifier = Modifier.fillMaxSize(),
            ) { Box(Modifier.fillMaxSize()) {
                val close = stringResource(R.string.close)
                if (onDelete != null) {
                    // Google Maps' "Delete this photo" on a picture of your own, beside the X.
                    val label = stringResource(R.string.photo_delete)
                    Box(
                        contentAlignment = Alignment.Center,
                        modifier = Modifier
                            .align(Alignment.TopEnd)
                            .windowInsetsPadding(WindowInsets.statusBarsIgnoringVisibility)
                            .padding(end = 60.dp)
                            .size(44.dp)
                            .clip(CircleShape)
                            .clickable(role = Role.Button) { confirmingDelete = true }
                            .background(Color.Black.copy(alpha = 0.45f), CircleShape)
                            .semantics { contentDescription = label }
                            .testTag("photo-delete"),
                    ) {
                        Icon(Sym.Delete, null, tint = Color.White, modifier = Modifier.size(20.dp))
                    }
                }
                if (onShare != null) {
                    // Share the tree's page, beside the X; Android's own share glyph
                    // (Airbnb's line: system signs take the platform's form).
                    val label = stringResource(R.string.share_tree)
                    Box(
                        contentAlignment = Alignment.Center,
                        modifier = Modifier
                            .align(Alignment.TopEnd)
                            .windowInsetsPadding(WindowInsets.statusBarsIgnoringVisibility)
                            .padding(end = if (onDelete != null) 112.dp else 60.dp)
                            .size(44.dp)
                            .clip(CircleShape)
                            .clickable(role = Role.Button) { onShare() }
                            .background(Color.Black.copy(alpha = 0.45f), CircleShape)
                            .semantics { contentDescription = label }
                            .testTag("photo-share"),
                    ) {
                        Icon(Sym.Share, null, tint = Color.White, modifier = Modifier.size(20.dp))
                    }
                }
                Box(
                    contentAlignment = Alignment.Center,
                    modifier = Modifier
                        .align(Alignment.TopEnd)
                        // Below the status bar even while it is hidden: the iPhone keeps the
                        // close X under the island (review 2026-11-11, row 59); statusBarsPadding
                        // is 0 once the bar is hidden, which put it in the corner.
                        .windowInsetsPadding(WindowInsets.statusBarsIgnoringVisibility)
                        .padding(horizontal = 8.dp)
                        .size(44.dp)
                        .clip(CircleShape)
                        .clickable(role = Role.Button) { close() }
                        // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
                        .background(Color.Black.copy(alpha = 0.45f), CircleShape)
                        .semantics { contentDescription = close }
                        .testTag("photo-close"),
                ) {
                    Icon(Sym.Close, null, tint = Color.White, modifier = Modifier.size(20.dp))
                }
                Column(
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(6.dp),
                    // Above where the navigation bar would be, hidden or not, as the
                    // iPhone's credit keeps 16 above its home indicator (11 off).
                    modifier = Modifier.align(Alignment.BottomCenter).fillMaxWidth()
                        .windowInsetsPadding(androidx.compose.foundation.layout.WindowInsets.navigationBarsIgnoringVisibility)
                        .padding(bottom = 16.dp),
                ) {
                    if (photos.size > 1) {
                        Text(
                            stringResource(R.string.photo_count, at + 1, photos.size),
                            fontSize = 11.sp,
                            fontWeight = FontWeight.SemiBold,
                            color = Color.White.copy(alpha = 0.9f),
                        )
                    }
                    val credit = shown.credit
                    val author = shown.by?.let { authors[it] }
                    // The byline first: a visitor's photograph also carries a licence
                    // line, which used to win and hid the name, time and heart
                    // (Kit/PhotoViewer.swift, found 2026-11-22).
                    if (author?.authorName != null) {
                        // A visitor's photograph: who and when (Kit/PhotoViewer.swift, 2026-11-20).
                        androidx.compose.foundation.layout.Row(
                            horizontalArrangement = Arrangement.spacedBy(5.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            modifier = Modifier.padding(horizontal = 20.dp),
                        ) {
                            // Readable at arm's length (PhotoViewer.swift, Hidde 2026-11-26: "best klein").
                            VisitorFace(author.authorName, author.authorAvatar, size = 22)
                            Text(author.authorName, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = Color.White.copy(alpha = 0.9f), maxLines = 1)
                            SentAgo.long(author.publishedAt)?.let { w ->
                                Text("· $w", fontSize = 15.sp, color = Color.White.copy(alpha = 0.7f), maxLines = 1, softWrap = false)
                            }
                            shown.heartId?.let { PhotoHeart(it, onDark = true, size = 24.dp) }
                        }
                    } else if (credit != null) {
                        Text(
                            credit,
                            fontSize = 11.sp,
                            color = Color.White.copy(alpha = 0.85f),
                            textAlign = TextAlign.Center,
                            modifier = Modifier.padding(horizontal = 20.dp),
                        )
                    }
                }
            } }
        }
        // The same words as the iPhone's and the website's sheet (UIStrings photoDelete*).
        if (confirmingDelete && onDelete != null) {
            BrandSheet(
                title = stringResource(R.string.photo_delete_title),
                message = stringResource(R.string.photo_delete_message),
                onDismiss = { confirmingDelete = false },
                buttons = listOf(
                    SheetButton(stringResource(R.string.photo_delete), SheetKind.DESTRUCTIVE, tag = "photo-delete-confirm") {
                        confirmingDelete = false
                        onDelete(at)
                        close()
                    },
                    SheetButton(stringResource(R.string.cancel), SheetKind.SECONDARY) { confirmingDelete = false },
                ),
            )
        }
    }
}
