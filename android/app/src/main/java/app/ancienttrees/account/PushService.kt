// A message from our server (scripts/push_send.py), drawn by the app itself: data only,
// so the words, the channel and what a tap opens are the same with the app open or closed.
// A new code needs no answer here: the app hands the current one over at every launch.
package app.ancienttrees.account

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import app.ancienttrees.MainActivity
import app.ancienttrees.R
import com.google.firebase.messaging.FirebaseMessagingService
import com.google.firebase.messaging.RemoteMessage
import java.net.HttpURLConnection
import java.net.URL

class PushService : FirebaseMessagingService() {
    override fun onMessageReceived(message: RemoteMessage) = show(this, message.data)

    companion object {
        /** Also what the walk calls: an emulator without a Firebase project draws the real thing. */
        fun show(context: Context, data: Map<String, String>) {
            // The title is the news; a new follower has no second line.
            val title = data["title"]?.takeIf { it.isNotBlank() } ?: return
            val body = data["body"]?.takeIf { it.isNotBlank() }
            val manager = NotificationManagerCompat.from(context)
            if (!manager.areNotificationsEnabled()) return
            val kind = Push.Kind.of(data["kind"])
            val topic = Push.Topic.of(kind)
            context.getSystemService(NotificationManager::class.java).createNotificationChannel(
                NotificationChannel(topic.id, context.getString(topic.title), NotificationManager.IMPORTANCE_DEFAULT))
            val link = data["link"] ?: "/activity"
            // Its own per link, so a second notification never takes the first one's way.
            val id = (kind.column + link).hashCode()
            val open = Intent(context, MainActivity::class.java)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_CLEAR_TOP)
                .putExtra(Push.LINK, link).putExtra(Push.KIND, kind.message)
            for (k in Push.ABOUT) data[k]?.let { open.putExtra("push_$k", it) }
            val photo = data["image"]?.let(::fetch)
            val n = NotificationCompat.Builder(context, topic.id)
                .setSmallIcon(R.drawable.ic_notification)
                .setColor(ContextCompat.getColor(context, R.color.push_moss))
                .setContentTitle(title)
                .setContentText(body)
                // The tree small beside the words, and large once opened (Android's own big
                // picture); its line stays under it, or the picture would push it away.
                .setLargeIcon(photo)
                .setStyle(if (photo == null) NotificationCompat.BigTextStyle().bigText(body)
                    else NotificationCompat.BigPictureStyle().bigPicture(photo).bigLargeIcon(null as Bitmap?).setSummaryText(body))
                .setAutoCancel(true)
                .setContentIntent(PendingIntent.getActivity(context, id, open,
                    PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
                .build()
            runCatching { manager.notify(id, n) }
        }

        /** The photograph, or nothing: Google gives onMessageReceived about twenty seconds. */
        private fun fetch(url: String): Bitmap? = runCatching {
            if (!url.startsWith("https://")) return null
            val c = URL(url).openConnection() as HttpURLConnection
            c.connectTimeout = 6_000; c.readTimeout = 8_000
            try { if (c.responseCode == 200) c.inputStream.use(BitmapFactory::decodeStream) else null } finally { c.disconnect() }
        }.getOrNull()
    }
}
