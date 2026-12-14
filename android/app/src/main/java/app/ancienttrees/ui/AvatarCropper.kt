// "Move and Scale" for a profile picture, after it is picked (Screens/AvatarCropper.swift).
//
// THE CONVENTION (Hidde, 2026-12-14, "bouw dit na", after an Android tester wrote
// "ik wil mijn profielfoto kunnen inzoomen of uitsnijden"; CONVENTIONS.md "Cropping a
// profile picture"): WhatsApp, Instagram and Apple's own photo picker with editing on
// show the picked photo full screen under a circle, the rest dimmed; pinch to zoom,
// drag to move, never a gap inside the circle. Cancel keeps nothing, Choose keeps the
// square behind the circle. Android has no system cropper, so ours draws the iPhone's.

package app.ancienttrees.ui

import android.graphics.Bitmap
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectTransformGestures
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.requiredSize
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.BlendMode
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.CompositingStrategy
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import app.ancienttrees.R
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

/** The arithmetic of Move and Scale; Kit/AvatarCrop.swift with the same numbers. */
object AvatarCrop {
    const val MAX_ZOOM = 4f

    data class Rect(val left: Float, val top: Float, val side: Float)

    /** Display scale: photo pixels to screen pixels. At zoom 1 the short side fills the circle. */
    fun scale(w: Float, h: Float, d: Float, zoom: Float): Float =
        d / max(1f, min(w, h)) * zoom.coerceIn(1f, MAX_ZOOM)

    /** The photo's centre from the circle's centre, kept so no edge shows inside the circle. */
    fun clamp(ox: Float, oy: Float, w: Float, h: Float, d: Float, zoom: Float): Pair<Float, Float> {
        val k = scale(w, h, d, zoom)
        val mx = max(0f, (w * k - d) / 2)
        val my = max(0f, (h * k - d) / 2)
        return ox.coerceIn(-mx, mx) to oy.coerceIn(-my, my)
    }

    /** The square of the photo, in its pixels, behind the circle. */
    fun rect(w: Float, h: Float, d: Float, zoom: Float, ox: Float, oy: Float): Rect {
        val k = scale(w, h, d, zoom)
        val (cx0, cy0) = clamp(ox, oy, w, h, d, zoom)
        val side = d / k
        return Rect(w / 2 - cx0 / k - side / 2, h / 2 - cy0 / k - side / 2, side)
    }
}

@Composable
fun AvatarCropper(image: Bitmap, onCancel: () -> Unit, onChoose: (Bitmap) -> Unit) {
    val w = image.width.toFloat()
    val h = image.height.toFloat()
    var zoom by remember { mutableFloatStateOf(1f) }
    var ox by remember { mutableFloatStateOf(0f) }
    var oy by remember { mutableFloatStateOf(0f) }
    val bitmap = remember(image) { image.asImageBitmap() }
    Dialog(onDismissRequest = onCancel, properties = DialogProperties(usePlatformDefaultWidth = false, decorFitsSystemWindows = false)) {
        BoxWithConstraints(Modifier.fillMaxSize().background(Color.Black).testTag("avatar-cropper")) {
            val density = LocalDensity.current
            val widthPx = with(density) { maxWidth.toPx() }
            val heightPx = with(density) { maxHeight.toPx() }
            // The iPhone's circle: the width less 16 a side, leaving room for the title and buttons.
            val d = max(with(density) { 120.dp.toPx() }, min(widthPx - with(density) { 32.dp.toPx() }, heightPx - with(density) { 220.dp.toPx() }))
            val k = AvatarCrop.scale(w, h, d, zoom)
            Box(
                Modifier.fillMaxSize().pointerInput(image) {
                    detectTransformGestures { _, pan, change, _ ->
                        zoom = (zoom * change).coerceIn(1f, AvatarCrop.MAX_ZOOM)
                        val (cx, cy) = AvatarCrop.clamp(ox + pan.x, oy + pan.y, w, h, d, zoom)
                        ox = cx; oy = cy
                    }
                },
                contentAlignment = Alignment.Center,
            ) {
                Image(
                    bitmap, null,
                    contentScale = ContentScale.FillBounds,
                    modifier = Modifier
                        .requiredSize(with(density) { (w * k).toDp() }, with(density) { (h * k).toDp() })
                        .graphicsLayer { translationX = ox; translationY = oy },
                )
                // The dimmed world outside the circle, and its rim.
                Canvas(Modifier.fillMaxSize().graphicsLayer { compositingStrategy = CompositingStrategy.Offscreen }) {
                    drawRect(Color.Black.copy(alpha = 0.55f))
                    drawCircle(Color.Transparent, radius = d / 2, center = center, blendMode = BlendMode.Clear)
                    drawCircle(Color.White.copy(alpha = 0.9f), radius = d / 2, center = center, style = Stroke(width = density.density))
                }
            }
            Text(
                stringResource(R.string.avatar_crop_title),
                color = Color.White, fontSize = 17.sp, fontWeight = FontWeight.SemiBold,
                modifier = Modifier.align(Alignment.TopCenter).statusBarsPadding().padding(top = 16.dp),
            )
            Row(
                Modifier.align(Alignment.BottomCenter).fillMaxWidth().navigationBarsPadding().padding(horizontal = 8.dp, vertical = 12.dp).heightIn(min = 44.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                TextButton(onClick = onCancel, modifier = Modifier.testTag("avatar-crop-cancel")) {
                    Text(stringResource(R.string.cancel), color = Color.White, fontSize = 17.sp)
                }
                Spacer(Modifier.weight(1f))
                TextButton(onClick = { onChoose(cropped(image, d, zoom, ox, oy)) }, modifier = Modifier.testTag("avatar-crop-choose")) {
                    Text(stringResource(R.string.avatar_crop_choose), color = Color.White, fontSize = 17.sp, fontWeight = FontWeight.SemiBold)
                }
            }
        }
    }
}

/** The square behind the circle, at most 512 pixels (what the profile editor uploads). */
internal fun cropped(image: Bitmap, d: Float, zoom: Float, ox: Float, oy: Float): Bitmap {
    val r = AvatarCrop.rect(image.width.toFloat(), image.height.toFloat(), d, zoom, ox, oy)
    val left = r.left.roundToInt().coerceIn(0, image.width - 1)
    val top = r.top.roundToInt().coerceIn(0, image.height - 1)
    val side = r.side.roundToInt().coerceAtLeast(1).coerceAtMost(min(image.width - left, image.height - top))
    val square = Bitmap.createBitmap(image, left, top, side, side)
    return if (side > 512) Bitmap.createScaledBitmap(square, 512, 512, true) else square
}
