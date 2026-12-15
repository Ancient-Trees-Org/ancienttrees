// A tree's own words in the reader's language, translated on the phone: the
// iPhone's Kit/ContentTranslation.swift, with Google's on-device translator
// (ML Kit) where the iPhone has Apple's.
//
// THE CONVENTION (Hidde, 2026-12-04: "Ja, bouw het"; CONVENTIONS.md
// "Translating an APP"): Google Maps and Airbnb show a review already in the
// app's language, with a line saying so and "Show original" beside it.
//
// ON THE PHONE, NOTHING SENT ANYWHERE: the model runs on the device; only the
// model itself is downloaded, once per language, from Google. Nothing about the
// reader leaves the phone and the translation lives in memory while the page
// is open (hard rule 11).
//
// THE ONE DIFFERENCE FROM THE IPHONE, and why (data/android-parity.json):
// Apple keeps its languages in the system and asks before a download; ML Kit
// keeps the model inside the app and asks nothing. So the model downloads by
// itself on Wi-Fi (about 30 MB, once) and the story turns up translated; on
// mobile data the page offers "Translate" and the download waits for that tap.

package app.ancienttrees.ui

import android.content.Context
import android.net.ConnectivityManager
import android.net.NetworkCapabilities
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import com.google.android.gms.tasks.Task
import com.google.mlkit.common.model.DownloadConditions
import com.google.mlkit.common.model.RemoteModelManager
import com.google.mlkit.nl.translate.TranslateLanguage
import com.google.mlkit.nl.translate.TranslateRemoteModel
import com.google.mlkit.nl.translate.Translation
import com.google.mlkit.nl.translate.Translator
import com.google.mlkit.nl.translate.TranslatorOptions
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlin.coroutines.resume
import kotlin.coroutines.resumeWithException

class ContentTranslation(private val context: Context) {
    enum class State { Off, Offer, Working, Done }

    var state by mutableStateOf(State.Off)
        private set
    var showOriginal by mutableStateOf(false)
    private var translated by mutableStateOf<Map<String, String>>(emptyMap())
    private var texts: List<String> = emptyList()

    val showing: Boolean get() = state == State.Done && !showOriginal

    fun shown(text: String): String = if (showing) translated[text] ?: text else text

    /** The app's own language, when it is not the stories' English and ML Kit knows it. */
    private fun target(): String? {
        val code = context.resources.configuration.locales[0].language
        if (code.isEmpty() || code == "en") return null
        return TranslateLanguage.fromLanguageTag(code)
    }

    suspend fun prepare(wanted: List<String>) {
        if (state != State.Off) return
        val target = target() ?: return
        texts = wanted.filter { it.isNotBlank() }.distinct().filterNot { alreadyIn(target, it) }
        if (texts.isEmpty()) return
        if (fake) {
            translated = texts.associateWith { it }
            state = State.Done
            return
        }
        val have = runCatching {
            RemoteModelManager.getInstance().isModelDownloaded(TranslateRemoteModel.Builder(target).build()).await()
        }.getOrDefault(false)
        if (have || onWifi()) translate(target) else state = State.Offer
    }

    /** The reader's tap on "Translate": the download goes on any network. */
    suspend fun requestDownload() {
        translate(target() ?: return)
    }

    private suspend fun translate(target: String) {
        state = State.Working
        val translator: Translator = Translation.getClient(
            TranslatorOptions.Builder().setSourceLanguage(TranslateLanguage.ENGLISH).setTargetLanguage(target).build()
        )
        try {
            translator.downloadModelIfNeeded(DownloadConditions.Builder().build()).await()
            val out = HashMap<String, String>()
            for (t in texts) out[t] = translator.translate(t).await()
            translated = out
            state = State.Done
        } catch (e: Exception) {
            // No network for the model, or the model refused: the words stay
            // as written and the offer comes back for a retry.
            state = State.Offer
        } finally {
            translator.close()
        }
    }

    /**
     * Words already in the reader's language are left as written. The translator is told every
     * text is English, and a Dutch reader's own tree ("De Poortwachters", a note in Dutch) came
     * out of an English-to-Dutch pass mangled (2026-12-14, a Dutch Play review: "De vertalingen
     * kunnen beter"). The iPhone's ContentTranslation.alreadyIn, with ML Kit's language
     * identifier, on the phone. A recogniser that fails leaves the text to the translator.
     */
    private suspend fun alreadyIn(target: String, text: String): Boolean {
        if (fake) return false
        val id = com.google.mlkit.nl.languageid.LanguageIdentification.getClient(
            com.google.mlkit.nl.languageid.LanguageIdentificationOptions.Builder().setConfidenceThreshold(0.5f).build()
        )
        return try {
            id.identifyLanguage(text).await() == target
        } catch (e: Exception) {
            false
        } finally {
            id.close()
        }
    }

    private fun onWifi(): Boolean {
        val cm = context.getSystemService(ConnectivityManager::class.java) ?: return false
        val caps = cm.getNetworkCapabilities(cm.activeNetwork) ?: return false
        return caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_NOT_METERED)
    }

    companion object {
        /** -fake-translate: the emulator test stands in for the model (MainActivity sets it). */
        var fake = false
    }
}

internal suspend fun <T> Task<T>.await(): T = suspendCancellableCoroutine { cont ->
    addOnSuccessListener { cont.resume(it) }
    addOnFailureListener { cont.resumeWithException(it) }
    addOnCanceledListener { cont.cancel() }
}
