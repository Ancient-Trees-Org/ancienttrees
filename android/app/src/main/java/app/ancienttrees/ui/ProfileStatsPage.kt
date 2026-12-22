// What somebody added, as numbers: the row on a profile, and the page it opens.
// The iPhone's Screens/ProfileStatsPage.swift, at its numbers (Hidde, 2026-12-22;
// CONVENTIONS.md "What somebody added, as counts on a profile").

package app.ancienttrees.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.IntrinsicSize
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.CircularProgressIndicator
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
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.account.DemoPeople
import app.ancienttrees.account.Measure
import app.ancienttrees.account.ProfileStats
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.shownName
import kotlinx.coroutines.launch
import java.text.NumberFormat

private suspend fun load(host: PeopleHost, userId: String, fresh: Boolean): ProfileStats? =
    // The sweep's fake session must not be renewed: that signs it out.
    ProfileStats.load(userId, fresh, host.profiles) { if (DemoPeople.on(host.args)) null else host.account.fresh()?.accessToken }

@Composable
private fun foundWord(n: Int) = stringResource(if (n == 1) R.string.stats_found_one else R.string.stats_found_other)
@Composable
private fun photoWord(n: Int) = stringResource(if (n == 1) R.string.stats_photo_one else R.string.stats_photo_other)
@Composable
private fun noteWord(n: Int) = stringResource(if (n == 1) R.string.stats_note_one else R.string.stats_note_other)

/** Three numbers under the name; the whole row opens the page. */
@Composable
fun StatsRow(host: PeopleHost, userId: String, name: String, reload: Int = 0) {
    val brand = Brand.colors
    var stats by remember(userId) { mutableStateOf(ProfileStats.cached(userId)) }
    LaunchedEffect(userId, reload) { stats = load(host, userId, fresh = reload > 1) }
    val s = stats?.takeIf { !it.isEmpty } ?: return
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier
            .fillMaxWidth()
            .heightIn(min = 44.dp)
            .clickable(role = Role.Button) {
                Measure.event("stats-open", mapOf("whose" to if (name.isEmpty()) "mine" else "other"))
                host.openStats(userId, name)
            }
            .testTag("profile-stats-row"),
    ) {
        Stat(s.found, foundWord(s.found), Modifier.weight(1f), seal = true)
        Stat(s.photos, photoWord(s.photos), Modifier.weight(1f))
        Stat(s.collected, stringResource(R.string.stats_collected), Modifier.weight(1f))
        Icon(Sym.ChevronRight, null, tint = brand.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(18.dp))
    }
}

@Composable
private fun Stat(n: Int, label: String, modifier: Modifier, seal: Boolean = false) {
    val brand = Brand.colors
    Column(modifier, verticalArrangement = Arrangement.spacedBy(1.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(4.dp)) {
            Text(NumberFormat.getIntegerInstance().format(n), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 22.sp, color = brand.ink)
            if (seal && n > 0) FirstFindSeal(16.dp)
        }
        Text(label, fontSize = 13.sp, color = brand.inkSoft, maxLines = 1, overflow = TextOverflow.Ellipsis)
    }
}

/** One white box, the place sheet's (PlaceAsksBox): radius 14, a hairline. */
@Composable
private fun Modifier.statsBox(): Modifier {
    val brand = Brand.colors
    val shape = RoundedCornerShape(14.dp)
    return this.clip(shape).background(brand.surface, shape).border(1.dp, brand.hairline, shape)
}

