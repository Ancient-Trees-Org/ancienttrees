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
import androidx.compose.ui.layout.Layout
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
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.offset
import androidx.compose.ui.draw.BlurredEdgeTreatment
import androidx.compose.ui.draw.blur
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.withStyle
import app.ancienttrees.feed.SpeciesShown
import java.util.Locale

private suspend fun load(host: PeopleHost, userId: String, fresh: Boolean): ProfileStats? =
    // The sweep's fake session must not be renewed: that signs it out.
    ProfileStats.load(userId, fresh, host.profiles) { if (DemoPeople.on(host.args)) null else host.account.fresh()?.accessToken }

@Composable
private fun foundWord(n: Int) = stringResource(if (n == 1) R.string.stats_found_one else R.string.stats_found_other)
@Composable
private fun photoWord(n: Int) = stringResource(if (n == 1) R.string.stats_photo_one else R.string.stats_photo_other)

/** Three numbers under the name; the whole row opens the page. */
@Composable
fun StatsRow(host: PeopleHost, userId: String, name: String, reload: Int = 0) {
    var stats by remember(userId) { mutableStateOf(ProfileStats.cached(userId)) }
    LaunchedEffect(userId, reload) { stats = load(host, userId, fresh = reload > 1) }
    val s = stats?.takeIf { !it.isEmpty } ?: return
    Row(
        Modifier.fillMaxWidth().clickable(role = Role.Button) {
            Measure.event("stats-open", mapOf("whose" to if (name.isEmpty()) "mine" else "other"))
            host.openStats(userId, name)
        }.testTag("profile-stats-row"),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        StatsNumbers(s, Modifier.weight(1f))
        // The quiet arrow that says it opens (ProfileStatsPage.swift row).
        Icon(Sym.ChevronRight, null, tint = Brand.colors.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(18.dp))
    }
}

/** The row itself; the page draws it at its top, where it opens nothing. */
@Composable
private fun StatsNumbers(s: ProfileStats, modifier: Modifier = Modifier) {
    // Equal columns, and a long word ("premières trouvailles") takes what it needs from the
    // other two; where the three do not fit, one under the other (ProfileStatsPage.swift row).
    Layout(
        measurePolicy = { all, c ->
            val cells = all.filterIndexed { i, _ -> i % 2 == 0 }
            val lines = all.filterIndexed { i, _ -> i % 2 == 1 }
            val after = 13.dp.roundToPx()
            val need = cells.mapIndexed { i, m -> m.maxIntrinsicWidth(Int.MAX_VALUE) + if (i > 0) after else 0 }
            if (need.sum() > c.maxWidth) {
                val gap = 8.dp.roundToPx()
                val p = cells.map { it.measure(c.copy(minWidth = 0, minHeight = 0)) }
                layout(c.maxWidth, p.sumOf { it.height } + gap * (p.size - 1)) { var y = 0; p.forEach { it.place(0, y); y += it.height + gap } }
            } else {
                var left = c.maxWidth
                val w = need.mapIndexed { i, n -> maxOf(n, left / (need.size - i)).coerceAtMost(left - need.drop(i + 1).sum()).also { left -= it } }
                val p = cells.map { it.measure(c.copy(minWidth = 0, minHeight = 0)) }
                val d = lines.map { it.measure(c.copy(minWidth = 0, minHeight = 0)) }
                val h = maxOf(p.maxOf { it.height }, c.minHeight)
                layout(c.maxWidth, h) {
                    var x = 0
                    p.forEachIndexed { i, it ->
                        if (i > 0) d[i - 1].let { l -> l.place(x, (h - l.height) / 2) }
                        it.place(if (i > 0) x + after else x, (h - it.height) / 2)
                        x += w[i]
                    }
                }
            }
        },
        modifier = modifier
            .fillMaxWidth()
            .heightIn(min = 44.dp)
            // Polarsteps' row, measured (ProfileStatsPage.swift row, 2026-12-22): 8 in from the picture,
            // three equal columns, a hairline between them.
            .padding(horizontal = 8.dp),
        content = {
            // Collected first (Hidde, 2026-12-22): the one number everybody has.
            Stat(s.collected, stringResource(R.string.stats_collected))
            Divider()
            Stat(s.found, foundWord(s.found), seal = true)
            Divider()
            Stat(s.photos, photoWord(s.photos))
        },
    )
}

