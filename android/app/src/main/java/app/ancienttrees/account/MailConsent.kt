package app.ancienttrees.account

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import org.json.JSONArray
import org.json.JSONObject

/**
 * MAIL CONSENT, on the account (Kit/MailConsent.swift; Hidde, 2026-12-08, "Ja,
 * bouw het"). Two choices, both off until asked for: the weekly tree mail and
 * product updates. The box on the email sign-up step turns both on; the Email
 * group in Settings turns each on or off. Kept on the server only
 * (supabase/mail-consent.sql), with the moment, the place and the exact words.
 *
 * The tick is made before there is an account: the sign-in request carries it
 * for a NEW account, and [pending] holds it in memory for an existing one until
 * Account stores the session. Nothing is written to the phone.
 */
object MailConsent {
    /** Null until the server answered: the Settings group shows only then. */
    var weekly by mutableStateOf<Boolean?>(null)
        private set
    var product by mutableStateOf<Boolean?>(null)
        private set

    /** A tick on the sign-up step waiting for the session: (where, words). Memory only. */
    @Volatile var pending: Pair<String, String>? = null

    /** What the sign-in request carries when the box is ticked. */
    fun signupData(words: String): JSONObject =
        JSONObject().put("mail_yes", "android-signup").put("mail_words", words)

    fun forget() { weekly = null; product = null }

    /** -signed-in -mailbox draws the group as a database with the table would. */
    fun drawForTest() { if (weekly == null) { weekly = false; product = false } }

    suspend fun load(account: Account) {
        val s = account.fresh() ?: run { forget(); return }
        val r = Supa.send("/rest/v1/mail_consent?select=weekly,product&user_id=eq.${s.userId}", method = "GET", token = s.accessToken)
        if (!r.ok) return
        val row = runCatching { JSONArray(r.body).optJSONObject(0) }.getOrNull()
        weekly = row?.optBoolean("weekly", false) ?: false
        product = row?.optBoolean("product", false) ?: false
    }

    /** One switch, or both from the sign-up box. Shown at once, put back if refused. */
    suspend fun set(account: Account, weekly: Boolean? = null, product: Boolean? = null, where: String, words: String) {
        val before = this.weekly to this.product
        weekly?.let { this.weekly = it }
        product?.let { this.product = it }
        val s = account.fresh()
        val body = JSONObject().put("p_where", where).put("p_words", words)
        weekly?.let { body.put("p_weekly", it) }
        product?.let { body.put("p_product", it) }
        val ok = s != null && Supa.send("/rest/v1/rpc/set_mail_consent", token = s.accessToken, body = body.toString()).ok
        if (!ok) { this.weekly = before.first; this.product = before.second }
    }

    /** Called once a session is stored: the tick an existing account made. */
    suspend fun recordPending(account: Account) {
        val p = pending ?: return
        pending = null
        set(account, weekly = true, product = true, where = p.first, words = p.second)
    }
}
