// GOOGLE SIGN-IN WITH THE PHONE'S OWN ACCOUNT CHOOSER (Hidde, 2026-12-13,
// "lets do it their way then"). Until build 14 "Continue with Google" opened
// Google's web page in a Custom Tab. Unless Chrome was already signed in, that
// page asked for an address and a password, and 1 in 4 who tapped Google never
// came back (PostHog, 12 to 13 December: 17 of 59 phones left at the wall).
// AllTrails and Airbnb on Android show Android's own sheet instead: the Google
// accounts already on the phone, one tap. That sheet is Credential Manager's
// Sign in with Google (developer.android.com/identity/sign-in/credential-manager-siwg).
//
// The ID token it hands back goes to Supabase's id_token grant, with the same
// web client id Supabase's Google provider already holds, so the account is the
// one the Custom Tab, the iPhone and the website sign in to. Anything that
// goes wrong on the phone's side (no Google Play services, the Android client
// not yet registered in Google Cloud, no account) falls back to the Custom Tab,
// so nobody is worse off than before. A person who closes the sheet is left on
// the wall, as a closed Custom Tab left them.
package app.ancienttrees.account

import android.app.Activity
import android.content.Context
import android.content.ContextWrapper
import androidx.credentials.CredentialManager
import androidx.credentials.CustomCredential
import androidx.credentials.GetCredentialRequest
import androidx.credentials.exceptions.GetCredentialCancellationException
import androidx.credentials.exceptions.GetCredentialException
import com.google.android.libraries.identity.googleid.GetGoogleIdOption
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption
import com.google.android.libraries.identity.googleid.GoogleIdTokenCredential
import org.json.JSONObject
import java.security.MessageDigest
import java.security.SecureRandom

object GoogleOneTap {
    /**
     * The web client of Supabase's Google provider (read from Supabase's own
     * authorize redirect, 2026-12-13). The ID token is made out to it, which
     * is what Supabase checks. Empty switches the sheet off: the Custom Tab only.
     */
    const val WEB_CLIENT_ID = "879744331150-u1bi29bltqrdep9lqcesshjs89iu4g6t.apps.googleusercontent.com"

    /** What came of one try. */
    sealed class Outcome {
        data class Token(val idToken: String, val rawNonce: String) : Outcome()
        data object Closed : Outcome()
        /** Anything else: the caller opens the Custom Tab. `why` is a class name, nothing personal. */
        data class Fallback(val why: String) : Outcome()
    }

    /** A fresh random nonce; Google gets its SHA-256, Supabase the raw one. */
    fun rawNonce(): String {
        val b = ByteArray(24)
        SecureRandom().nextBytes(b)
        return b.joinToString("") { "%02x".format(it) }
    }

    fun sha256(s: String): String =
        MessageDigest.getInstance("SHA-256").digest(s.toByteArray()).joinToString("") { "%02x".format(it) }

    /** The body of Supabase's /auth/v1/token?grant_type=id_token (pure, tested). */
    fun tokenBody(idToken: String, rawNonce: String): String =
        JSONObject().put("provider", "google").put("id_token", idToken).put("nonce", rawNonce).toString()

    fun Context.activity(): Activity? {
        var c: Context? = this
        while (c is ContextWrapper) {
            if (c is Activity) return c
            c = c.baseContext
        }
        return null
    }

    /** Android's account sheet after a tap on Continue with Google. Never throws. */
    suspend fun ask(activity: Activity): Outcome {
        if (WEB_CLIENT_ID.isEmpty()) return Outcome.Fallback("off")
        val raw = rawNonce()
        return request(activity, raw, GetSignInWithGoogleOption.Builder(WEB_CLIENT_ID).setNonce(sha256(raw)).build())
    }

    // THE SHEET RISES WITH THE WALL (Hidde, 2026-12-13, "Yes, all four", after
    // 66 of 487 new Android phones saw the wall and tapped nothing). Google's
    // implementation guide asks first with GetGoogleIdOption, the bottom sheet of
    // the accounts on the phone: accounts that signed in to us before first, with
    // auto-select, so a reinstall or a new phone signs in with no tap; then every
    // account on the phone. The button flow above is for after that sheet was
    // closed (developer.android.com/identity/sign-in/credential-manager-siwg-implementation).
    // Nothing here ever opens a Custom Tab: a phone that cannot show the sheet
    // simply leaves the wall as it is.

    /** The bottom sheet when the wall appears. Never throws; null = nothing to show. */
    suspend fun offer(activity: Activity): Outcome? {
        if (WEB_CLIENT_ID.isEmpty()) return null
        for (returning in listOf(true, false)) {
            val raw = rawNonce()
            val option = GetGoogleIdOption.Builder()
                .setServerClientId(WEB_CLIENT_ID)
                .setFilterByAuthorizedAccounts(returning)
                .setAutoSelectEnabled(returning)
                .setNonce(sha256(raw))
                .build()
            when (val o = request(activity, raw, option)) {
                is Outcome.Token, is Outcome.Closed -> return o
                is Outcome.Fallback -> if (o.why != "NoCredentialException") return null
            }
        }
        return null
    }

    private suspend fun request(activity: Activity, raw: String, option: androidx.credentials.CredentialOption): Outcome {
        val request = GetCredentialRequest.Builder().addCredentialOption(option).build()
        // OFF THE MAIN THREAD (2026-12-23): the call into the phone's account service held a
        // new reader's screen for six seconds under the wall (app_hang, build 16, Android 15).
        // Credential Manager takes the call on any thread and shows its sheet itself.
        return kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.IO) { try {
            val cred = CredentialManager.create(activity).getCredential(activity, request).credential
            if (cred is CustomCredential && cred.type == GoogleIdTokenCredential.TYPE_GOOGLE_ID_TOKEN_CREDENTIAL)
                Outcome.Token(GoogleIdTokenCredential.createFrom(cred.data).idToken, raw)
            else Outcome.Fallback("unexpected_credential")
        } catch (e: GetCredentialCancellationException) {
            Outcome.Closed
        } catch (e: GetCredentialException) {
            Outcome.Fallback(e.javaClass.simpleName)
        } catch (e: kotlinx.coroutines.CancellationException) {
            throw e
        } catch (e: Exception) {
            Outcome.Fallback(e.javaClass.simpleName)
        } }
    }
}
