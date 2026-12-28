// Screens/Activity.swift: the hearts other people gave your photographs,
// behind the bell top right of Discover (Hidde, 2026-11-22: the bell "voor nu
// is het ok"). Instagram's Activity: one row per photograph, bundled, New above
// Earlier, the photograph at the row's end, a tap opens the tree. From
// my_activity() (supabase/follow-activity.sql; since 2026-11-24 a new follower
// too, "X started following you." with Follow back); opening it calls
// activity_seen(), so the dot goes on every device. Nothing kept on the phone.

package app.ancienttrees.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.platform.testTag
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import kotlinx.coroutines.launch
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.res.stringResource
import app.ancienttrees.R
import app.ancienttrees.account.Supa
import app.ancienttrees.feed.Catalogue
import org.json.JSONArray
import org.json.JSONObject

object ActivityStore {
    /** One row of my_activity (supabase/follow-activity.sql): a heart (one per
     *  photograph, bundled) or a new follower (Hidde, 2026-11-24), Activity.swift's Row. */
    data class Row(
        val photoId: String,
        val treeId: String?,
        val hearts: Int,
        val latestAt: String,
        val names: List<String>,
        val avatars: List<String>,
        val isNew: Boolean,
        val kind: String = "heart",
        val userId: String? = null,
        val following: Boolean = false,
    ) {
        val isFollow: Boolean get() = kind == "follow"
        val key: String get() = if (isFollow) "f" + (userId ?: latestAt) else photoId
    }

    /** Follow back, or take it back: the pill moves at once (Activity.swift setFollowing). */
    fun setFollowing(userId: String, on: Boolean) {
        val i = rows.indexOfFirst { it.isFollow && it.userId == userId }
        if (i >= 0) rows[i] = rows[i].copy(following = on)
    }

    val rows = mutableStateListOf<Row>()
    var loaded by mutableStateOf(false)
    /** Rows that came after you last opened Activity: the count on the bell
     *  (NewCount below, Activity.swift unread). my_activity is newest first, so
     *  the new rows lead; the bell asks for 10, enough to know when to say "9+". */
    var unread by mutableStateOf(0)
    val fresh: Boolean get() = unread > 0

    suspend fun load(token: String?, n: Int = 60) {
        if (token == null) { rows.clear(); unread = 0; return }
        val r = Supa.send("/rest/v1/rpc/my_activity", token = token, body = JSONObject().put("n", n).toString())
        if (!r.ok) return
        runCatching {
            val a = JSONArray(r.body)
            val got = (0 until a.length()).map { i ->
                val o = a.getJSONObject(i)
                fun list(k: String): List<String> = o.optJSONArray(k)?.let { arr -> (0 until arr.length()).map { arr.optString(it) } } ?: emptyList()
                fun str(k: String): String? = if (o.isNull(k)) null else o.optString(k).ifEmpty { null }
                Row(str("photo_id") ?: "", str("tree_id"), o.optInt("hearts"),
                    o.optString("latest_at"), list("names"), list("avatars"), o.optBoolean("is_new"),
                    kind = str("kind") ?: "heart", userId = str("user_id"), following = o.optBoolean("following"))
            }
            rows.clear(); rows.addAll(got)
            loaded = true
            unread = got.count { it.isNew }
        }
    }

    suspend fun seen(token: String?) {
        if (token == null) return
        if (Supa.send("/rest/v1/rpc/activity_seen", token = token, body = "{}").ok) unread = 0
    }
}

/** The bell top right of the Feed since 2026-11-26 (Activity.swift ActivityBell): the count of what is new (Hidde, 2026-12-14). */
@Composable
fun ActivityBell(token: suspend () -> String?, open: () -> Unit) {
    LaunchedEffect(Unit) { ActivityStore.load(token(), 10) }
    // Spoken as the iPhone says it (Activity.swift), never the test name.
    HeaderDisc(Sym.Bell, "activity-bell", count = ActivityStore.unread,
        label = stringResource(if (ActivityStore.fresh) R.string.activity_new_label else R.string.activity_title), onClick = open)
}

