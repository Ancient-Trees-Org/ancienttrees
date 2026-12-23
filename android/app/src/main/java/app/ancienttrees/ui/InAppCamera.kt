// THE CAMERA INSIDE THE APP (Hidde, 2026-12-02, "Ja, bouw het").
//
// Until build 9 every photograph went through the phone's own camera app
// (ActivityResultContracts.TakePicture). That is another app, so ours went
// behind it, and behind is where Android ends an app when memory runs short:
// 106 background memory kills in 30 days on 47 phones, none of them on screen
// (PostHog, ExitWatch.kt). A kill behind the camera lost a tree being added
// (its name, story and photographs live in memory, hard rule 11), and report
// 1686 ("Not able to add trees") was one. The first photograph was rescued at
// the next start (Collector.rescueShot), the tree being added was not.
//
// The iPhone never had the problem: UIImagePickerController runs inside the app
// (CameraPicker.swift). This is the same on Android, through Google's own camera
// library (CameraX, hard list 5): the app stays on screen while the photograph is
// taken, so nothing has to be kept anywhere. It copies the system camera's shape
// as the iPhone shows it: the viewfinder on black, a white shutter in the middle
// of the bottom bar, the switch between back and front beside it, close at the
// top, and after the shot the photograph with Retake and Use photo. Close is
// Android's ✕ (Airbnb's line, data/android-parity.json).
//
// A drop-in for the TakePicture launcher: launch(file) writes a JPEG into the
// file and answers true, or false when closed. Camera refused: the same sheet as
// the iPhone (PermissionRecovery, Permission.CAMERA), whose second button is the
// caller's "choose a photo instead". No camera at all: straight to that choice.

package app.ancienttrees.ui

import android.Manifest
import android.app.Activity
import android.content.Context
import android.content.ContextWrapper
import android.content.pm.PackageManager
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Matrix
import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.camera.core.CameraSelector
import androidx.camera.core.ImageCapture
import androidx.camera.core.ImageCaptureException
import androidx.camera.core.Preview
import androidx.camera.lifecycle.ProcessCameraProvider
import androidx.camera.view.PreviewView
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.testTagsAsResourceId
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import androidx.core.content.ContextCompat
import androidx.exifinterface.media.ExifInterface
import androidx.lifecycle.compose.LocalLifecycleOwner
import app.ancienttrees.R
import java.io.File

/** What launch() opens; the same call shape as the TakePicture launcher it replaces. */
class InAppCamera internal constructor(private val start: (File) -> Unit) {
    fun launch(target: File) = start(target)
}

/** Where a tap on the camera goes; pure, so the unit test holds every case (CameraPicker.source on the iPhone). */
internal enum class CameraRoute { OPEN, ASK, REFUSED, NO_CAMERA }

/**
 * -camera-refused (debuggable builds, LaunchArgs): the state after Android's second
 * no, for FlowWalk. A test cannot refuse the permission itself: revoking it ends the
 * app's process, and the test runs inside that process.
 */
@Volatile var cameraRefusedForTest = false

internal fun cameraRoute(hasCamera: Boolean, granted: Boolean, askedBefore: Boolean, systemWillAsk: Boolean): CameraRoute = when {
    cameraRefusedForTest -> CameraRoute.REFUSED
    !hasCamera -> CameraRoute.NO_CAMERA
    granted -> CameraRoute.OPEN
    // Never asked, or Android will still show its question: ask. The question is
    // the right place: the person has just tapped a button that says photograph.
    !askedBefore || systemWillAsk -> CameraRoute.ASK
    // Android stops asking after a second no: only Settings can open it now.
    else -> CameraRoute.REFUSED
}