@Composable
private fun Divider() = Box(Modifier.size(1.dp, 31.dp).background(Brand.colors.hairline))

@Composable
private fun Stat(n: Int, label: String, seal: Boolean = false) {
    val brand = Brand.colors
    Column(Modifier.padding(end = 6.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(4.dp)) {
            Text(NumberFormat.getIntegerInstance().format(n), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 17.sp, lineHeight = 21.sp, color = brand.ink)
            if (seal && n > 0) FirstFindSeal(14.dp)
        }
        Text(label, fontSize = 13.sp, lineHeight = 17.sp, color = brand.inkSoft, maxLines = 1, overflow = TextOverflow.Ellipsis)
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

// Hidde's order (2026-12-22; ProfileStatsPage.swift numbers): the counts, the
// leaderboard, the most loved photograph, then what you collected. A part with
// nothing in it is not drawn.
@Composable
private fun Numbers(host: PeopleHost, s: ProfileStats) {
    val trees = remember(s, host.catalogue) { s.trees.mapNotNull { host.catalogue?.tree(it) } }
    StatsNumbers(s)
    LeaderboardSoon(host)
    s.popular?.let { p -> host.catalogue?.tree(p.tree)?.let { t -> PopularPhoto(p, t) { host.openTree(t) } } }
    Countries(ProfileStats.countries(trees))
    Oldest(ProfileStats.oldest(trees)) { host.openTree(it) }
    SpeciesFound(ProfileStats.species(trees))
    LooksAfter(s.ambassador)
}

@Composable
private fun SectionTitle(text: String, n: Int? = null) {
    val brand = Brand.colors
    Text(
        buildAnnotatedString {
            append(text)
            if (n != null) withStyle(SpanStyle(color = brand.inkSoft)) { append("  $n") }
        },
        fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 20.sp, color = brand.ink,
        modifier = Modifier.padding(top = 20.dp).semantics { heading() },
    )
}

@Composable
private fun Line() = Box(Modifier.fillMaxWidth().height(1.dp).background(Brand.colors.hairline))

@Composable
private fun PopularPhoto(p: ProfileStats.Popular, t: Tree, open: () -> Unit) {
    val brand = Brand.colors
    SectionTitle(stringResource(R.string.stats_popular))
    Column(Modifier.fillMaxWidth().statsBox().clickable(role = Role.Button, onClick = open).testTag("stats-popular")) {
        Box(Modifier.fillMaxWidth().height(220.dp).background(brand.surfaceMuted)) {
            RemoteImage(p.photo, null, Modifier.fillMaxSize(), placeholder = false)
        }
        Row(Modifier.padding(horizontal = 14.dp, vertical = 12.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
                Text(t.city, fontSize = 13.sp, color = brand.inkSoft)
            }
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                Icon(Sym.HeartFill, null, tint = brand.moss, modifier = Modifier.size(18.dp))
                Text(NumberFormat.getIntegerInstance().format(p.hearts), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 17.sp, color = brand.ink)
            }
        }
    }
}

/** Four beside each other, two at the largest text. */
@Composable
private fun <T> CollectionGrid(items: List<T>, cell: @Composable (T) -> Unit) {
    val across = if (LocalDensity.current.fontScale >= 1.6f) 2 else 4
    Column(verticalArrangement = Arrangement.spacedBy(16.dp)) {
        items.chunked(across).forEach { row ->
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                row.forEach { Box(Modifier.weight(1f), contentAlignment = Alignment.TopCenter) { cell(it) } }
                repeat(across - row.size) { Box(Modifier.weight(1f)) }
            }
        }
    }
}

