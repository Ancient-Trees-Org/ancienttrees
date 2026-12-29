// NOTIFICATIONS, the iPhone's Kit/Push.swift (Hidde, 2026-12-17: "Ja, via Google",
// "Ja, bewaar die"). The design: drafts/push-notifications-proposal-2026-12.md; the
// server's half: supabase/push.sql and scripts/push_send.py.
//
// Our own question first, once somebody is signed in and nothing else is up, then
// Android's. Three moments, each once per account and kept on the account (asked_why): the
// first tree page, a saved tree, a tree you added (Why below). One yes turns every kind on. The switches live on the account
// and the phone's code goes there at every launch: nothing is written here (hard rule 11).
//
// What Android forces: the code and the delivery are Google's (Firebase, only its
// messaging library), each switch is a notification channel, and before Android 13
// there is no question to ask: notifications are on until somebody turns them off.
//
// Off until the feed says "push": true and push_share reaches this account (data/app-switches.json), and
// res/values/firebase.xml is filled. -push draws it for the sweep.
package app.ancienttrees.account

import android.Manifest
import android.content.Context
import android.os.Build
import androidx.annotation.StringRes
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.core.app.NotificationManagerCompat
import app.ancienttrees.R
import app.ancienttrees.feed.LinkTarget
import app.ancienttrees.feed.WebLink
import app.ancienttrees.ui.AppSwitches
import com.google.firebase.FirebaseApp
import com.google.firebase.messaging.FirebaseMessaging
import kotlinx.coroutines.suspendCancellableCoroutine
import org.json.JSONObject
import kotlin.coroutines.resume

object Push {
    /** What the account keeps, a column each, and the kind a message carries. */
    enum class Kind(val column: String, val message: String) {
        TREE_LIVE("tree_live", "tree"),
        SAVED_PHOTO("saved_photo", "saved"),
        NEARBY("nearby", "nearby"),
        REACTIONS("reactions", "reactions"),
        FOLLOWERS("followers", "followers"),
        FOLLOWING("following", "following");

        companion object {
            fun of(message: String?): Kind = entries.firstOrNull { it.message == message } ?: REACTIONS
        }
    }

    /** The switches on the page, and Android's channels: four for the six columns
     *  (Push.swift Topic; Hidde, 2026-12-22, "Ja, bouw het"). */
    enum class Topic(val id: String, @StringRes val title: Int, val kinds: List<Kind>) {
        YOURS("yours", R.string.push_yours, listOf(Kind.TREE_LIVE, Kind.REACTIONS)),
        SAVED("saved", R.string.push_saved, listOf(Kind.SAVED_PHOTO)),
        FOLLOWING("following", R.string.push_following, listOf(Kind.FOLLOWERS, Kind.FOLLOWING)),
        TREES("trees", R.string.push_trees, listOf(Kind.NEARBY));

        companion object {
            fun of(kind: Kind): Topic = entries.first { kind in it.kinds }
        }
    }

    /** Does this account hear about trees to visit? The sender's own rule (Push.swift trees). */
    fun trees(context: Context): Boolean =
        if (faked) fakedTrees else hearsTrees(bucket, held, AppSwitches.pushTreesShare, AppSwitches.pushTreesLangs,
            context.resources.configuration.locales[0].language)
    fun hearsTrees(bucket: Int, held: Boolean, share: Int, langs: Set<String>, lang: String): Boolean =
        !held && within(bucket, share) && lang.take(2).lowercase() in langs
    /** The switches this account sees: no switch for messages it never gets. */
    fun topics(context: Context): List<Topic> = Topic.entries.filter { it != Topic.TREES || trees(context) }
    /** The one in ten that hears nothing about trees, so we can see whether they help. */
    private var held by mutableStateOf(false)
    /** A switch is on while anything under it is. */
    fun isOn(topic: Topic): Boolean = on?.let { on -> topic.kinds.any { on[it] == true } } ?: true

    const val LINK = "push_link"
    const val KIND = "push_kind"
    /** Which message it was, so scripts/push_report.py can say what gets opened. */
    val ABOUT = listOf("what", "lang", "tree", "form")  // form: with or without the question (push_learn.py)

    /** Null until the server answered, so a switch never shows a guess. */
    var on by mutableStateOf<Map<Kind, Boolean>?>(null)
        private set
    var mayAsk by mutableStateOf(false)
        private set
    /** The moments this account was asked at; null while the server has not said (Push.swift askedWhy). */
    var askedWhy by mutableStateOf<Set<String>?>(null)
        private set
    /** What was just saved or added, waiting for its question. In memory only. */
    var pending by mutableStateOf<Pending?>(null)
        private set
    data class Pending(val why: Why, val tree: String, val place: String = "")

    /** WHEN WE ASK (Push.swift Why; Hidde, 2026-12-28: "ja en eventueel een derde kans",
     *  "na het uploaden van een boom"). */
    enum class Why(val id: String) { FIRST("first"), SAVED("saved"), ADDED("added") }