/**
 * ONE ROUND BUTTON FOR EVERY TAB'S HEADER (Style.swift HeaderDisc, Hidde 2026-11-26):
 * a 44 dp white disc with a hairline and a soft shadow, a 24 dp glyph in ink, the
 * count of what is new (NewCount).
 */
@Composable
fun HeaderDisc(glyph: androidx.compose.ui.graphics.vector.ImageVector, tag: String, count: Int = 0, label: String = tag, onClick: () -> Unit) {
    val brand = Brand.colors
    // The disc clips to its circle, so the count stands beside it in an
    // outer box, its middle on the disc's edge (data/new-count.json `edge`).
    Box {
        Box(
            contentAlignment = Alignment.Center,
            modifier = Modifier
                .size(44.dp)
                .shadow(2.dp, CircleShape, ambientColor = Color.Black.copy(alpha = 0.06f), spotColor = Color.Black.copy(alpha = 0.06f))
                .clip(CircleShape)
                .background(brand.surface)
                .border(1.dp, brand.hairline, CircleShape)
                .clickable(role = androidx.compose.ui.semantics.Role.Button, onClick = onClick)
                .semantics { contentDescription = label }
                .testTag(tag),
        ) {
            Icon(glyph, null, tint = brand.ink, modifier = Modifier.size(24.dp))
        }
        if (count > 0) NewCount(count, Modifier.align(Alignment.TopEnd).offset(x = 4.dp, y = (-4).dp))
    }
}

/**
 * THE COUNT ON THE BELL (Style.swift NewCount; Hidde, 2026-12-14: the dot was
 * "raar klein", then "Ja, B op 20"): a red 20 badge in a 2 white ring, 12 bold,
 * one digit a true circle, "9+" past nine as a pill. Numbers in
 * data/new-count.json; qa check_the_count_on_the_bell_is_one_look().
 */
@Composable
fun NewCount(count: Int, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    Box(
        contentAlignment = Alignment.Center,
        modifier = modifier
            .heightIn(min = 20.dp, max = 20.dp)
            .widthIn(min = 20.dp)
            .background(Color(0xFFD8573F), CircleShape)
            .border(2.dp, brand.surface, CircleShape)
            // 4 beside the text, inside the 2 ring.
            .padding(horizontal = if (count > 9) 6.dp else 0.dp),
    ) {
        Text(
            if (count > 9) "9+" else count.toString(),
            color = Color.White,
            fontSize = 12.sp,
            fontWeight = FontWeight.Bold,
            lineHeight = 12.sp,
            maxLines = 1,
            style = androidx.compose.material3.LocalTextStyle.current.copy(fontFeatureSettings = "tnum"),
        )
    }
}

@Composable
fun ActivityPage(catalogue: Catalogue, act: DiscoverActions, onBack: () -> Unit) {
    val brand = Brand.colors
    LaunchedEffect(Unit) {
        val t = act.token()
        ActivityStore.load(t)
        ActivityStore.seen(t)
    }
    Column(Modifier.fillMaxSize().background(brand.ground)) {
        PushedBar(stringResource(R.string.activity_title), onBack)
        // Pull to refresh, as Instagram's Activity (Hidde, 2026-11-22, "5 ja"; Activity.swift).
        PullRefresh({ val t = act.token(); ActivityStore.load(t); ActivityStore.seen(t) }) {
        LazyColumn(Modifier.fillMaxSize()) {
            // No line saying what lands here (Activity.swift; Hidde, 2026-11-30).
            val fresh = ActivityStore.rows.filter { it.isNew }
            val old = ActivityStore.rows.filter { !it.isNew }
            if (fresh.isNotEmpty()) {
                item { Day(stringResource(R.string.activity_day_new)) }
                items(fresh, key = { "n" + it.key }) { ActivityRow(it, catalogue, act) }
            }
            if (old.isNotEmpty()) {
                item { Day(stringResource(R.string.activity_day_earlier)) }
                items(old, key = { "o" + it.key }) { ActivityRow(it, catalogue, act) }
            }
            if (ActivityStore.loaded && ActivityStore.rows.isEmpty()) {
                item {
                    Text(stringResource(R.string.activity_empty),
                        fontSize = 15.sp, color = brand.inkSoft, modifier = Modifier.padding(16.dp))
                }
            }
        }
        }
    }
}

