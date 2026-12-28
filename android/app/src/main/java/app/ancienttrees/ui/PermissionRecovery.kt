// The way back after somebody has already said no, ported from ios
// Screens/PermissionRecovery.swift: the title says what the app cannot do well,
// the body what they are missing, Open Settings, a named second choice, and the
// path to the switch in one line under the buttons.
//
// The path is Android's own (Settings › Apps › Ancient Trees › Permissions ›
// Location), since the iPhone's names a screen Android does not have; Open
// Settings lands on the app's own page there (data/android-parity.json, forced).

package app.ancienttrees.ui

import android.Manifest
import android.content.Context
import android.content.Intent
import android.location.LocationManager
import android.net.Uri
import android.provider.Settings
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.core.location.LocationManagerCompat
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LifecycleEventEffect
import app.ancienttrees.R
import app.ancienttrees.account.Measure
import app.ancienttrees.feed.CollectRules

/** TREE_PLACE is LOCATION met at the camera while adding a tree (Hidde, 2026-12-28). */
enum class Permission { LOCATION, TREE_PLACE, CAMERA, PHOTOS, NOTIFICATIONS }

@Composable
fun PermissionRecovery(
    permission: Permission,
    onDismiss: () -> Unit,
    onDecline: (() -> Unit)? = null,
    /** Run as Settings opens, so the screen can carry on once they are back. */
    onSettings: (() -> Unit)? = null,
    /** Allowed to us, but the phone's own location switch is off: that page instead of ours. */
    phoneLocationOff: Boolean = false,
) {
    val context = LocalContext.current
    val (title, body, decline, path) = when (permission) {
        Permission.LOCATION -> listOf(R.string.perm_loc_title, R.string.perm_loc_body, R.string.perm_loc_decline, R.string.perm_loc_path)
        Permission.TREE_PLACE -> listOf(R.string.perm_tree_title, R.string.perm_tree_body, R.string.perm_tree_decline, R.string.perm_loc_path)
        Permission.CAMERA -> listOf(R.string.perm_cam_title, R.string.perm_cam_body, R.string.perm_cam_decline, R.string.perm_cam_path)
        Permission.PHOTOS -> listOf(R.string.perm_photos_title, R.string.perm_photos_body, R.string.perm_photos_decline, R.string.perm_photos_path)
        // No second button, as on the iPhone (Hidde, 2026-12-18): swipe it away.
        Permission.NOTIFICATIONS -> listOf(R.string.perm_push_title, R.string.perm_push_body, null, R.string.perm_push_path)
    }
    BrandSheet(
        title = stringResource(title!!),
        message = stringResource(body!!),
        icon = when (permission) {
            Permission.LOCATION, Permission.TREE_PLACE -> Sym.NearMe
            Permission.CAMERA -> Sym.PhotoCamera
            Permission.PHOTOS -> Sym.Image
            Permission.NOTIFICATIONS -> Sym.Bell
        },
        footnote = if (phoneLocationOff) null else stringResource(path!!),
        onDismiss = onDismiss,
        buttons = listOfNotNull(
            SheetButton(
                stringResource(if (permission == Permission.TREE_PLACE) R.string.turn_on_location else R.string.perm_open_settings),
                SheetKind.PRIMARY, tag = "permission-open-settings",
            ) {
                onSettings?.invoke()
                when {
                    permission == Permission.NOTIFICATIONS -> openPushSettings(context)
                    phoneLocationOff -> openLocationSettings(context)
                    else -> openAppSettings(context)
                }
                onDismiss()
            },
            decline?.let {
                SheetButton(stringResource(it), SheetKind.QUIET, tag = "permission-decline") {
                    onDismiss()
                    onDecline?.invoke()
                }
            },
        ),
    )
}

/** The app's own page in the system's Settings. */
fun openAppSettings(context: Context) {
    runCatching {
        context.startActivity(
            Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", context.packageName, null))
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK),
        )
    }
}

/** The phone's own location switch. */
fun openLocationSettings(context: Context) {
    runCatching {
        context.startActivity(Intent(Settings.ACTION_LOCATION_SOURCE_SETTINGS).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
    }
}

/** Goes before the camera when a tree is added; [before] runs `open` once the place is settled. */
class LocationStep(val before: (placeKnown: Boolean, open: () -> Unit) -> Unit)

/**
 * WHERE THE TREE STANDS, ASKED BEFORE THE CAMERA (Hidde, 2026-12-28; ios
 * Permission.treePlaceStep). Android's own question comes first while it may still be
 * asked. Once it may not, or the phone's location switch is off, the sheet: turn it on,
 * or place the tree by hand. Never a wall, and never for a library photo, whose phone may
 * be at home by now. Back from Settings with location on, the camera opens by itself.
 */
@Composable
fun rememberLocationStep(): LocationStep {
    val context = LocalContext.current
    var pending by remember { mutableStateOf<(() -> Unit)?>(null) }
    var sheet by remember { mutableStateOf<(() -> Unit)?>(null) }
    var awaiting by remember { mutableStateOf<(() -> Unit)?>(null) }
    var askedAt by remember { mutableLongStateOf(0L) }

    val ask = rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { result ->
        val open = pending
        pending = null
        val yes = result.values.any { it }
        // Android refuses by itself within a few milliseconds once it will not ask again
        // (MainActivity's own question measures it the same way).
        val shown = System.currentTimeMillis() - askedAt > 400
        if (yes || shown) Measure.event("location", mapOf("answer" to if (yes) "allowed" else "denied"))
        when (CollectRules.locationStep(allowed = yes, switchedOn = phoneLocationOn(context), justAnswered = shown)) {
            CollectRules.LocationStep.CAMERA -> open?.invoke()
            CollectRules.LocationStep.SHEET -> sheet = open
        }
    }
    LifecycleEventEffect(Lifecycle.Event.ON_RESUME) {
        val open = awaiting
        awaiting = null
        if (open != null && locationAllowed(context) && phoneLocationOn(context)) open()
    }
    sheet?.let { open ->
        PermissionRecovery(
            Permission.TREE_PLACE,
            onDismiss = { sheet = null },
            onDecline = open,
            onSettings = { awaiting = open },
            phoneLocationOff = locationAllowed(context),
        )
    }
    return remember {
        LocationStep { placeKnown, open ->
            when {
                placeKnown -> open()
                locationAllowed(context) -> if (phoneLocationOn(context)) open() else sheet = open
                else -> {
                    pending = open
                    askedAt = System.currentTimeMillis()
                    ask.launch(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION))
                }
            }
        }
    }
}

private fun phoneLocationOn(context: Context): Boolean =
    context.getSystemService(LocationManager::class.java)?.let { LocationManagerCompat.isLocationEnabled(it) } ?: true
