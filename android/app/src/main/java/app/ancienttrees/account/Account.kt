// Who is signed in, decided by the server (hard rule 11). The twin of ios
// Kit/Account.swift: an emailed sign-in link, Apple and Google, all landing on
// ancienttrees://auth-callback; sign out tells the server; deletion calls the same
// delete_user() the website and the iPhone call.
//
// The one thing kept on the phone is the session token ("device" in
// data/cross-device.json: a session identifies the device and never travels).
// A stored token signs nobody in by itself: at launch it is spent with the server
// first, and only the server's yes makes the app signed in.

package app.ancienttrees.account

import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import kotlinx.coroutines.NonCancellable
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import org.json.JSONObject
import java.net.URLEncoder

data class Session(
    val accessToken: String,
    val refreshToken: String,
    val expiresAt: Long,
    val userId: String,
    val email: String?,
) {
    val isFresh: Boolean get() = System.currentTimeMillis() < expiresAt - 60_000
}

sealed class SignIn {
    /** Not known yet: the stored token is still being checked with the server. */
    data object Checking : SignIn()
    data object SignedOut : SignIn()
    data object Working : SignIn()
    data class LinkSent(val email: String) : SignIn()
    data class SignedIn(val email: String?) : SignIn()
}

/** Problems a person can act on, as resource-free codes the screens word. */
/**
 * What came of deleting an account. "Nothing was deleted" is said only when the server
 * says the account is still there (a reader, 2026-12-28, who got the error over an
 * account that was gone): a lost answer is not a no, and a deleted account refuses its
 * session too. The iPhone's Account.Deletion.
 */
enum class Deletion { GONE, KEPT, UNCLEAR }

enum class Problem { NOT_AN_EMAIL, COULD_NOT_SEND, LINK_USED, GOOGLE_OFF, APPLE_OFF, NO_MAIL, TOO_SOON, NO_SIGNAL, CODE_SHORT, CODE_WRONG }

class Account(context: Context) {
    private val prefs = context.applicationContext.getSharedPreferences("auth", Context.MODE_PRIVATE)
    private val refreshLock = Mutex()

    var state by mutableStateOf<SignIn>(SignIn.Checking)
        private set
    private var problemState by mutableStateOf<Problem?>(null)
    /** Every problem a person meets is also one "signin_step" (Measure.signInStep). */
    var problem: Problem?
        get() = problemState
        private set(v) {
            if (v != null) Measure.signInStep("problem", mapOf("problem" to v.name.lowercase()))
            problemState = v
        }
    var session: Session? = null
        private set

    /**
     * The address mails went to since the app started, and how many. A second one to the
     * same address makes the first one's code worthless, so Check your email then says
     * which to use (2026-12-17, PostHog: a reader asked again after 90 seconds and typed
     * a code that no longer worked). In memory only.
     */
    private var mailed by mutableStateOf<Pair<String, Int>?>(null)
    fun mailedAgain(to: String): Boolean = mailed?.let { it.first == to && it.second > 1 } == true

    // MARK: launch

    /**
     * A REAL SESSION FOR A TEST (Account.swift's AT_TEST_SESSION; Hidde,
     * 2026-11-08 and 2026-11-10: "can you test with actual test accounts").
     * "access|refresh|userId|email" from scripts/test_session.py, on the test
     * account apptest@ancienttrees.app (ours, never a reader). Held in memory
     * only, never written to the phone, and the server still checks the token on
     * every call. Only a debuggable build reads it (MainActivity checks).
     */
    fun useTestSession(raw: String): Boolean {
        val p = raw.split("|")
        if (p.size != 4 || p[0].isEmpty()) return false
        testing = true
        session = Session(p[0], p[1], System.currentTimeMillis() + 50 * 60_000L, p[2], p[3])
        state = SignIn.SignedIn(p[3])
        problem = null
        return true
    }


    /**
     * -signed-in, THE SWEEP'S STAND-IN (Account.swift:207, the same family as
     * -at= and -collected=): a local session with no tokens, so save, the camera
     * and every gate act signed in and a walk measures the thing it tests, not
     * the sign-in sheet. It is not a way to sign in: there is no account behind
     * it, nothing is written to the phone, and every network call fails as it
     * would for an expired session. Only a debuggable build reads launch
     * arguments (LaunchArgs.from), so a release build never gets here.
     */
    fun useStandIn() {
        standIn = true
        testing = true
        session = Session("", "", Long.MAX_VALUE, STAND_IN_ID, "test@ancienttrees.app")
        state = SignIn.SignedIn("test@ancienttrees.app")
        problem = null
    }