    /** Which question may come now; what was just done goes before the general one (pure, tested). */
    fun due(ask: Boolean, asked: Set<String>?, pending: Why?): Why? =
        if (pending != null && asked != null && pending.id !in asked) pending else if (ask) Why.FIRST else null

    /** A real test session saves trees for real (SignedInRoundTrip): no question over it. */
    var muted = false

    /** A tree was saved or added by hand (never by a sync). */
    fun did(why: Why, tree: String, place: String = "") {
        val asked = askedWhy ?: return
        if (why.id in asked || allowed || muted) return
        pending = Pending(why, tree, place)
    }
    /** The save was taken back before its question came. */
    fun undid(why: Why) { if (pending?.why == why) pending = null }

    /** This account's number, 0 to 99; -1 for our own accounts; 100: not known yet (Push.swift bucket). */
    var bucket by mutableStateOf(100)
        private set
    /** Has this account got notifications yet? The one question every screen asks. */
    fun open(context: Context): Boolean =
        faked || AppSwitches.push && within(bucket, AppSwitches.pushShare) && available(context)
    fun within(bucket: Int, share: Int): Boolean = bucket < share
    var allowed by mutableStateOf(false)
        private set
    /** A tapped notification waiting for the catalogue (MainActivity opens it). */
    var tapped by mutableStateOf<String?>(null)

    private var token: String? = null

    /** Roughly where this phone is, for "Tree suggestions" and nothing else (Push.swift's Spot;
     *  Hidde, 2026-12-18). Rounded here, so the exact spot never leaves the phone; one per
     *  account, the last one. Location refused: what we had is wiped. */
    private sealed class Spot {
        data object Refused : Spot()
        data class At(val lat: Double, val lng: Double) : Spot()
    }
    private var spot: Spot? = null
    private var told: Spot? = null

    /** A tenth of a degree, about ten kilometres. */
    fun rough(lat: Double, lng: Double): Pair<Double, Double> = Math.round(lat * 10) / 10.0 to Math.round(lng * 10) / 10.0

    /** What the phone knows about where it is, while the app is open. No fix yet says nothing. */
    suspend fun here(context: Context, account: Account, granted: Boolean, at: Pair<Double, Double>?) {
        spot = if (!granted) Spot.Refused else at?.let { rough(it.first, it.second) }?.let { Spot.At(it.first, it.second) } ?: return
        tellSpot(context, account)
    }

    /** Only once the account has this phone's code, and only for who hears about trees with
     *  the switch on: nobody else's place is kept. */
    private suspend fun tellSpot(context: Context, account: Account) {
        val now = spot ?: return
        if (faked || token == null || now == told || !trees(context) || on?.get(Kind.NEARBY) != true) return
        val access = account.fresh()?.accessToken ?: return
        told = now
        val at = now as? Spot.At
        val ok = Supa.send("/rest/v1/rpc/set_push_place", token = access, body = JSONObject()
            .put("p_lat", at?.lat ?: JSONObject.NULL).put("p_lng", at?.lng ?: JSONObject.NULL).toString()).ok
        if (!ok) told = null
    }
    /** -push with -signed-in: drawn, nothing asked of the server. */
    var faked = false
    /** -pushfirst: an account that was never asked, so the question comes by itself. */
    var fakedFirst = false

    /** -push-trees: an account that hears about trees to visit. */
    var fakedTrees = false

    /** -pushdenied: somebody who said no, so the way back can be seen. */
    var fakedDenied = false

    /** False until the Firebase project's values are in the build. */
    fun available(context: Context): Boolean = faked || FirebaseApp.getApps(context).isNotEmpty()

    fun look(context: Context) {
        allowed = NotificationManagerCompat.from(context).areNotificationsEnabled() && !fakedDenied
    }

    /** The question exists from Android 13; null before it. */
    val permission: String? get() =
        if (Build.VERSION.SDK_INT >= 33) Manifest.permission.POST_NOTIFICATIONS else null

    /** WHO JUST SIGNED IN SEES A TREE FIRST (Push.swift arrivedAt; Hidde, 2026-12-23): since when,
     *  until they close their first tree page or come back an hour later. Null for everybody else. */
    var arrivedAt by mutableStateOf<Long?>(null)
        private set
    private var wasOut = false
    fun signedIn() { if (wasOut) { wasOut = false; arrived() } }
    fun arrived() { arrivedAt = System.currentTimeMillis() }
    fun leftATree() { arrivedAt = null }
    fun stillNew(since: Long?, now: Long) = since != null && now - since < 3_600_000

    /** At launch, on every return, and on a sign-in. */
    suspend fun refresh(context: Context, account: Account, lang: String) {
        if (!stillNew(arrivedAt, System.currentTimeMillis())) arrivedAt = null
        look(context)
        if (faked) {
            if (on == null) { on = Kind.entries.associateWith { true }; mayAsk = fakedFirst; askedWhy = emptySet() }
            return
        }
        if (!available(context)) return
        val access = account.fresh()?.accessToken ?: return
        val r = Supa.send("/rest/v1/rpc/push_state", token = access, body = "{}")
        if (r.ok) runCatching { JSONObject(r.body) }.getOrNull()?.let { j ->
            parse(j).let { on = it.first; mayAsk = it.second; bucket = it.third }
            held = j.optBoolean("held", false)
            askedWhy = asked(j)
        }
        if (allowed && open(context)) register(context, account, lang)
    }