@Composable
private fun Day(title: String) {
    // Instagram's notification headings, plain 17 semibold, never the brand's black (2026-11-26).
    Text(title, fontWeight = FontWeight.SemiBold, fontSize = 17.sp, color = Brand.colors.ink,
        modifier = Modifier.padding(start = 16.dp, top = 14.dp, bottom = 4.dp))
}

/** One face, the hearts row's 30 dp circle (Activity.swift ActivityFace). */
@Composable
private fun Face(name: String, avatar: String?) {
    val brand = Brand.colors
    Box(
        Modifier.size(30.dp).clip(CircleShape).background(Color(0xFFE4EBD6)).border(2.dp, brand.ground, CircleShape),
        contentAlignment = Alignment.Center,
    ) {
        if (avatar != null) RemoteImage(avatar, null, Modifier.fillMaxSize())
        else Text(name.take(1).uppercase(), fontSize = 12.sp, fontWeight = FontWeight.Bold, color = brand.moss)
    }
}

/** A NEW FOLLOWER (Hidde, 2026-11-24; Activity.swift followRow): their face,
 *  "X started following you.", Follow back or Following, Find people's pill. */
@Composable
private fun FollowRow(r: ActivityStore.Row, act: DiscoverActions) {
    val brand = Brand.colors
    val scope = androidx.compose.runtime.rememberCoroutineScope()
    val name = r.names.firstOrNull() ?: stringResource(R.string.discover_a_visitor)
    val followed = boldArgs(stringResource(R.string.activity_followed), SpanStyle(fontWeight = FontWeight.Bold), name)
    val words = buildAnnotatedString {
        append(followed)
        append("  ")
        withStyle(SpanStyle(color = brand.inkSoft)) { append(SentAgo.short(r.latestAt) ?: "") }
    }
    Row(
        Modifier
            .fillMaxWidth()
            .background(if (r.isNew) brand.moss.copy(alpha = 0.08f) else Color.Transparent)
            .padding(horizontal = 16.dp, vertical = 6.dp)
            .testTag("activity-row"),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Row(
            Modifier.weight(1f).clickable { r.userId?.let { act.openPerson(it) } }.padding(vertical = 4.dp)
                .testTag("activity-follow-open"),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            Box(Modifier.size(44.dp, 40.dp), contentAlignment = Alignment.Center) {
                Face(name, r.avatars.firstOrNull()?.ifEmpty { null })
            }
            Text(words, fontSize = 14.sp, color = brand.ink, modifier = Modifier.weight(1f))
        }
        val on = r.following
        FollowPill(
            if (on) androidx.compose.ui.res.stringResource(app.ancienttrees.R.string.people_following_state)
            else androidx.compose.ui.res.stringResource(app.ancienttrees.R.string.people_follow_back),
            on, "activity-follow",
        ) {
            val id = r.userId ?: return@FollowPill
            ActivityStore.setFollowing(id, !on)
            scope.launch { if (!act.follow(id, !on)) ActivityStore.setFollowing(id, on) }
        }
    }
}