@Composable
private fun Caption(text: String) =
    Text(text, fontSize = 12.sp, lineHeight = 15.sp, color = Brand.colors.inkSoft, textAlign = TextAlign.Center, maxLines = 3, overflow = TextOverflow.Ellipsis)

/** Only where they have been, never what is missing. */
@Composable
private fun Countries(lands: List<ProfileStats.Kind>) {
    if (lands.isEmpty()) return
    SectionTitle(stringResource(R.string.stats_countries), lands.size)
    CollectionGrid(lands) { l ->
        val code = PinStart.code(l.name)
        Column(Modifier.semantics(mergeDescendants = true) {}, horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(6.dp)) {
            CountryFlag(code, 52)
            Caption(code?.let { Locale("", it).getDisplayCountry(Locale.getDefault()) } ?: l.name)
        }
    }
}

@Composable
private fun Oldest(trees: List<Tree>, open: (Tree) -> Unit) {
    if (trees.isEmpty()) return
    val brand = Brand.colors
    SectionTitle(stringResource(R.string.stats_oldest))
    Column(Modifier.fillMaxWidth().statsBox()) {
        trees.forEachIndexed { i, t ->
            if (i > 0) Line()
            Row(
                verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp),
                modifier = Modifier.fillMaxWidth().clickable(role = Role.Button) { open(t) }.padding(10.dp).testTag(if (i == 0) "stats-oldest" else "stats-oldest-${i + 1}"),
            ) {
                if (trees.size > 1) Text("${i + 1}", fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 20.sp, color = brand.moss, textAlign = TextAlign.Center, modifier = Modifier.widthIn(min = 22.dp))
                Box(Modifier.size(64.dp).clip(RoundedCornerShape(10.dp)).background(brand.surfaceMuted)) {
                    t.photo?.let { RemoteImage(it.thumb ?: it.url, null, Modifier.fillMaxSize(), placeholder = false) }
                }
                Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
                    Text(listOfNotNull(t.cardAge, t.city).joinToString(" · "), fontSize = 13.sp, color = brand.inkSoft)
                }
                Icon(Sym.ChevronRight, null, tint = brand.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(18.dp))
            }
        }
    }
}

@Composable
private fun SpeciesFound(kinds: List<ProfileStats.Kind>) {
    if (kinds.isEmpty()) return
    val brand = Brand.colors
    var all by remember { mutableStateOf(false) }
    SectionTitle(stringResource(R.string.stats_species), kinds.size)
    CollectionGrid(if (all) kinds else kinds.take(8)) { k ->
        Column(Modifier.semantics(mergeDescendants = true) {}, horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(6.dp)) {
            Box {
                Box(Modifier.size(68.dp).clip(CircleShape).background(brand.surfaceMuted), contentAlignment = Alignment.Center) {
                    val photo = k.trees.firstNotNullOfOrNull { it.photo }
                    if (photo != null) RemoteImage(photo.thumb ?: photo.url, null, Modifier.fillMaxSize(), placeholder = false)
                }
                if (k.trees.size > 1) {
                    Box(
                        Modifier.align(Alignment.TopEnd).offset(x = 6.dp, y = (-4).dp).background(brand.ground, CircleShape).padding(2.dp)
                            .background(brand.moss, CircleShape).heightIn(min = 22.dp).widthIn(min = 22.dp).padding(horizontal = 6.dp),
                        contentAlignment = Alignment.Center,
                    ) { Text("${k.trees.size}", fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 12.sp, lineHeight = 14.sp, color = brand.onMoss) }
                }
            }
            Caption(SpeciesShown.name(k.name))
        }
    }
    if (kinds.size > 8 && !all) {
        Box(Modifier.heightIn(min = 44.dp).clickable(role = Role.Button) { all = true }.testTag("stats-species-all"), contentAlignment = Alignment.CenterStart) {
            Text(stringResource(R.string.stats_see_all), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
        }
    }
}

@Composable
private fun LooksAfter(places: List<ProfileStats.Looks>) {
    if (places.isEmpty()) return
    val brand = Brand.colors
    SectionTitle(stringResource(R.string.stats_ambassador))
    Column(Modifier.fillMaxWidth().statsBox().testTag("stats-ambassador")) {
        places.forEachIndexed { i, p ->
            if (i > 0) Line()
            Row(Modifier.fillMaxWidth().padding(14.dp).semantics(mergeDescendants = true) {}, verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Icon(Sym.VerifiedFill, null, tint = brand.moss, modifier = Modifier.size(32.dp))
                Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Text(p.place, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink)
                    monthOf(p.since)?.let { Text(stringResource(R.string.stats_since, it), fontSize = 13.sp, color = brand.inkSoft) }
                }
            }
        }
    }
}