    /** push_state()'s answer (pure, tested): the switches, and whether we may ask. */
    fun parse(j: JSONObject): Triple<Map<Kind, Boolean>, Boolean, Int> =
        Triple(Kind.entries.associateWith { j.optBoolean(it.column, true) }, j.optBoolean("ask", false), j.optInt("bucket", 100))

    /** The moments it was asked at; null from a server that does not keep them. */
    fun asked(j: JSONObject): Set<String>? =
        j.optJSONArray("asked")?.let { a -> (0 until a.length()).map(a::getString).toSet() }

    /** Google's code for this phone, handed to the account. */
    suspend fun register(context: Context, account: Account, lang: String) {
        if (faked) return
        val t = code() ?: return
        token = t
        val access = account.fresh()?.accessToken ?: return
        Supa.send("/rest/v1/rpc/register_push", token = access, body = JSONObject()
            .put("p_token", t).put("p_platform", "android").put("p_lang", lang)
            .put("p_tz", java.util.TimeZone.getDefault().id).toString())
        tellSpot(context, account)
    }

    private suspend fun code(): String? = suspendCancellableCoroutine { c ->
        runCatching {
            FirebaseMessaging.getInstance().token.addOnCompleteListener { c.resume(if (it.isSuccessful) it.result else null) }
        }.onFailure { c.resume(null) }
    }

    /** One switch: shown at once, put back when the account refuses. */
    suspend fun set(context: Context, account: Account, topic: Topic, value: Boolean) {
        val before = on ?: return
        on = before + topic.kinds.associateWith { value }
        if (faked) return
        val access = account.fresh()?.accessToken
        val ok = access != null && Supa.send("/rest/v1/rpc/set_push", token = access,
            body = JSONObject(topic.kinds.associate { "p_" + it.column to value }).toString()).ok
        if (!ok) { on = before; return }
        Measure.event("push-switch", mapOf("kind" to topic.id, "on" to if (value) "yes" else "no"))
        // Off: the account forgot the place (supabase/push.sql). On: it gets it again.
        if (topic == Topic.TREES) { told = null; tellSpot(context, account) }
    }

    /** Our own question was on screen: this account is not asked for this reason again,
     *  and after any question the general one never comes. */
    suspend fun asked(account: Account, why: Why) {
        mayAsk = false
        // A server that does not keep the moments yet takes no reason either.
        val keeps = askedWhy != null
        askedWhy = askedWhy?.plus(why.id)
        Measure.event("push-asked", mapOf("why" to why.id))
        if (faked) return
        val access = account.fresh()?.accessToken ?: return
        Supa.send("/rest/v1/rpc/push_asked", token = access,
            body = (if (keeps) JSONObject().put("p_why", why.id) else JSONObject()).toString())
    }

    /** Signed out: this phone hears nothing more. Google drops the code as well, so
     *  it goes quiet even when our own server never heard. */
    suspend fun signedOut(context: Context) {
        on = null; mayAsk = false; askedWhy = null; pending = null; bucket = 100; held = false; tapped = null; told = null; arrivedAt = null; wasOut = true
        if (faked || !available(context)) return
        val t = token
        token = null
        runCatching { FirebaseMessaging.getInstance().deleteToken() }
        NotificationManagerCompat.from(context).cancelAll()
        if (t != null) Supa.send("/rest/v1/rpc/unregister_push", body = JSONObject().put("p_token", t).toString())
    }

    /** Where a notification goes: a tree, a place (several new trees at once), the
     *  visitors' photographs, adding a tree, or Activity. */
    sealed class To {
        data class TreeAt(val id: String) : To()
        data class CityAt(val slug: String) : To()
        data object Visitors : To()
        data object Activity : To()
        data object Add : To()
    }

    /** Several new trees at once carry a "list" beside their link: Activity (Push.swift link). */
    fun link(data: Map<String, String>): String = data["list"] ?: data["link"] ?: "/activity"

    /** Null when the app has not heard of the tree yet, never its city instead. */
    fun route(link: String, lookup: WebLink.Lookup): To? {
        val path = link.substringBefore('#').substringBefore('?')
        if (path == "/activity") return To.Activity
        if (path == "/visitors") return To.Visitors
        if (path == "/add") return To.Add
        val fragment = link.substringAfter('#', "").ifEmpty { null }
        return when (val at = WebLink.parse(path, emptyMap(), fragment, lookup)) {
            is LinkTarget.TreeAt -> To.TreeAt(at.id)
            is LinkTarget.City -> if (path.trim('/').contains('/')) null else To.CityAt(at.slug)
            else -> null
        }
    }
}