    /** True under [useStandIn]: what the person does stays on screen, nothing is sent. */
    var standIn = false
        private set

    /** A session is stored on this phone: whoever opened the app is most likely let in. */
    val remembered: Boolean get() = !prefs.getString(KEY_REFRESH, null).isNullOrEmpty()

    /** Spend the stored token with the server; only its yes signs anybody in. */
    suspend fun restore() {
        val stored = prefs.getString(KEY_REFRESH, null)
        if (stored.isNullOrEmpty()) {
            state = SignIn.SignedOut
            return
        }
        // OPENED WITHOUT A SIGNAL (Hidde, 2026-11-18: the Play build came up signed
        // out on his phone with no internet): a refusal ends the session, no answer
        // only waits. Signed out on screen until the server says yes (hard rule 11),
        // but the token is kept and asked again, every few seconds and then every
        // minute, so the person is back the moment there is a signal, as on the
        // iPhone, without signing in again.
        var wait = 3_000L
        while (true) {
            val fresh = exchange(stored)
            // A link signed somebody in while this was on its way: theirs stands.
            if (session != null) return
            if (fresh != null) { store(fresh); return }
            session = null
            if (lastRefusal) { clear(); return }
            state = SignIn.SignedOut
            kotlinx.coroutines.delay(wait)
            wait = (wait * 2).coerceAtMost(60_000L)
            // Signed in another way meanwhile, or signed out on purpose: stop asking.
            if (prefs.getString(KEY_REFRESH, null) != stored || session != null) return
        }
    }

    // MARK: the emailed link

    /** [mail]: the sign-up box's data when ticked (MailConsent.signupData), kept by Supabase on an account it creates. */
    suspend fun sendLink(address: String, mail: JSONObject? = null) {
        val clean = address.trim()
        if (!clean.contains("@") || clean.length <= 3) {
            problem = Problem.NOT_AN_EMAIL
            return
        }
        // "Send another code" failing keeps Check your email up, as on the iPhone: the first
        // mail's code still works. It threw a phone back to the first step when the second
        // ask came 17 seconds after the first (PostHog, 2026-12-13; Supabase takes one a minute).
        val from = state as? SignIn.LinkSent
        state = SignIn.Working
        problem = null
        val back = URLEncoder.encode(Supa.MAIL_RETURN, "UTF-8")
        val body = JSONObject().put("email", clean).put("create_user", true)
            .apply { if (mail != null) put("data", mail) }.toString()
        linkStep(clean, from, send = { sendProblem(Supa.send("/auth/v1/otp?redirect_to=$back", body = body)) }) { s, p ->
            state = s
            problem = p
            // A refused second mail keeps the step up too, and sent nothing.
            if (s is SignIn.LinkSent && p == null) {
                mailed = clean to ((mailed?.takeIf { it.first == clean }?.second ?: 0) + 1)
                Measure.signInStep("mail_sent")
            }
        }
    }

    /**
     * THE CODE FROM THE MAIL (Account.swift verify(code:email:)). The sign-in
     * mail has carried the eight-digit code beside its button since the send-email
     * hook went live, and says "Type it in the app"; Android had no field for it,
     * so a person whose mail app could not hand the link back to us was stuck on
     * Check your email with the code in their hand (two readers by mail on launch
     * day, 2026-12-12: "I get the code but then there is nowhere to enter it").
     */
    suspend fun verify(code: String, email: String) {
        Measure.signInStep("code_tried")
        codeStep(email, code, send = { digits ->
            val r = Supa.send(
                "/auth/v1/verify",
                body = JSONObject().put("email", email).put("token", digits).put("type", "email").toString(),
            )
            if (r.ok) parse(r.body) else null
        }) { s, p, fresh ->
            if (fresh != null) store(fresh) else { state = s; problem = p }
        }
    }

    // MARK: Apple and Google, in a Custom Tab

    /** Which provider the last Custom Tab was opened for, so a refusal names the right one. */
    private var lastProvider = "google"

    /** The account sheet's work outlives the screen that asked, as [linkStep] does. */
    private val scope = kotlinx.coroutines.CoroutineScope(
        kotlinx.coroutines.SupervisorJob() + kotlinx.coroutines.Dispatchers.Main.immediate)