@Composable
fun rememberInAppCamera(onChooseInstead: (() -> Unit)? = null, onResult: (Boolean) -> Unit): InAppCamera {
    val context = LocalContext.current
    val answer by rememberUpdatedState(onResult)
    val instead by rememberUpdatedState(onChooseInstead)
    var target by remember { mutableStateOf<File?>(null) }
    var pending by remember { mutableStateOf<File?>(null) }
    var refused by remember { mutableStateOf(false) }
    // Asked once in this run of the app: Android keeps no "asked" flag we may read,
    // and nothing is stored on the phone (hard rule 11); the rationale answers the rest.
    var asked by remember { mutableStateOf(false) }

    val ask = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { ok ->
        val f = pending
        pending = null
        asked = true
        if (ok && f != null) {
            target = f
        } else if (f != null) {
            // A first no: the next tap asks again, as Android allows. A no Android
            // will not ask again after: the sheet, as the iPhone shows at once.
            val again = context.findActivity()?.shouldShowRequestPermissionRationale(Manifest.permission.CAMERA) == true
            if (!again) refused = true
            answer(false)
        }
    }

    val camera = remember {
        InAppCamera { file ->
            val route = cameraRoute(
                hasCamera = context.packageManager.hasSystemFeature(PackageManager.FEATURE_CAMERA_ANY),
                granted = ContextCompat.checkSelfPermission(context, Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED,
                askedBefore = asked,
                systemWillAsk = context.findActivity()?.shouldShowRequestPermissionRationale(Manifest.permission.CAMERA) == true,
            )
            when (route) {
                CameraRoute.OPEN -> target = file
                CameraRoute.ASK -> {
                    pending = file
                    ask.launch(Manifest.permission.CAMERA)
                }
                CameraRoute.REFUSED -> refused = true
                CameraRoute.NO_CAMERA -> instead?.invoke() ?: answer(false)
            }
        }
    }

    target?.let { file ->
        CameraScreen(
            file = file,
            // As on a phone without a camera (CameraRoute.NO_CAMERA).
            onFailed = {
                target = null
                file.delete()
                instead?.invoke() ?: answer(false)
            },
            onDone = { ok ->
                target = null
                if (!ok) file.delete()
                answer(ok)
            },
        )
    }
    if (refused) {
        PermissionRecovery(Permission.CAMERA, onDismiss = { refused = false }, onDecline = { instead?.invoke() })
    }
    return camera
}

private fun Context.findActivity(): Activity? {
    var c: Context? = this
    while (c is ContextWrapper) {
        if (c is Activity) return c
        c = c.baseContext
    }
    return null
}

@Composable
private fun CameraScreen(file: File, onFailed: () -> Unit, onDone: (Boolean) -> Unit) {
    var back by remember { mutableStateOf(true) }
    var shot by remember { mutableStateOf<Bitmap?>(null) }
    var busy by remember { mutableStateOf(false) }

    BackHandler {
        if (shot != null) {
            shot = null
            file.delete()
        } else {
            onDone(false)
        }
    }

    Dialog(
        onDismissRequest = { onDone(false) },
        properties = DialogProperties(usePlatformDefaultWidth = false, decorFitsSystemWindows = false),
    ) {
        WindowBarIcons(dark = true) // the camera is black in either appearance
        Box(
            Modifier
                .fillMaxSize()
                .background(Color.Black)
                .semantics { testTagsAsResourceId = true }
                .testTag("in-app-camera"),
        ) {
            val still = shot
            if (still == null) {
                Viewfinder(
                    back = back,
                    busy = busy,
                    file = file,
                    onBusy = { busy = it },
                    onTaken = { shot = it },
                    onSwitch = { back = !back },
                    onClose = { onDone(false) },
                    onFailed = onFailed,
                )
            } else {
                Review(still, onRetake = { shot = null; file.delete() }, onUse = { onDone(true) })
            }
        }
    }
}

/**
 * Which way up the phone is held, from the sensor's degrees; null while it lies
 * flat, when the last answer stands. The app is locked to portrait, so the screen's
 * own rotation is always 0 and a phone held sideways saved a tree lying on its side
 * (the Brockwell Oak, 2026-12-22). This is CameraX's own recipe for a locked screen.
 */
internal fun heldRotation(degrees: Int): Int? = when (degrees) {
    in 45..134 -> android.view.Surface.ROTATION_270
    in 135..224 -> android.view.Surface.ROTATION_180
    in 225..314 -> android.view.Surface.ROTATION_90
    in 0..44, in 315..359 -> android.view.Surface.ROTATION_0
    else -> null
}

@Composable
private fun Viewfinder(
    back: Boolean,
    busy: Boolean,
    file: File,
    onBusy: (Boolean) -> Unit,
    onTaken: (Bitmap) -> Unit,
    onSwitch: () -> Unit,
    onClose: () -> Unit,
    onFailed: () -> Unit,
) {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    val view = LocalView.current
    val preview = remember { PreviewView(context).apply { scaleType = PreviewView.ScaleType.FIT_CENTER } }
    // The iPhone's system camera starts on Auto flash; so does this one.
    val capture = remember { ImageCapture.Builder().setCaptureMode(ImageCapture.CAPTURE_MODE_MINIMIZE_LATENCY).setFlashMode(ImageCapture.FLASH_MODE_AUTO).build() }
    var bound by remember { mutableStateOf(false) }

    DisposableEffect(capture) {
        val held = object : android.view.OrientationEventListener(context) {
            override fun onOrientationChanged(orientation: Int) {
                heldRotation(orientation)?.let { capture.targetRotation = it }
            }
        }
        if (held.canDetectOrientation()) held.enable()
        onDispose { held.disable() }
    }

    DisposableEffect(back) {
        val future = ProcessCameraProvider.getInstance(context)
        var provider: ProcessCameraProvider? = null
        future.addListener({
            runCatching {
                val p = future.get()
                provider = p
                val use = Preview.Builder().build().also { it.surfaceProvider = preview.surfaceProvider }
                val lens = if (back) CameraSelector.DEFAULT_BACK_CAMERA else CameraSelector.DEFAULT_FRONT_CAMERA
                p.unbindAll()
                p.bindToLifecycle(owner, lens, use, capture)
                bound = true
            }.onFailure {
                // It closed without a word on Android 17 (2026-12-23), and nobody could say
                // why. The reason is said to us, and the person gets their photographs.
                android.util.Log.w("AncientTrees", "camera did not start", it)
                app.ancienttrees.account.Measure.event("camera_failed", mapOf("why" to it.javaClass.simpleName))
                onFailed()
            }
        }, ContextCompat.getMainExecutor(context))
        onDispose {
            bound = false
            runCatching { provider?.unbindAll() }
        }
    }

    fun take() {
        if (busy || !bound) return
        onBusy(true)
        Haptics.light(view)
        capture.takePicture(
            ImageCapture.OutputFileOptions.Builder(file).build(),
            ContextCompat.getMainExecutor(context),
            object : ImageCapture.OnImageSavedCallback {
                override fun onImageSaved(output: ImageCapture.OutputFileResults) {
                    onBusy(false)
                    upright(file)?.let(onTaken)
                }

                override fun onError(exception: ImageCaptureException) {
                    onBusy(false)
                }
            },
        )
    }

    Column(Modifier.fillMaxSize()) {
        Box(Modifier.fillMaxWidth().statusBarsPadding().height(56.dp).padding(horizontal = 4.dp), contentAlignment = Alignment.CenterStart) {
            RoundIcon(Sym.Close, stringResource(R.string.close), Modifier.testTag("camera-close"), onClose)
        }
        Box(Modifier.weight(1f).fillMaxWidth(), contentAlignment = Alignment.Center) {
            // As wide as fits: forced to the full width, the picture grew over the close
            // button above it and the shutter below on a 16:9 phone (2026-12-16).
            AndroidView({ preview }, Modifier.testTag("camera-preview").aspectRatio(3f / 4f))
        }
        Box(Modifier.fillMaxWidth().navigationBarsPadding().height(132.dp), contentAlignment = Alignment.Center) {
            Shutter(enabled = bound && !busy, onClick = ::take)
            Box(Modifier.align(Alignment.CenterEnd).padding(end = 28.dp)) {
                RoundIcon(Sym.Cameraswitch, stringResource(R.string.camera_switch), Modifier.testTag("camera-switch"), onSwitch, filled = true)
            }
        }
    }
}

/** The system camera's shutter: a white ring around a white disc that dips when pressed. */
@Composable
private fun Shutter(enabled: Boolean, onClick: () -> Unit) {
    val press = remember { MutableInteractionSource() }
    val pressed by press.collectIsPressedAsState()
    val s by animateFloatAsState(if (pressed) 0.88f else 1f, label = "shutter")
    val label = stringResource(R.string.camera_shutter)
    Box(
        Modifier
            .size(76.dp)
            .border(4.dp, Color.White, CircleShape)
            .padding(8.dp)
            .scale(s)
            .clip(CircleShape)
            .background(if (enabled) Color.White else Color.White.copy(alpha = 0.5f))
            .clickable(interactionSource = press, indication = null, enabled = enabled, onClick = onClick)
            .semantics { contentDescription = label }
            .testTag("camera-shutter"),
    )
}

@Composable
private fun RoundIcon(icon: androidx.compose.ui.graphics.vector.ImageVector, label: String, modifier: Modifier, onClick: () -> Unit, filled: Boolean = false) {
    Box(
        modifier
            .size(48.dp)
            .clip(CircleShape)
            .then(if (filled) Modifier.background(Color.White.copy(alpha = 0.16f)) else Modifier)
            .clickable(onClick = onClick),
        contentAlignment = Alignment.Center,
    ) {
        Icon(icon, contentDescription = label, tint = Color.White, modifier = Modifier.size(24.dp))
    }
}

@Composable
private fun Review(still: Bitmap, onRetake: () -> Unit, onUse: () -> Unit) {
    Column(Modifier.fillMaxSize()) {
        Box(Modifier.weight(1f).fillMaxWidth().statusBarsPadding(), contentAlignment = Alignment.Center) {
            Image(still.asImageBitmap(), contentDescription = null, contentScale = ContentScale.Fit, modifier = Modifier.fillMaxSize())
        }
        Row(
            Modifier.fillMaxWidth().navigationBarsPadding().height(88.dp).padding(horizontal = 20.dp),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically,
        ) {
            WordButton(stringResource(R.string.camera_retake), Modifier.testTag("camera-retake"), onRetake)
            WordButton(stringResource(R.string.camera_use_photo), Modifier.testTag("camera-use"), onUse)
        }
    }
}

@Composable
private fun WordButton(text: String, modifier: Modifier, onClick: () -> Unit) {
    Box(modifier.clip(CircleShape).clickable(onClick = onClick).padding(horizontal = 12.dp, vertical = 12.dp)) {
        Text(text, color = Color.White, fontSize = 17.sp)
    }
}

/** The photograph as taken, turned by its EXIF and at most 2048 px, for the review. */
private fun upright(file: File): Bitmap? = runCatching {
    val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
    BitmapFactory.decodeFile(file.path, bounds)
    var sample = 1
    while (maxOf(bounds.outWidth, bounds.outHeight) / sample > 2048) sample *= 2
    val bmp = BitmapFactory.decodeFile(file.path, BitmapFactory.Options().apply { inSampleSize = sample }) ?: return null
    val turn = ExifInterface(file.path).rotationDegrees
    if (turn == 0) bmp else Bitmap.createBitmap(bmp, 0, 0, bmp.width, bmp.height, Matrix().apply { postRotate(turn.toFloat()) }, true)
}.getOrNull()