/** "2026-10-18" as October 2026, in the phone's language. */
private fun monthOf(day: String): String? = runCatching {
    val l = Locale.getDefault()
    java.time.LocalDate.parse(day).format(java.time.format.DateTimeFormatter.ofPattern(android.text.format.DateFormat.getBestDateTimePattern(l, "MMMMyyyy"), l))
}.getOrNull()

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
    // The flag they picked, else the phone's own region.
    val land = listOfNotNull(host.profiles.myCountry, PinStart.phoneRegion(LocalContext.current)).firstOrNull { flagEmoji(it) != null }
    Column(Modifier.padding(top = 8.dp).fillMaxWidth().background(brand.mossTint, RoundedCornerShape(14.dp)).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        FlowRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalArrangement = Arrangement.spacedBy(8.dp), itemVerticalAlignment = Alignment.CenterVertically) {
            Text(stringResource(R.string.board_title), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 24.sp, color = brand.ink,
                modifier = Modifier.semantics { heading() })
            Text(stringResource(R.string.board_soon), fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = brand.onMoss,
                modifier = Modifier.background(brand.moss, CircleShape).padding(horizontal = 10.dp, vertical = 4.dp))
        }
        Text(stringResource(R.string.board_body), fontSize = 16.sp, color = brand.inkSoft, modifier = Modifier.offset(y = (-8).dp))
        // Worldwide first (Hidde, 2026-12-22: "worldwide boven netherlands").
        Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp)).background(brand.surface)) {
            BoardPlace(stringResource(R.string.board_world)) { Icon(Sym.Public, null, tint = brand.moss, modifier = Modifier.size(26.dp)) }
            Line()
            if (land != null) BoardPlace(Locale("", land).getDisplayCountry(Locale.getDefault())) { CountryFlag(land, 28) }
            else BoardPlace(stringResource(R.string.board_country)) { Icon(Sym.FlagSemibold, null, tint = brand.moss, modifier = Modifier.size(24.dp)) }
        }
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

/** A place on a list that is not there yet: blurred, and it is no number. */
@Composable
private fun BoardPlace(name: String, mark: @Composable () -> Unit) {
    val brand = Brand.colors
    Row(Modifier.fillMaxWidth().heightIn(min = 56.dp).padding(horizontal = 14.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
        Box(Modifier.size(28.dp).clearAndSetSemantics {}, contentAlignment = Alignment.Center) { mark() }
        Text(name, fontFamily = BrandFace, fontWeight = FontWeight.SemiBold, fontSize = 16.sp, color = brand.ink, modifier = Modifier.weight(1f))
        // Android before 12 cannot blur, and there a soft bar stands in: never a number that reads as real.
        if (android.os.Build.VERSION.SDK_INT >= 31) {
            Text("#00", fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 22.sp, color = brand.moss,
                modifier = Modifier.blur(12.dp, BlurredEdgeTreatment.Unbounded).clearAndSetSemantics {})
        } else Box(Modifier.size(36.dp, 14.dp).background(brand.moss.copy(alpha = 0.25f), CircleShape))
    }
}