    /**
     * Android's own Google account sheet first (GoogleOneTap.kt), the Custom Tab
     * when the phone cannot show it.
     */
    fun openGoogle(context: Context) {
        val activity = with(GoogleOneTap) { context.activity() }
        if (activity == null) { openProvider(context, "google"); return }
        problem = null
        lastProvider = "google"
        Measure.signInStep("provider_opened", mapOf("method" to "google"))
        scope.launch {
            when (val o = GoogleOneTap.ask(activity)) {
                is GoogleOneTap.Outcome.Closed -> Measure.signInStep("closed", mapOf("method" to "google"))
                is GoogleOneTap.Outcome.Fallback -> {
                    Measure.signInStep("problem", mapOf("problem" to "sheet_" + o.why.lowercase().take(40)))
                    openProvider(activity, "google")
                }
                is GoogleOneTap.Outcome.Token -> signInWithGoogleToken(o.idToken, o.rawNonce)
            }
        }
    }

    /**
     * Google's account sheet over the wall, once per start of the app (the
     * caller keeps the once). Closing it leaves the wall; a phone that cannot
     * show it shows nothing.
     */
    fun offerGoogle(context: Context) {
        val activity = with(GoogleOneTap) { context.activity() } ?: return
        scope.launch {
            when (val o = GoogleOneTap.offer(activity)) {
                is GoogleOneTap.Outcome.Token -> {
                    Measure.signInAsk?.put("method", "google_sheet")
                    lastProvider = "google"
                    signInWithGoogleToken(o.idToken, o.rawNonce)
                }
                is GoogleOneTap.Outcome.Closed -> Measure.signInStep("closed", mapOf("method" to "google_sheet"))
                else -> {}
            }
        }
    }

    /** Spend Google's ID token with Supabase; only its yes signs anybody in. */
    internal suspend fun signInWithGoogleToken(idToken: String, rawNonce: String) = withContext(NonCancellable) {
        Measure.signInStep("came_back", mapOf("method" to "google"))
        state = SignIn.Working
        val r = Supa.send("/auth/v1/token?grant_type=id_token", body = GoogleOneTap.tokenBody(idToken, rawNonce))
        val fresh = if (r.ok) parse(r.body) else null
        if (fresh != null) store(fresh)
        else { state = SignIn.SignedOut; problem = Problem.GOOGLE_OFF }
    }

    /**
     * SIGN IN WITH APPLE ON ANDROID (2026-11-10): Supabase's ordinary Apple OAuth
     * redirect, the route the website takes (signin-js.ts atOAuth), so an account
     * made with Apple on an iPhone opens on an Android phone too. Apple answers
     * Supabase, Supabase answers ancienttrees://auth-callback, the iPhone's own
     * callback, already on the redirect allow-list. AllTrails, Airbnb and Strava
     * offer Apple on Android the same way. The redirect carries no name, so a
     * first Apple sign-in here gets a generated profile name, as the website's
     * fallback does; Edit profile changes it.
     */
    fun openApple(context: Context) = openProvider(context, "apple")

