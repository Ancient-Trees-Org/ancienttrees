package app.ancienttrees.account

import android.os.Handler
import android.os.Looper
import androidx.activity.ComponentActivity
import androidx.activity.result.IntentSenderRequest
import androidx.activity.result.contract.ActivityResultContracts
import com.google.android.play.core.appupdate.AppUpdateManagerFactory
import com.google.android.play.core.appupdate.AppUpdateOptions
import com.google.android.play.core.install.model.AppUpdateType
import com.google.android.play.core.install.model.UpdateAvailability
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

/**
 * PLAY'S OWN "UPDATE NOW" SCREEN, ONLY FOR A BUILD WE MARK AS BROKEN (2026-12-08,
 * Hidde: "Ja, maak build 12", before the Android launch). Google's in-app updates
 * (developer.android.com/guide/playcore/in-app-updates): an IMMEDIATE update is
 * "best for cases where an update is critical". Play's priority field is set only
 * through the Developer API, and we upload by hand, so the decision is ours on the
 * server: https://ancienttrees.app/app-version.json names the lowest Android build
 * that may still run (site/public/app-version.json). Below it, and only when Play
 * has a newer build for this phone, Play's full-screen update shows. Otherwise
 * nothing: Play updates the app by itself, as it does today. No network, no file,
 * no Play: nothing happens.
 */
class UpdateGate(private val activity: ComponentActivity, private val installedBuild: Int) {
    private val manager = runCatching { AppUpdateManagerFactory.create(activity) }.getOrNull()
    private val launcher = activity.registerForActivityResult(ActivityResultContracts.StartIntentSenderForResult()) { }
    private val main = Handler(Looper.getMainLooper())

    /** Called from onResume. */
    fun check() {
        val m = manager ?: return
        // An update the person started and left half way: Play asks to finish it.
        m.appUpdateInfo.addOnSuccessListener { info ->
            if (info.updateAvailability() == UpdateAvailability.DEVELOPER_TRIGGERED_UPDATE_IN_PROGRESS) start(info)
        }
        Thread {
            val min = runCatching { minBuild(fetch()) }.getOrNull()
            if (!mustUpdate(installedBuild, min)) return@Thread
            main.post {
                m.appUpdateInfo.addOnSuccessListener { info ->
                    if (info.updateAvailability() == UpdateAvailability.UPDATE_AVAILABLE &&
                        info.isUpdateTypeAllowed(AppUpdateType.IMMEDIATE)) start(info)
                }
            }
        }.start()
    }

    private fun start(info: com.google.android.play.core.appupdate.AppUpdateInfo) {
        runCatching {
            manager?.startUpdateFlowForResult(info, launcher, AppUpdateOptions.newBuilder(AppUpdateType.IMMEDIATE).build())
            Measure.event("update_required_shown", mapOf("build" to installedBuild.toString()))
        }
    }

    private fun fetch(): String {
        val c = URL(URL_VERSION).openConnection() as HttpURLConnection
        c.connectTimeout = 5_000
        c.readTimeout = 5_000
        try {
            check(c.responseCode in 200..299) { "HTTP ${c.responseCode}" }
            return c.inputStream.bufferedReader().use { it.readText() }
        } finally {
            c.disconnect()
        }
    }

    companion object {
        const val URL_VERSION = "https://ancienttrees.app/app-version.json"

        /** The lowest Android build that may still run, or null when the file names none. */
        fun minBuild(json: String): Int? =
            JSONObject(json).optJSONObject("android")?.optInt("min_build", 0)?.takeIf { it > 0 }

        fun mustUpdate(installed: Int, min: Int?): Boolean = min != null && installed < min
    }
}
