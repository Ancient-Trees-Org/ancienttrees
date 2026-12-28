// What somebody added, as numbers: the row on a profile, and the page it opens.
// The iPhone's Screens/ProfileStatsPage.swift, at its numbers (Hidde, 2026-12-22;
// CONVENTIONS.md "What somebody added, as counts on a profile").

package app.ancienttrees.ui

import app.ancienttrees.feed.PlaceShown
import app.ancienttrees.feed.shownCity
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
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
import androidx.compose.material3.LocalTextStyle
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.BlurredEdgeTreatment
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.blur
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawWithCache
import androidx.compose.ui.geometry.toRect
import androidx.compose.ui.graphics.ColorFilter
import androidx.compose.ui.graphics.ColorMatrix
import androidx.compose.ui.graphics.Paint
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.layout.Layout
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.rememberTextMeasurer
import androidx.compose.ui.text.style.Hyphens
import androidx.compose.ui.text.style.LineBreak
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.Constraints
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.account.DemoPeople
import app.ancienttrees.account.Measure
import app.ancienttrees.account.ProfileStats
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.shownName
import java.text.NumberFormat
import java.util.Locale
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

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
                    s != null -> Numbers(host, s, name.isEmpty())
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
/** What is used on this page: which part, never which tree (ProfileStatsPage.swift tap). */
private fun tapped(what: String, own: Boolean) = Measure.event("stats-tap", mapOf("what" to what, "whose" to if (own) "mine" else "other"))

@Composable
private fun Numbers(host: PeopleHost, s: ProfileStats, own: Boolean) {
    val trees = remember(s, host.catalogue) { s.trees.mapNotNull { host.catalogue?.tree(it) } }
    StatsNumbers(s)
    LeaderboardSoon(host)
    s.popular?.let { p -> host.catalogue?.tree(p.tree)?.let { t -> PopularPhoto(p, t) { tapped("popular", own); host.openTree(t) } } }
    Countries(ProfileStats.countries(trees))
    val next by produceState<Pair<Tree, Double>?>(null, s, own, host.here, host.collected, host.catalogue) {
        val here = host.here
        value = if (!own || here == null) null else withContext(Dispatchers.Default) {
            ProfileStats.oldestNear(host.catalogue?.trees.orEmpty(), host.collected + s.trees, here.lat, here.lng)
        }
    }
    Oldest(ProfileStats.oldest(trees), next) { tapped(if (it.id == next?.first?.id) "oldest-near" else "oldest", own); host.openTree(it) }
    val kinds = remember(trees) { ProfileStats.species(trees) }
    val missing by produceState(emptyList<ProfileStats.Kind>(), kinds) {
        value = withContext(Dispatchers.Default) { ProfileStats.missing(host.catalogue?.trees.orEmpty(), kinds) }
    }
    val share by produceState(0, kinds) {
        value = withContext(Dispatchers.Default) { ProfileStats.share(host.catalogue?.trees.orEmpty(), kinds) }
    }
    SpeciesFound(kinds, missing, share, host, own)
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
    // A row like the oldest trees (ProfileStatsPage.swift popular, Hidde 2026-12-23).
    Row(
        Modifier.fillMaxWidth().statsBox().clickable(role = Role.Button, onClick = open).padding(10.dp).testTag("stats-popular"),
        verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Box(Modifier.size(64.dp).clip(RoundedCornerShape(10.dp)).background(brand.surfaceMuted)) {
            RemoteImage(p.photo, null, Modifier.fillMaxSize(), placeholder = false)
        }
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
            Text(t.shownCity, fontSize = 13.sp, color = brand.inkSoft)
        }
        Row(Modifier.padding(end = 4.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(4.dp)) {
            Icon(Sym.HeartFill, null, tint = brand.moss, modifier = Modifier.size(18.dp))
            Text(NumberFormat.getIntegerInstance().format(p.hearts), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 17.sp, color = brand.ink)
        }
    }
}