@Composable
fun ProfileStatsScreen(host: PeopleHost, userId: String, name: String, onBack: () -> Unit) = PlainText {
    val brand = Brand.colors
    var stats by remember { mutableStateOf(ProfileStats.cached(userId)) }
    var loaded by remember { mutableStateOf(false) }
    LaunchedEffect(userId) { stats = load(host, userId, false); loaded = true }
    Column(Modifier.fillMaxSize().background(brand.ground).testTag("stats-page")) {
        PushedBar("", onBack)
        PullRefresh({ stats = load(host, userId, true) }) {
            Column(
                verticalArrangement = Arrangement.spacedBy(12.dp),
                modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 16.dp).padding(top = 4.dp, bottom = 40.dp),
            ) {
                Text(
                    if (name.isEmpty()) stringResource(R.string.mt_your_trees) else stringResource(R.string.stats_title, name),
                    fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 26.sp, color = brand.ink,
                    modifier = Modifier.semantics { heading() }.testTag("stats-title"),
                )
                val s = stats
                when {
                    s != null -> Numbers(host, s)
                    loaded -> Text(stringResource(R.string.stats_failed), fontSize = 16.sp, color = brand.inkSoft)
                    else -> Box(Modifier.fillMaxWidth().height(160.dp), contentAlignment = Alignment.Center) { CircularProgressIndicator(color = brand.moss) }
                }
            }
        }
    }
}

@Composable
private fun Numbers(host: PeopleHost, s: ProfileStats) {
    val trees = remember(s, host.catalogue) { s.trees.mapNotNull { host.catalogue?.tree(it) } }
    Column(Modifier.padding(top = 4.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Row(Modifier.height(IntrinsicSize.Min), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            Tile(s.found, foundWord(s.found), stringResource(R.string.stats_found_sub), Modifier.weight(1f), seal = true)
            Tile(s.photos, photoWord(s.photos), stringResource(R.string.stats_photos_sub), Modifier.weight(1f))
        }
        Row(Modifier.height(IntrinsicSize.Min), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            Tile(s.notes, noteWord(s.notes), stringResource(R.string.stats_notes_sub), Modifier.weight(1f))
            Tile(s.collected, stringResource(R.string.stats_collected), stringResource(R.string.stats_collected_sub), Modifier.weight(1f))
        }
    }
    if (trees.isNotEmpty()) Places(trees)
    ProfileStats.oldest(trees)?.let { t -> Oldest(t, ProfileStats.years(t) ?: 0) { host.openTree(t) } }
    LeaderboardSoon(host)
}

@Composable
private fun SectionTitle(text: String) {
    Text(text, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 20.sp, color = Brand.colors.ink,
        modifier = Modifier.padding(top = 16.dp).semantics { heading() })
}

@Composable
private fun Tile(n: Int, label: String, sub: String, modifier: Modifier, seal: Boolean = false) {
    val brand = Brand.colors
    Column(modifier.fillMaxHeight().statsBox().padding(14.dp).semantics(mergeDescendants = true) {}, verticalArrangement = Arrangement.spacedBy(2.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(5.dp)) {
            Text(NumberFormat.getIntegerInstance().format(n), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 28.sp, color = brand.ink)
            if (seal && n > 0) FirstFindSeal(18.dp)
        }
        Text(label, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
        Text(sub, fontSize = 13.sp, color = brand.inkSoft)
    }
}

@Composable
private fun Places(trees: List<Tree>) {
    val brand = Brand.colors
    val all = ProfileStats.places(trees)
    val top = all.first().trees
    val lands = trees.map { it.country }.toSet().size
    SectionTitle(stringResource(R.string.stats_where))
    Text(
        listOf(
            if (all.size == 1) stringResource(R.string.stats_places_one) else stringResource(R.string.stats_places_other, all.size),
            if (lands == 1) stringResource(R.string.stats_countries_one) else stringResource(R.string.stats_countries_other, lands),
            stringResource(R.string.stats_species, ProfileStats.species(trees)),
        ).joinToString(" · "),
        fontSize = 15.sp, color = brand.inkSoft,
    )
    Column(Modifier.fillMaxWidth().statsBox()) {
        all.take(5).forEachIndexed { i, p ->
            if (i > 0) Box(Modifier.fillMaxWidth().height(1.dp).background(brand.hairline))
            Row(
                verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp),
                modifier = Modifier.fillMaxWidth().heightIn(min = 46.dp).padding(horizontal = 14.dp, vertical = 8.dp).semantics(mergeDescendants = true) {},
            ) {
                Text(p.name, fontFamily = BrandFace, fontWeight = FontWeight.Medium, fontSize = 15.sp, color = brand.ink, modifier = Modifier.weight(1f))
                Box(Modifier.width(maxOf(8f, 90f * p.trees / top).dp).height(6.dp).background(brand.moss.copy(alpha = 0.85f), CircleShape))
                Text("${p.trees}", fontSize = 15.sp, color = brand.inkSoft, textAlign = androidx.compose.ui.text.style.TextAlign.End, modifier = Modifier.widthIn(min = 22.dp))
            }
        }
    }
}

@Composable
private fun Oldest(t: Tree, years: Int, open: () -> Unit) {
    val brand = Brand.colors
    SectionTitle(stringResource(R.string.stats_oldest))
    Row(
        verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp),
        modifier = Modifier.fillMaxWidth().statsBox().clickable(role = Role.Button, onClick = open).padding(10.dp).testTag("stats-oldest"),
    ) {
        Box(Modifier.size(64.dp).clip(RoundedCornerShape(10.dp)).background(brand.surfaceMuted)) {
            t.photo?.let { RemoteImage(it.thumb ?: it.url, null, Modifier.fillMaxSize(), placeholder = false) }
        }
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
            Text(stringResource(R.string.stats_oldest_line, years, t.city), fontSize = 13.sp, color = brand.inkSoft)
        }
        Icon(Sym.ChevronRight, null, tint = brand.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(18.dp))
    }
}

