// A visitor's note, and "Translate" under it when it is in another language: the iPhone's
// Kit/NoteWords.swift, with Google's on-device translator (ML Kit) where the iPhone has Apple's.
//
// THE CONVENTION (Hidde, 2026-12-15, "bouw in apps"; CONVENTIONS.md "A Translate link on
// content"): Google Maps and Airbnb put a translate link under a review in another language and
// "Show original" once it is translated. A note stays as written until somebody asks, because it
// is a person's own words. Nothing about the reader leaves the phone; the language model itself
// is downloaded from Google once, on the tap.

package app.ancienttrees.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import com.google.mlkit.common.model.DownloadConditions
import com.google.mlkit.nl.languageid.LanguageIdentification
import com.google.mlkit.nl.languageid.LanguageIdentificationOptions
import com.google.mlkit.nl.translate.TranslateLanguage
import com.google.mlkit.nl.translate.Translation
import com.google.mlkit.nl.translate.TranslatorOptions
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.launch

private enum class NoteStep { Off, Offer, Working, Done }

@Composable
internal fun NoteWords(text: String, mine: Boolean) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    val locale = LocalContext.current.resources.configuration.locales[0].language
    var step by remember(text, locale) { mutableStateOf(NoteStep.Off) }
    var source by remember(text, locale) { mutableStateOf<String?>(null) }
    var translated by remember(text, locale) { mutableStateOf("") }
    var original by remember(text, locale) { mutableStateOf(false) }
    // The app falls back to English for a language it does not speak, so the note does too.
    val target = if (locale in APP_LANGUAGES) locale else TranslateLanguage.ENGLISH

    LaunchedEffect(text, target, mine) {
        if (mine) return@LaunchedEffect
        val from = languageOf(text) ?: return@LaunchedEffect
        if (from != target) {
            source = from
            step = NoteStep.Offer
        }
    }

    Text(if (step == NoteStep.Done && !original) translated else text, fontSize = 16.sp, lineHeight = 22.sp, color = brand.ink)
    when (step) {
        NoteStep.Off -> Unit
        NoteStep.Offer -> Row(
            Modifier.testTag("note-translate").clickable(role = Role.Button) {
                val from = source ?: return@clickable
                step = NoteStep.Working
                scope.launch {
                    val out = translate(text, from, target)
                    translated = out.orEmpty()
                    original = false
                    // No network for the model: as written, and the link back.
                    step = if (out == null) NoteStep.Offer else NoteStep.Done
                }
            }.heightIn(min = 32.dp),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(Sym.Translate, null, tint = brand.moss, modifier = Modifier.size(15.dp))
            Text(stringResource(R.string.translate_offer), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
        }
        NoteStep.Working -> Row(
            Modifier.heightIn(min = 32.dp),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(Sym.Translate, null, tint = brand.inkSoft, modifier = Modifier.size(15.dp))
            Text(stringResource(R.string.translate_working), fontSize = 13.sp, color = brand.inkSoft)
        }
        NoteStep.Done -> Row(
            Modifier.heightIn(min = 32.dp),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(Sym.Translate, null, tint = brand.inkSoft, modifier = Modifier.size(15.dp))
            Text(stringResource(R.string.translated_by_phone), fontSize = 13.sp, color = brand.inkSoft)
            Text("·", fontSize = 13.sp, color = brand.inkSoft)
            Text(
                stringResource(if (original) R.string.translate_show_translation else R.string.translate_show_original),
                fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.moss,
                modifier = Modifier.testTag("note-translate-toggle").clickable(role = Role.Button) { original = !original },
            )
        }
    }
}

/** The languages the app speaks. Korean is one the website does not have (WebLink.LANGUAGES). */
internal val APP_LANGUAGES = setOf("en", "de", "es", "fr", "it", "ja", "ko", "nl", "pt")

/** The language a note is written in, or null when the phone is not sure or cannot translate it. */
private suspend fun languageOf(text: String): String? {
    if (text.length < 12) return null
    val id = LanguageIdentification.getClient(LanguageIdentificationOptions.Builder().setConfidenceThreshold(0.8f).build())
    return try {
        TranslateLanguage.fromLanguageTag(id.identifyLanguage(text).await())
    } catch (e: CancellationException) {
        throw e
    } catch (e: Exception) {
        null
    } finally {
        id.close()
    }
}

private suspend fun translate(text: String, from: String, to: String): String? {
    if (ContentTranslation.fake) return text
    val translator = Translation.getClient(TranslatorOptions.Builder().setSourceLanguage(from).setTargetLanguage(to).build())
    return try {
        translator.downloadModelIfNeeded(DownloadConditions.Builder().build()).await()
        translator.translate(text).await()
    } catch (e: CancellationException) {
        throw e
    } catch (e: Exception) {
        null
    } finally {
        translator.close()
    }
}