/** Four beside each other, two at the largest text. */
@Composable
private fun <T> CollectionGrid(items: List<T>, columns: Int = 4, cell: @Composable (T) -> Unit) {
    val across = if (LocalDensity.current.fontScale >= 1.6f) 2 else columns
    Column(verticalArrangement = Arrangement.spacedBy(if (columns > 4) 12.dp else 16.dp)) {
        items.chunked(across).forEach { row ->
            Row(horizontalArrangement = Arrangement.spacedBy(if (columns > 4) 4.dp else 8.dp)) {
                row.forEach { Box(Modifier.weight(1f), contentAlignment = Alignment.TopCenter) { cell(it) } }
                repeat(across - row.size) { Box(Modifier.weight(1f)) }
            }
        }
    }
}

/** SwiftUI's .grayscale(1).opacity(0.4). */
private fun Modifier.greyed(opacity: Float = 0.4f): Modifier = drawWithCache {
    val paint = Paint().apply { colorFilter = ColorFilter.colorMatrix(ColorMatrix().apply { setToSaturation(0f) }); alpha = opacity }
    onDrawWithContent {
        drawIntoCanvas { c -> c.saveLayer(size.toRect(), paint); drawContent(); c.restore() }
    }
}

@Composable
private fun Caption(text: String) = BoxWithConstraints(contentAlignment = Alignment.TopCenter) {
    // A long word breaks at a syllable, as on the iPhone ("Mammoet-boom"); where the
    // phone has no syllables for the language it gets smaller, never cut anywhere.
    val measure = rememberTextMeasurer()
    val room = constraints.maxWidth
    val style = LocalTextStyle.current.merge(TextStyle(fontSize = 12.sp, lineHeight = 15.sp, textAlign = TextAlign.Center,
        hyphens = Hyphens.Auto, lineBreak = LineBreak.Paragraph))
    val fit = remember(text, room, style) {
        val cut = text.split(' ').any { w ->
            val l = measure.measure(w, style, constraints = Constraints(maxWidth = room))
            // Two lines without a hyphen drawn at the first one's end is a plain cut.
            l.lineCount > 1 && l.getLineEnd(0).let { e -> !l.multiParagraph.getLineRight(0).let { r -> r > l.getHorizontalPosition(e - 1, true) + measure.measure(w.substring(e - 1, e), style).size.width + 1 } }
        }
        val widest = text.split(' ').maxOf { measure.measure(it, style, softWrap = false).size.width }
        // A little too wide gets smaller rather than "Niederlan-de".
        if (widest > room && (cut || widest < room * 1.2f)) (room.toFloat() / widest * 0.98f).coerceAtLeast(0.6f) else 1f
    }
    Text(text, style = style, fontSize = 12.sp * fit, color = Brand.colors.inkSoft, maxLines = 3, overflow = TextOverflow.Ellipsis)
}

/** Only where they have been, never what is missing. */
@Composable
private fun Countries(lands: List<ProfileStats.Kind>) {
    if (lands.isEmpty()) return
    SectionTitle(stringResource(R.string.stats_countries), lands.size)
    // Smaller as there are more (ProfileStatsPage.swift countries).
    CollectionGrid(lands, if (lands.size > 4) 5 else 4) { l ->
        val code = PinStart.code(l.name)
        Column(Modifier.semantics(mergeDescendants = true) {}, horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(6.dp)) {
            CountryFlag(code, if (lands.size > 10) 36 else if (lands.size > 4) 44 else 52)
            Caption(code?.let { Locale("", it).getDisplayCountry(Locale.getDefault()) } ?: l.name)
        }
    }
}