/**
 * THE LEADERBOARD, NOT HERE YET (Hidde, 2026-12-22; LeaderboardSoon in
 * ProfileStatsPage.swift). The press puts the account on the list the Plus
 * question already keeps (plus_waitlist). No price.
 */
@Composable
private fun LeaderboardSoon(host: PeopleHost) {
    if (!AppSwitches.plusAsk) return
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    val demo = DemoPeople.on(host.args)
    var onList by remember { mutableStateOf(false) }
    var busy by remember { mutableStateOf(false) }
    // Pressed signed out: finished once they are signed in, as on the iPhone.
    var wanting by remember { mutableStateOf(false) }
    fun join() {
        busy = true
        scope.launch {
            try {
                val t = host.account.fresh()?.accessToken
                if (t != null && PlusAnswers.joinWaitlist(t)) {
                    Measure.event("plus-tellme", mapOf("from" to "leaderboard"))
                    onList = true
                }
            } finally { busy = false }
        }
    }
    LaunchedEffect(host.userId) {
        if (host.userId == null || demo) return@LaunchedEffect
        if (wanting) { wanting = false; join(); return@LaunchedEffect }
        host.account.fresh()?.accessToken?.let { onList = PlusAnswers.onWaitlist(it) }
    }
    Column(Modifier.padding(top = 16.dp).fillMaxWidth().statsBox().padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Text(stringResource(R.string.board_title), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 20.sp, color = brand.ink,
                modifier = Modifier.weight(1f, fill = false).semantics { heading() })
            Text(stringResource(R.string.board_soon), fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = brand.moss,
                modifier = Modifier.background(brand.mossTint, CircleShape).padding(horizontal = 8.dp, vertical = 3.dp))
        }
        Text(stringResource(R.string.board_body), fontSize = 16.sp, color = brand.inkSoft)
        if (onList) {
            Row(Modifier.heightIn(min = 44.dp).testTag("leaderboard-listed"), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                Icon(Sym.Check, null, tint = brand.moss, modifier = Modifier.size(18.dp))
                Text(stringResource(R.string.plus_listed), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
            }
        } else {
            SheetButtonView(SheetButton(stringResource(R.string.board_tell), SheetKind.PRIMARY) {
                if (busy) return@SheetButton
                if (host.userId == null) { wanting = true; host.signIn(SignInReason.Feedback) } else join()
            }, Modifier.testTag("leaderboard-tellme"))
        }
    }
}
