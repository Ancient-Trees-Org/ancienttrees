// The server, over plain HTTP: the same Supabase endpoints the iPhone calls in
// Kit/Account.swift, so no client library is added to the product.

package app.ancienttrees.account

import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

object Supa {
    const val URL_BASE = "https://caimvxiyrtifilimlkqw.supabase.co"
    const val KEY = "sb_publishable_qOTuw-LCejk2VhO2J6aXGQ_6X2O2mgb"

    /** The custom-scheme callback already on Supabase's redirect allow-list for the iPhone. */
    const val CALLBACK = "ancienttrees://auth-callback"

    /**
     * The sign-in mail's return (2026-12-13): the send-email hook reads the "?app="
     * and puts a link to our own /auth with the token hash in the mail, which the
     * phone hands straight to this app. On Supabase's allow-list (checked with
     * admin/generate_link the same day).
     */
    const val MAIL_RETURN = "https://ancienttrees.app/auth?app=android"

    /**
     * A TEST'S ANSWER FOR ONE ENDPOINT (2026-12-08, the sign-in form walk): an
     * androidTest sets it so /auth/v1/otp answers 200 without a mail going out;
     * a null from it lets the request reach the network as usual. Only
     * androidTest code in this module can reach it, and nothing sets it in the app.
     */
    @Volatile internal var testAnswer: ((String) -> Reply?)? = null

    data class Reply(val code: Int, val body: String) {
        val ok: Boolean get() = code in 200..299
    }

    /** One request with a timeout: a hang costs more than a refusal. Never throws. */
    suspend fun send(
        path: String,
        method: String = "POST",
        token: String? = null,
        body: String? = null,
        prefer: String? = null,
    ): Reply = withContext(Dispatchers.IO) {
        testAnswer?.invoke(path)?.let { return@withContext it }
        runCatching {
            val c = URL(URL_BASE + path).openConnection() as HttpURLConnection
            c.requestMethod = method
            c.connectTimeout = 20_000
            c.readTimeout = 20_000
            c.setRequestProperty("apikey", KEY)
            // ONLY WITH A BODY: storage refuses a DELETE that says JSON and carries none
            // ("Body cannot be empty when content-type is set to 'application/json'"),
            // so every photo and avatar removal from Android failed without a word (the
            // test-account walk, 2026-11-17: a removed tree's photographs stayed).
            if (body != null) c.setRequestProperty("Content-Type", "application/json")
            c.setRequestProperty("Authorization", "Bearer " + (token ?: KEY))
            prefer?.let { c.setRequestProperty("Prefer", it) }
            if (body != null) {
                c.doOutput = true
                c.outputStream.use { it.write(body.toByteArray()) }
            }
            try {
                val code = c.responseCode
                val stream = if (code in 200..299) c.inputStream else c.errorStream
                Reply(code, stream?.bufferedReader()?.use { it.readText() }.orEmpty())
            } finally {
                c.disconnect()
            }
        }.getOrElse {
            // A cancelled request stays cancelled: runCatching also catches the
            // coroutine's own CancellationException, which must travel on.
            if (it is kotlinx.coroutines.CancellationException) throw it
            Reply(0, "")
        }
    }

    suspend fun rows(path: String, token: String): List<JSONObject> = rowsOrNull(path, token).orEmpty()

    /**
     * Null when the read did not arrive, which is not the same as nothing there: without
     * signal My trees said "No trees yet" over eight trees (the walk on 16, 2026-12-16).
     */
    suspend fun rowsOrNull(path: String, token: String): List<JSONObject>? {
        val r = send(path, method = "GET", token = token)
        if (!r.ok) return null
        return runCatching {
            val a = JSONArray(r.body)
            (0 until a.length()).map { a.getJSONObject(it) }
        }.getOrNull()
    }

    suspend fun upsert(path: String, token: String, rows: JSONArray): Boolean =
        send(path, token = token, body = rows.toString(), prefer = "resolution=merge-duplicates,return=minimal").ok

    suspend fun delete(path: String, token: String): Boolean =
        send(path, method = "DELETE", token = token, prefer = "return=minimal").ok
}