@Composable
private fun Oldest(trees: List<Tree>, next: Pair<Tree, Double>?, open: (Tree) -> Unit) {
    if (trees.isEmpty()) return
    val brand = Brand.colors
    SectionTitle(stringResource(R.string.stats_oldest))
    Column(Modifier.fillMaxWidth().statsBox()) {
        trees.forEachIndexed { i, t ->
            if (i > 0) Line()
            TreeRow(
                t, listOfNotNull(t.cardAge, t.shownCity),
                Modifier.clickable(role = Role.Button) { open(t) }.testTag(if (i == 0) "stats-oldest" else "stats-oldest-${i + 1}"),
                if (trees.size > 1) i + 1 else null,
            )
        }
        // One to go to, on your own page (ProfileStatsPage.swift oldest).
        next?.let { (t, km) ->
            Line()
            TreeRow(
                t, listOfNotNull(t.cardAge, EmptyPlace.distance(km)),
                Modifier.background(brand.mossTint).clickable(role = Role.Button) { open(t) }.testTag("stats-oldest-near").padding(start = if (trees.size > 1) 34.dp else 0.dp),
                toCollect = stringResource(R.string.stats_oldest_near),
            )
        }
    }
}

@Composable
private fun TreeRow(t: Tree, facts: List<String>, modifier: Modifier, place: Int? = null, toCollect: String? = null) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp),
        modifier = Modifier.fillMaxWidth().then(modifier).padding(10.dp),
    ) {
        place?.let { Text("$it", fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 20.sp, color = brand.moss, textAlign = TextAlign.Center, modifier = Modifier.widthIn(min = 22.dp)) }
        Box(Modifier.size(64.dp).clip(RoundedCornerShape(10.dp)).background(brand.surface)) {
            Box((if (toCollect == null) Modifier else Modifier.greyed(0.5f)).fillMaxSize().background(brand.surfaceMuted), contentAlignment = Alignment.Center) {
                t.photo?.let { RemoteImage(it.thumb ?: it.url, null, Modifier.fillMaxSize(), placeholder = false) }
                    ?: Icon(Sym.TreeFill, null, tint = brand.moss.copy(alpha = 0.6f), modifier = Modifier.size(22.dp))
            }
        }
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            toCollect?.let { Text(it, fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = brand.moss) }
            Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
            Text(facts.joinToString(" · "), fontSize = 13.sp, color = brand.inkSoft)
        }
        Icon(Sym.ChevronRight, null, tint = brand.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(18.dp))
    }
}

/**
 * A GREY ONE LEADS TO A TREE (Hidde, 2026-12-23): the nearest one and the map, and
 * its picture and name open the species' page (ProfileStatsPage.swift find).
 */
@Composable
private fun FindSpecies(k: ProfileStats.Kind, host: PeopleHost, mine: Boolean, onDismiss: () -> Unit) {
    val close = onDismiss
    val near = remember(k, host.here) { host.here?.let { ProfileStats.nearest(k.trees, it.lat, it.lng) } }
    val face = remember(k) { host.catalogue?.faceOfSpecies(k.name) ?: k.trees[0] }
    val t = near?.first ?: face
    BrandSheet(
        title = SpeciesShown.name(k.name),
        onDismiss = onDismiss,
        message = if (!mine) null else stringResource(if (near == null) R.string.stats_not_yet else R.string.stats_nearest),
        buttons = listOf(SheetButton(stringResource(R.string.search_show_on_map), SheetKind.SECONDARY, tag = "species-find-map") { tapped("find-map", mine); close(); host.showOnMap(t) }),
        head = SheetHead({
            Box(Modifier.greyed().fillMaxSize().clip(CircleShape).background(Brand.colors.surfaceMuted)) {
                face.photo?.let { RemoteImage(it.thumb ?: it.url, null, Modifier.fillMaxSize(), placeholder = false) }
            }
        }) { tapped("find-species", mine); close(); host.openSpecies(k.name) },
    ) {
        val slide = LocalSheetClose.current
        Box(Modifier.padding(top = 18.dp).statsBox()) {
            TreeRow(t, listOfNotNull(near?.let { EmptyPlace.distance(it.second) }, t.shownCity), Modifier.clickable(role = Role.Button) { slide { tapped("find-tree", mine); close(); host.openTree(t) } }.testTag("species-find-tree"))
        }
    }
}