@Composable
private fun ActivityRow(r: ActivityStore.Row, catalogue: Catalogue, act: DiscoverActions) {
    if (r.isFollow) { FollowRow(r, act); return }
    val brand = Brand.colors
    val tree = r.treeId?.let { catalogue.tree(it) }
    // The very picture the heart is on (Activity.swift heartRow).
    val pid = r.photoId.lowercase()
    val shot = tree?.shots?.firstOrNull { it.like == pid } ?: tree?.shots?.firstOrNull { it.sighting == pid } ?: tree?.photo
    val visitor = stringResource(R.string.discover_a_visitor)
    val a = r.names.firstOrNull() ?: visitor
    val t = tree?.name ?: stringResource(R.string.activity_a_tree)
    val bold = SpanStyle(fontWeight = FontWeight.Bold)
    val said = when {
        r.hearts <= 1 -> boldArgs(stringResource(R.string.activity_heart_one), bold, a, t)
        r.hearts == 2 && r.names.size > 1 -> boldArgs(stringResource(R.string.activity_heart_two), bold, a, r.names[1], t)
        else -> boldArgs(androidx.compose.ui.res.pluralStringResource(R.plurals.activity_heart_many, r.hearts - 1), bold, a, r.hearts - 1, t)
    }
    val words = buildAnnotatedString {
        append(said)
        append("  ")
        withStyle(SpanStyle(color = brand.inkSoft)) { append(SentAgo.short(r.latestAt) ?: "") }
    }
    Row(
        Modifier
            .fillMaxWidth()
            .background(if (r.isNew) brand.moss.copy(alpha = 0.08f) else Color.Transparent)
            .clickable { tree?.let { act.openTree(it) } }
            .padding(horizontal = 16.dp, vertical = 10.dp)
            .testTag("activity-row"),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Box(Modifier.size(44.dp, 40.dp)) {
            val n = maxOf(1, minOf(2, r.names.size))
            for (i in 0 until n) {
                val name = r.names.getOrNull(i) ?: visitor
                val av = r.avatars.getOrNull(i)?.ifEmpty { null }
                Box(Modifier.offset(x = (i * 14).dp, y = if (n == 1) 5.dp else (i * 10).dp)) {
                    Box(
                        Modifier.size(30.dp).clip(CircleShape).background(Color(0xFFE4EBD6)).border(2.dp, brand.ground, CircleShape),
                        contentAlignment = Alignment.Center,
                    ) {
                        if (av != null) RemoteImage(av, null, Modifier.fillMaxSize())
                        else Text(name.take(1).uppercase(), fontSize = 12.sp, fontWeight = FontWeight.Bold, color = brand.moss)
                    }
                }
            }
        }
        Text(words, fontSize = 14.sp, color = brand.ink, modifier = Modifier.weight(1f))
        shot?.let {
            RemoteImage(it.card, null, Modifier.size(48.dp).clip(RoundedCornerShape(8.dp)))
        }
    }
}

/**
 * Pull to refresh (Material's PullToRefreshBox), the iPhone's .refreshable. [under]: how tall the
 * header pinned over the list is; the spinner comes out from under it. Without that it turned
 * behind the header on Discover and the Feed and a pull showed nothing (Hidde on his Samsung,
 * 2026-12-28: "bij android kan je de feed niet vernieuwen").
 */
@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
fun PullRefresh(onRefresh: suspend () -> Unit, under: androidx.compose.ui.unit.Dp = 0.dp, content: @Composable () -> Unit) {
    val scope = androidx.compose.runtime.rememberCoroutineScope()
    var refreshing by androidx.compose.runtime.remember { mutableStateOf(false) }
    val state = androidx.compose.material3.pulltorefresh.rememberPullToRefreshState()
    androidx.compose.material3.pulltorefresh.PullToRefreshBox(
        state = state,
        indicator = {
            PullSpinner(state, refreshing, Modifier.align(Alignment.TopCenter).padding(top = under).testTag("pull-spinner"))
        },
        isRefreshing = refreshing,
        onRefresh = { scope.launch { refreshing = true; try { onRefresh() } finally { refreshing = false } } },
        modifier = Modifier.fillMaxSize(),
    ) { content() }
}

/** Material's spinner in our own colours: its default disc is lilac. */
@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
fun PullSpinner(state: androidx.compose.material3.pulltorefresh.PullToRefreshState, refreshing: Boolean, modifier: Modifier) =
    androidx.compose.material3.pulltorefresh.PullToRefreshDefaults.Indicator(
        state = state, isRefreshing = refreshing, modifier = modifier,
        containerColor = Brand.colors.surface, color = Brand.colors.moss,
    )
