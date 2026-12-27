// THE CONNECTION CAME BACK (iOS Kit/SightingSync.swift ConnectionWatch, 2026-12-03):
// what could not go or could not load asks again, without anybody tapping.

package app.ancienttrees.account

import android.content.Context
import android.net.ConnectivityManager
import android.net.Network
import android.net.NetworkCapabilities
import android.os.Handler
import android.os.Looper
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.setValue

object Connection {
    /** Goes up each time the phone gets a working connection after having none. */
    var back by mutableIntStateOf(0)
        private set

    /** From [was] working to [now] working: only the step up counts. Pure, tested. */
    fun returned(was: Boolean, now: Boolean) = now && !was

    /** Starts watching; the answer stops it. A phone that refuses simply has no watch. */
    fun watch(context: Context): () -> Unit {
        val cm = context.getSystemService(ConnectivityManager::class.java) ?: return {}
        val main = Handler(Looper.getMainLooper())
        // Works at the start: the first report is no return, the launch asks by itself.
        var works = working(cm)
        val watch = object : ConnectivityManager.NetworkCallback() {
            override fun onCapabilitiesChanged(network: Network, caps: NetworkCapabilities) {
                val now = caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED)
                main.post { if (returned(works, now)) back++; works = now }
            }
            override fun onLost(network: Network) { main.post { works = false } }
        }
        return runCatching {
            cm.registerDefaultNetworkCallback(watch)
            val stop: () -> Unit = { runCatching { cm.unregisterNetworkCallback(watch) } }
            stop
        }.getOrDefault({})
    }

    private fun working(cm: ConnectivityManager): Boolean = runCatching {
        cm.getNetworkCapabilities(cm.activeNetwork)?.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED)
    }.getOrNull() ?: false

    /** Wifi or another connection that costs nothing by the megabyte. */
    fun unmetered(context: Context): Boolean = runCatching {
        val cm = context.getSystemService(ConnectivityManager::class.java)
        cm?.getNetworkCapabilities(cm.activeNetwork)?.hasCapability(NetworkCapabilities.NET_CAPABILITY_NOT_METERED)
    }.getOrNull() ?: false
}