@Composable
private fun SpeciesFound(kinds: List<ProfileStats.Kind>, missing: List<ProfileStats.Kind>, share: Int, host: PeopleHost, own: Boolean) {
    if (kinds.isEmpty()) return
    val catalogue = host.catalogue
    var toFind by remember { mutableStateOf<ProfileStats.Kind?>(null) }
    toFind?.let { k -> FindSpecies(k, host, own) { toFind = null } }
    val brand = Brand.colors
    var all by remember { mutableStateOf(false) }
    // 2 under the title, as on the iPhone (12 between parts, less 10).
    Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
        SectionTitle(stringResource(R.string.stats_species), kinds.size)
        if (share > 0) {
            val pct = java.text.NumberFormat.getPercentInstance(androidx.compose.ui.platform.LocalConfiguration.current.locales[0]).format(share / 100.0)
            Text(stringResource(R.string.stats_species_share, pct), fontSize = 15.sp, color = brand.inkSoft)
        }
    }
    // Yours in colour, then the ones still to collect in grey (Hidde, 2026-12-22).
    // One without a photograph anywhere comes last, yours too (Hidde, 2026-12-23).
    val pictured = { k: ProfileStats.Kind -> (catalogue?.faceOfSpecies(k.name) ?: k.trees[0]).photo != null }
    val have = remember(kinds, all) { kinds.sortedByDescending(pictured).let { if (all) it else it.take(8) } }
    val grey = remember(missing, all, have) { missing.sortedByDescending(pictured).let { if (all) it else it.take(12 - have.size) } }
    val shown = remember(have, grey) { (have.map { it to true } + grey.map { it to false }).sortedByDescending { pictured(it.first) } }
    val notYet = stringResource(R.string.stats_not_yet)
    CollectionGrid(shown) { (k, mine) ->
        Column(Modifier.clickable(role = Role.Button) { tapped(if (mine) "species-mine" else "species-grey", own); if (mine) host.openSpecies(k.name) else toFind = k }.testTag(if (mine) "stats-species-mine" else "stats-species-grey").semantics(mergeDescendants = true) { if (!mine) stateDescription = notYet }, horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(6.dp)) {
            Box {
                Box((if (mine) Modifier else Modifier.greyed()).size(68.dp).clip(CircleShape).background(brand.surfaceMuted), contentAlignment = Alignment.Center) {
                    // The species' own picture, chosen on the server (ProfileStatsPage.swift).
                    val photo = remember(k.name) { catalogue?.faceOfSpecies(k.name)?.photo }
                    if (photo != null) RemoteImage(photo.thumb ?: photo.url, null, Modifier.fillMaxSize(), placeholder = false)
                    else Icon(Sym.TreeFill, null, tint = brand.moss.copy(alpha = 0.6f), modifier = Modifier.size(22.dp))
                }
            }
            Box(Modifier.alpha(if (mine) 1f else 0.7f)) { Caption(SpeciesShown.name(k.name)) }
        }
    }
    if (!all && kinds.size + missing.size > have.size + grey.size) {
        Box(Modifier.heightIn(min = 44.dp).clickable(role = Role.Button) { tapped("species-all", own); all = true }.testTag("stats-species-all"), contentAlignment = Alignment.CenterStart) {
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
                    Text(PlaceShown.name(p.place), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink)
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
        FlowRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp), verticalArrangement = Arrangement.spacedBy(8.dp), itemVerticalAlignment = Alignment.CenterVertically) {
            Text(stringResource(R.string.board_title), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 24.sp, color = brand.ink,
                modifier = Modifier.semantics { heading() })
            Text(stringResource(R.string.board_soon), fontFamily = BrandFace, fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = brand.moss,
                modifier = Modifier.background(brand.surface, CircleShape).padding(horizontal = 10.dp, vertical = 4.dp))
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
            // A quiet line, as "See all" (ProfileStatsPage.swift).
            Box(Modifier.heightIn(min = 44.dp).clickable(enabled = !busy, role = Role.Button) {
                if (host.userId == null) { wanting = true; host.signIn(SignInReason.Feedback) } else join()
            }.testTag("leaderboard-tellme"), contentAlignment = Alignment.CenterStart) {
                Text(stringResource(R.string.board_tell), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
            }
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