    /**
     * A CUSTOM TAB, Android's in-app browser for sign-in (the iPhone's
     * ASWebAuthenticationSession): the page opens over the app and the callback
     * brings the person straight back. With no browser that does Custom Tabs, the
     * phone's browser takes the same URL.
     */
    private fun openProvider(context: Context, provider: String) {
        problem = null
        lastProvider = provider
        Measure.signInStep("provider_opened", mapOf("method" to provider))
        val url = Uri.parse(authorizeUrl(provider))
        runCatching {
            androidx.browser.customtabs.CustomTabsIntent.Builder().setShowTitle(true).build().apply {
                intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            }.launchUrl(context, url)
        }.onFailure {
            runCatching { context.startActivity(Intent(Intent.ACTION_VIEW, url).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)) }
        }
    }

    /**
     * The callback from an emailed link or from Google. The refresh token in the
     * fragment is spent with the server rather than trusted, so a made-up link
     * signs nobody in. False for a link that carries no tokens.
     */
    suspend fun handleCallback(uri: Uri): Boolean {
        ownLinkHash(uri.toString())?.let { (hash, type) ->
            // ONCE PER HASH (Hidde's Samsung, 2026-12-13): the link reached this
            // twice in one second; the first signed him in, the second was refused
            // as used and put the wall back with "already used". Marked before the
            // first suspension, on the main thread, so a second delivery stops here.
            if (!spentHashes.add(hash)) return session != null
            return spendHash(hash, type)
        }
        // Supabase's own verify link, ending at MAIL_RETURN with the tokens in the
        // fragment: what this build gets while the hook still mails the old link
        // (Hidde's Samsung, 2026-12-13, the first try after the switch).
        val ours = uri.scheme == "https" && uri.host == "ancienttrees.app" && uri.path == "/auth"
        if (!ours && (uri.scheme != "ancienttrees" || uri.host != "auth-callback")) return false
        val f = fragment(uri.encodedFragment ?: uri.encodedQuery.orEmpty())
        val refresh = f["refresh_token"]
        // Back from the mail's link or the browser, with or without tokens (a refusal follows as a problem).
        Measure.signInStep("came_back")
        if (refresh.isNullOrEmpty()) {
            if (f.containsKey("error") || f.containsKey("error_description")) linkRefused(refusal(f, lastProvider))
            return false
        }
        linkTried()
        val fresh = exchange(refresh)
        if (fresh == null) {
            linkRefused(Problem.LINK_USED)
            return false
        }
        store(fresh)
        // After a restart there is no open ask to close (Measure.restartDone).
        Measure.restartDone(Measure.signInAsk, f["type"])?.let { Measure.event("signin_done", it) }
        return true
    }

    /**
     * THE MAIL'S OWN LINK (2026-12-13, drafts/convention-gaps-2026-12-13.md #2):
     * https://ancienttrees.app/auth?token_hash=..&type=.., tapped in the mail and
     * handed to the app by its verified App Link, with no supabase.co hop. The
     * hash is spent here, once; a used or expired one says so as the old link did.
     */
    // A USED LINK SIGNS NOBODY OUT (2026-12-16, PostHog, build 15: two phones signed in,
    // then met the old mail's link again a minute later, and the wall stood over an
    // account that was still good). A link can only add a session: while somebody is in,
    // or the stored token is still being checked, trying one shows nothing and a refusal
    // changes nothing. UsedLinkWalk.
    private val mayBeIn: Boolean get() = session != null || state is SignIn.Checking

    private fun linkTried() {
        if (mayBeIn) return
        state = SignIn.Working
        problem = null
    }

    private fun linkRefused(why: Problem) {
        if (mayBeIn) return
        state = SignIn.SignedOut
        problem = why
    }

    /** Token hashes this run has already spent or is spending (in memory only). */
    private val spentHashes = mutableSetOf<String>()

    private suspend fun spendHash(hash: String, type: String): Boolean = withContext(NonCancellable) {
        Measure.signInStep("came_back", mapOf("method" to "email_link"))
        linkTried()
        val r = Supa.send("/auth/v1/verify", body = hashBody(hash, type))
        val fresh = if (r.ok) parse(r.body) else null
        if (fresh == null) {
            linkRefused(Problem.LINK_USED)
            return@withContext false
        }
        store(fresh)
        Measure.restartDone(Measure.signInAsk, "email_link")?.let { Measure.event("signin_done", it) }
        true
    }

    // MARK: a token that will still be accepted

    /** Every write goes through here; at most one refresh is ever in flight. */
    suspend fun fresh(): Session? = refreshLock.withLock {
        val s = session ?: return@withLock null
        if (s.isFresh) return@withLock s
        val next = exchange(s.refreshToken)
        if (next != null) store(next) else if (lastRefusal) clear()
        session
    }

    // MARK: leaving

    suspend fun signOut() {
        val s = session
        clear()
        // scope=local: this phone only. Supabase's default ends EVERY session of the
        // account, the website's and the other phone's too (Hidde, 2026-12-20).
        if (s != null) Supa.send("/auth/v1/logout?scope=local", token = s.accessToken)
    }

    /**
     * The same delete_user() the website and the iPhone call. Saves and visits cascade.
     * From storage ONLY THE AVATAR goes, as on the iPhone (Account.swift): the
     * photographs of trees stay (Hidde, 2026-11-12: "het hele idee is toch dat we de
     * bomen houden als mensen hun account verwijderen"). Unguarded: an orphaned image
     * is a tidy-up job, an account that will not delete is a broken promise.
     * qa.py check_a_deleted_account_keeps_its_photographs() holds it.
     */
    suspend fun deleteAccount(): Deletion {
        val s = fresh()?.takeIf { it.isFresh } ?: return Deletion.UNCLEAR
        Supa.send("/storage/v1/object/avatars/${s.userId}/avatar.jpg", method = "DELETE", token = s.accessToken)
        val ok = Supa.send("/rest/v1/rpc/delete_user", token = s.accessToken, body = "{}").ok
        val outcome = if (ok) Deletion.GONE
            else stillThere(Supa.send("/auth/v1/user", method = "GET", token = s.accessToken))
        if (outcome == Deletion.GONE) clear()
        return outcome
    }

    fun dismissProblem() {
        problem = null
        if (state is SignIn.LinkSent || state is SignIn.Working) state = SignIn.SignedOut
    }

    /** The address "Use a different address" puts back in the field; read once by the sheet. */
    var addressToFix by mutableStateOf<String?>(null)

    /**
     * "Use a different address" on the check-your-email step (Account.swift
     * useDifferentAddress, 2026-11-16): back to the field with the address in
     * it. Nothing is signed out, because nothing was signed in.
     */
    fun useDifferentAddress() {
        val sent = state as? SignIn.LinkSent ?: return
        Measure.signInStep("different_address")
        problem = null
        addressToFix = sent.email
        state = SignIn.SignedOut
    }

    // MARK: inside

    private var lastRefusal = false

    private suspend fun exchange(refresh: String): Session? {
        val r = Supa.send(
            "/auth/v1/token?grant_type=refresh_token",
            body = JSONObject().put("refresh_token", refresh).toString(),
        )
        lastRefusal = refused(r)
        return if (r.ok) parse(r.body) else null
    }

    /** True while signed in through [useTestSession]: nothing is written to the phone. */
    private var testing = false

    private fun store(s: Session) {
        session = s
        if (testing) { state = SignIn.SignedIn(s.email); problem = null; return }
        state = SignIn.SignedIn(s.email)
        problem = null
        prefs.edit().putString(KEY_REFRESH, s.refreshToken).apply()
    }

    private fun clear() {
        session = null
        state = SignIn.SignedOut
        prefs.edit().remove(KEY_REFRESH).apply()
    }

    companion object {
        /**
         * ONLY THE SERVER'S OWN NO ENDS A SESSION, the iPhone's rule (Account.swift
         * refresh(), 2026-10-08; here since 2026-12-20). Supabase refuses a refresh token
         * with a 400 or 401 carrying JSON. A 429, a 403 or 407 from a hotel's proxy, a 408
         * or a login page is somebody in between: the token is kept and asked again.
         */
        fun refused(r: Supa.Reply): Boolean =
            (r.code == 400 || r.code == 401) && runCatching { JSONObject(r.body) }.isSuccess

        /**
         * The token hash and its type from the mail's own link
         * (https://ancienttrees.app/auth?token_hash=..&type=..), or null for any
         * other address. Only our own host over https: a look-alike signs nobody in
         * anyway, since the server spends the hash, but it is never even sent.
         */
        fun ownLinkHash(url: String): Pair<String, String>? {
            val u = runCatching { java.net.URI(url) }.getOrNull() ?: return null
            if (u.scheme != "https" || u.host != "ancienttrees.app" || u.path != "/auth") return null
            val q = (u.rawQuery ?: return null).split('&').mapNotNull {
                val i = it.indexOf('=')
                if (i <= 0) null else it.substring(0, i) to java.net.URLDecoder.decode(it.substring(i + 1), "UTF-8")
            }.toMap()
            val hash = q["token_hash"]?.takeIf { it.isNotBlank() } ?: return null
            return hash to (q["type"]?.takeIf { it.isNotBlank() } ?: "email")
        }

        /**
         * What a callback without tokens was refused for. Supabase's own mail link says
         * error_code=otp_expired for a used or old one, which is the link's fault and never
         * Google's (a phone that only ever used email read "Google sign-in is not switched on").
         */
        fun refusal(f: Map<String, String>, provider: String): Problem = when {
            f["error_code"] == "otp_expired" -> Problem.LINK_USED
            provider == "apple" -> Problem.APPLE_OFF
            else -> Problem.GOOGLE_OFF
        }

        /** The body POST /auth/v1/verify takes for a token hash (Supabase's verifyOtp). */
        fun hashBody(hash: String, type: String): String =
            JSONObject().put("token_hash", hash).put("type", type).toString()

        private const val KEY_REFRESH = "session.refresh"
        const val STAND_IN_ID = "00000000-0000-0000-0000-000000000000"

        /**
         * THE LINK IS ASKED FOR TO THE END, WHOEVER ASKED (Hidde's Samsung, 2026-12-08,
         * build 12's sign-in wall: "de button blijft bij me vastlopen"). "Send another
         * link" lives on Check your email, and the step it starts takes that screen away
         * (Working shows the form), so the screen's own coroutine scope was cancelled
         * mid-request: the state stayed Working, the button spun for good and no link
         * left. The request and its answer now finish whatever happens to the screen,
         * as the iPhone's unstructured Task does.
         */
        internal suspend fun linkStep(
            clean: String,
            back: SignIn?,
            send: suspend () -> Problem?,
            set: (SignIn, Problem?) -> Unit,
        ) = withContext(NonCancellable) {
            val refused = send()
            if (refused == null) set(SignIn.LinkSent(clean), null) else set(back ?: SignIn.SignedOut, refused)
        }

        /**
         * Why no mail left, or null when one did (2026-12-16: four phones read "try again in
         * a minute", one of them five times in a row, and nobody could say why). The
         * send-email hook refuses an address whose domain takes no mail ("undeliverable:"),
         * which no minute mends; the website has said so since 2026-11-18.
         */
        fun sendProblem(r: Supa.Reply): Problem? = when {
            r.ok -> null
            "undeliverable:" in r.body -> Problem.NO_MAIL
            r.code == 429 -> Problem.TOO_SOON
            r.code == 0 -> Problem.NO_SIGNAL
            else -> Problem.COULD_NOT_SEND
        }

        /** The fewest digits Sign in takes (Account.swift shortestCode). The mail's code has
         *  eight today and six, the convention, once Supabase says so; the field sends by
         *  itself at AppSwitches.codeLength, which the feed names (Hidde, 2026-12-15). */
        const val SHORTEST_CODE = 6

        /**
         * One try of a typed code: too short says so and sends nothing; a refusal
         * keeps Check your email up with the address, so they can fix a digit or
         * ask again. Finishes whatever happens to the screen, as [linkStep] does.
         */
        internal suspend fun codeStep(
            email: String,
            code: String,
            send: suspend (String) -> Session?,
            set: (SignIn, Problem?, Session?) -> Unit,
        ) = withContext(NonCancellable) {
            val digits = code.filter(Char::isDigit)
            if (digits.length < SHORTEST_CODE) {
                set(SignIn.LinkSent(email), Problem.CODE_SHORT, null)
                return@withContext
            }
            // No Working here: Working shows the form, and the code step stays on
            // Check your email while it asks (the button shows the wait).
            val fresh = send(digits)
            if (fresh != null) set(SignIn.SignedIn(fresh.email), null, fresh)
            else set(SignIn.LinkSent(email), Problem.CODE_WRONG, null)
        }

        /** Supabase's authorize URL for one provider, coming back to the app's callback. */
        fun authorizeUrl(provider: String): String =
            "${Supa.URL_BASE}/auth/v1/authorize?provider=$provider" +
                // Google's account chooser every time (Hidde, 2026-11-24, on his
                // Samsung: "i cant switch account and i dont know the account it
                // suggests"). Without it Google silently takes whatever account the
                // browser behind the Custom Tab is signed in to. Supabase passes
                // extra query parameters on to the provider.
                (if (provider == "google") "&prompt=select_account" else "") +
                "&redirect_to=" + URLEncoder.encode(Supa.CALLBACK, "UTF-8")

        /** Supabase's token reply; null when it carries no tokens. */
        fun parse(body: String, now: Long = System.currentTimeMillis()): Session? = runCatching {
            val j = JSONObject(body)
            val access = j.optString("access_token")
            val refresh = j.optString("refresh_token")
            if (access.isEmpty() || refresh.isEmpty()) return@runCatching null
            val user = j.optJSONObject("user")
            Session(
                accessToken = access,
                refreshToken = refresh,
                expiresAt = now + j.optLong("expires_in", 3600) * 1000,
                userId = user?.optString("id").orEmpty(),
                email = user?.let { if (it.isNull("email")) null else it.optString("email") },
            )
        }.getOrNull()

        /** /auth/v1/user's answer after a delete that did not say yes. */
        fun stillThere(r: Supa.Reply): Deletion {
            val j = runCatching { JSONObject(r.body) }.getOrNull() ?: return Deletion.UNCLEAR
            return when {
                r.code == 200 && j.optString("id").isNotEmpty() -> Deletion.KEPT
                j.optString("error_code") == "user_not_found" -> Deletion.GONE
                else -> Deletion.UNCLEAR
            }
        }

        /** "a=1&b=two" from a callback's fragment, decoded. */
        fun fragment(raw: String): Map<String, String> =
            raw.split("&").mapNotNull { pair ->
                val i = pair.indexOf('=')
                if (i <= 0) null else pair.substring(0, i) to java.net.URLDecoder.decode(pair.substring(i + 1), "UTF-8")
            }.toMap()
    }
}
