// The map's search page, ported from ios Screens/MapSearch.swift: a full screen
// over everything, the field with a back arrow, four lanes once two letters are
// typed (Top results, Places, Species, Trees), and before that the trees near you
// and the places worth a trip. Places are countries and our cities (popularity
// first), species match by name, Latin or any other name, trees by a word of
// their name from four letters. The typed part of a name is drawn heavier.
//
// Recent searches (signed in, on the server: account/RecentSearches.kt) sit under
// the empty field. Every other place comes from our own list (EmptyPlace.kt): the
// grey card, the places, and the nearest tree we do hold.

package app.ancienttrees.ui

import app.ancienttrees.feed.PlaceShown
import app.ancienttrees.feed.shownCity
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import android.content.res.Resources
import app.ancienttrees.R
import app.ancienttrees.feed.shownName
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.feed.shownCommonName
import androidx.compose.ui.platform.testTag
import app.ancienttrees.account.RecentSearches
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.GlobalScope
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.nestedscroll.nestedScroll
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.draw.drawBehind
import androidx.compose.animation.core.tween
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.statusBars
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.SpeciesHit
import app.ancienttrees.feed.SpeciesSearch
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.filterSpecies

private enum class Lane(val label: Int) { TOP(R.string.search_lane_top), PLACES(R.string.search_lane_places), SPECIES(R.string.search_lane_species), TREES(R.string.search_lane_trees), PEOPLE(R.string.search_lane_people) }

private data class CityRow(val slug: String, val name: String, val country: String, val count: Int, val lat: Double, val lng: Double)
private data class CountryRow(val name: String, val count: Int, val cities: Int)
private data class PlaceRow(val id: String, val name: String, val sub: String, val icon: ImageVector, val hit: SearchHit)

/** SearchIndex: built once per catalogue. */
private class SearchIndex(c: Catalogue) {
    val cities: List<CityRow> = c.byCity.map { (slug, ts) ->
        CityRow(slug, ts[0].city, ts[0].country, ts.size, ts.sumOf { it.lat } / ts.size, ts.sumOf { it.lng } / ts.size)
    }.sortedWith(compareByDescending<CityRow> { c.popularity(it.slug) }.thenByDescending { it.count })
    val countries: List<CountryRow> = c.byCountry.map { (name, ts) ->
        CountryRow(name, ts.size, ts.map { it.citySlug }.toSet().size)
    }.sortedByDescending { it.count }
    // Both titles: a Dutch phone finds "De eik van Baarn" by either.
    val folded: List<Pair<Tree, String>> = c.trees.map { it to fold(if (it.shownName == it.name) it.name else it.name + " " + it.shownName) }

    fun treesNamed(q: String): List<Tree> = folded.filter { it.second.startsWith(q) || it.second.contains(" $q") }.map { it.first }

    companion object {
        // ONE INDEX PER CATALOGUE, NOT PER OPEN (Hidde on his Samsung, build 13,
        // 2026-12-09: "wanneer je zoek aan klikt in discover gaat het clunky en
        // langzaam"). The search screen is new at every tap, and it built this index
        // (every place sorted, every tree name folded) in the frame it starts to rise
        // and the keyboard comes up. Kept for as long as the catalogue is the same one.
        @Volatile private var last: Pair<Catalogue, SearchIndex>? = null
        fun of(c: Catalogue): SearchIndex {
            last?.let { (cat, idx) -> if (cat === c) return idx }
            return SearchIndex(c).also { last = c to it }
        }
    }
}

/** Builds the search index off the main thread, so the first tap on search finds it ready. */
suspend fun warmSearch(c: Catalogue) {
    kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Default) { SearchIndex.of(c) }
}

/** For the test: the same catalogue hands back the same index. */
internal fun searchIndexIsShared(c: Catalogue): Boolean = SearchIndex.of(c) === SearchIndex.of(c)

/** Who is searching: the account's recent searches need a signed-in token (MainActivity provides it). */
data class SearchAccount(
    val signedIn: Boolean = false,
    val token: suspend () -> String? = { null },
    /** `-recentdemo`: three rows so the section can be looked at without signing in. */
    val recentDemo: Boolean = false,
    /** The empty card's Add a tree: the camera flow (navigator.collectNearby). */
    val addTree: () -> Unit = {},
    /** People by name (Profiles.search), signed in only (2026-11-30). */
    val searchPeople: suspend (String) -> List<app.ancienttrees.account.Profiles.Profile> = { emptyList() },
    /** This account's id, so you are never in your own results. */
    val myId: suspend () -> String? = { null },
    /** Somebody's profile, pushed (routes.openPerson). */
    val openPerson: (String) -> Unit = {},
    /** `-peopledemo`: two made-up people named after what was typed, so the rows can be looked at without signing in. */
    val peopleDemo: Boolean = false,
)

val LocalSearchAccount = compositionLocalOf { SearchAccount() }

private fun fold(s: String) = SpeciesSearch.fold(s)
/** "12 trees" in the phone's language; null resources write the English the account stores (recent_searches). */
private fun treesLabel(res: Resources?, n: Int) = res?.getQuantityString(R.plurals.discover_trees, n, n) ?: if (n == 1) "1 tree" else "$n trees"

@Composable
fun MapSearch(
    catalogue: Catalogue,
    origin: Here,
    initial: String,
    onPick: (SearchHit) -> Unit,
    /** At the tap, before the cover has slid away: the map moves while it goes (MapTab.swift take). */
    onPickStart: (SearchHit) -> Unit = {},
    onBack: () -> Unit,
    /** The words as they stand at a pick, so Back from the page it opened finds the results again. */
    onQuery: (String) -> Unit = {},
    /** Back from a result: the results are already there, no rise and no keyboard. */
    instant: Boolean = false,
    /**
     * Where the tapped bar's top stands, px from the top of the screen (Discover's
     * bar stands lower than where the field rests): the field opens on it and
     * rises from there. Null: the map's bar, already where the field rests.
     */
    fromY: Float? = null,
) {
    val brand = Brand.colors
    var query by remember { mutableStateOf(initial) }
    var lane by remember { mutableStateOf(Lane.TOP) }
    val res = LocalContext.current.resources
    val backSaid = stringResource(R.string.back_to_map)
    val clearSaid = stringResource(R.string.pin_address_clear)
    val index = remember(catalogue) { SearchIndex.of(catalogue) }
    val focus = remember { FocusRequester() }
    LaunchedEffect(Unit) { if (!instant) runCatching { focus.requestFocus() } }
    // THE BAR YOU TAP IS THE BAR YOU TYPE IN (MapSearch.swift SearchBar; Hidde,
    // 2026-12-09, "dat de zoekbalk die inklikt blijft staan en wordt gebruikt, maar
    // dat er een witte achtergrond achter komt"): no screen sliding up; the field
    // stands on the tapped bar, the white and the suggestions fade in behind it,
    // and on the way out fade away again with the field back on its bar.
    val keyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
    val appear = remember { androidx.compose.animation.core.Animatable(if (instant) 1f else 0f) }
    val leaveScope = rememberCoroutineScope()
    var leaving by remember { mutableStateOf(false) }
    LaunchedEffect(Unit) { appear.animateTo(1f, tween(220, easing = Motion.EaseOut)) }
    fun leave(then: () -> Unit) {
        if (leaving) return
        leaving = true
        keyboard?.hide()
        leaveScope.launch {
            appear.animateTo(0f, tween(180, easing = androidx.compose.animation.core.FastOutLinearInEasing))
            then()
        }
    }
    val density = androidx.compose.ui.platform.LocalDensity.current
    val restY = WindowInsets.statusBars.getTop(density) + with(density) { SearchBarSpec.TOP.toPx() }
    val lift = fromY?.let { it - restY } ?: 0f
    BackHandler { leave(onBack) }
    // The keyboard goes as soon as the results move (.scrollDismissesKeyboard(.immediately)).
    val dropKeyboard = remember {
        object : androidx.compose.ui.input.nestedscroll.NestedScrollConnection {
            override fun onPreScroll(available: androidx.compose.ui.geometry.Offset, source: androidx.compose.ui.input.nestedscroll.NestedScrollSource): androidx.compose.ui.geometry.Offset {
                if (source == androidx.compose.ui.input.nestedscroll.NestedScrollSource.UserInput && available.y != 0f) keyboard?.hide()
                return androidx.compose.ui.geometry.Offset.Zero
            }
        }
    }
    val who = LocalSearchAccount.current
    val scope = rememberCoroutineScope()
    val recent = remember { RecentSearches() }
    // Recent searches: the account's newest five, signed in only.
    LaunchedEffect(Unit) {
        if (who.recentDemo) { recent.demo(demoRecent(catalogue, index)); return@LaunchedEffect }
        if (who.signedIn) recent.load(who.token())
    }
    // Every other place there is, a beat after the last keystroke, and which query
    // they answer so a stale answer is never shown under a newer one. Not asked
    // when one of OUR places carries the name typed or begins with it: "barce" is
    // Barcelona, whatever town is called Barce (search-form.ts `strong`).
    var realPlaces by remember { mutableStateOf<List<RealPlace>>(emptyList()) }
    var nearestToTop by remember { mutableStateOf<Pair<Tree, Double>?>(null) }
    var answered by remember { mutableStateOf<String?>(null) }
    LaunchedEffect(query) {
        val q = query.trim()
        if (q.length < 3 || oursBegin(catalogue, index, q)) {
            realPlaces = emptyList(); answered = if (q.length < 3) null else query; return@LaunchedEffect
        }
        delay(300)
        val found = EmptyPlace.lookup(q)
        nearestToTop = found.firstOrNull()?.let { EmptyPlace.nearest(catalogue, it.lat, it.lng) }
        realPlaces = found
        answered = query
    }
    // PEOPLE IN THE ONE SEARCH (Hidde, 2026-11-30; MapSearch.swift): from three
    // letters, where a word of the name begins, signed in only; two on Top
    // results under everything of ours, all of them under People. peopleFor is
    // the query they answer, so an old answer never shows under a newer one.
    var people by remember { mutableStateOf<List<app.ancienttrees.account.Profiles.Profile>>(emptyList()) }
    var peopleFor by remember { mutableStateOf<String?>(null) }
    LaunchedEffect(query, who.signedIn) {
        val q = query.trim()
        if (who.peopleDemo) {
            val name = q.replaceFirstChar { it.uppercase() }
            people = if (q.length >= 3) listOf(
                app.ancienttrees.account.Profiles.Profile("demo-1", "$name K.", null),
                app.ancienttrees.account.Profiles.Profile("demo-2", "$name van D.", null),
            ) else emptyList()
            peopleFor = query
            return@LaunchedEffect
        }
        if (q.length < 3 || !who.signedIn) {
            people = emptyList(); peopleFor = null
            if (lane == Lane.PEOPLE && !who.signedIn) lane = Lane.TOP
            return@LaunchedEffect
        }
        delay(300)
        val me = who.myId()
        val f = fold(q)
        people = who.searchPeople(q).filter { p ->
            val n = fold(p.displayName)
            p.userId != me && (n.startsWith(f) || n.contains(" $f"))
        }
        peopleFor = query
    }
    /** Every pick: recorded on the account (signed in only), then handed on. The
     *  upsert outlives this screen, as the iPhone's own Task does. */
    @OptIn(kotlinx.coroutines.DelicateCoroutinesApi::class)
    fun pick(hit: SearchHit) {
        if (who.signedIn) entryFor(catalogue, index, hit)?.let { e ->
            recent.demo(listOf(e) + recent.rows.filter { it.id != e.id })
            GlobalScope.launch { recent.record(e, who.token()) }
        }
        onQuery(query)
        onPickStart(hit)
        leave { onPick(hit) }
    }

    Column(
        Modifier
            .fillMaxSize()
            .drawBehind { drawRect(brand.ground.copy(alpha = appear.value)) }
            .statusBarsPadding()
            .imePadding()
            .testTag("map-search"),
    ) {
        // The field: the map's bar, typed into, with Back where the glass was.
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(SearchBarSpec.GAP),
            modifier = Modifier
                .graphicsLayer { translationY = (1f - appear.value) * lift }
                .padding(horizontal = 16.dp)
                .padding(top = SearchBarSpec.TOP, bottom = 10.dp)
                .fillMaxWidth()
                .searchBarFace(),
        ) {
            Box(
                contentAlignment = Alignment.Center,
                modifier = Modifier.size(width = 22.dp, height = SearchBarSpec.HEIGHT)
                    .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { leave(onBack) }
                    .semantics { contentDescription = backSaid },
            ) { Icon(Sym.ArrowBack, null, tint = brand.ink, modifier = Modifier.size(22.dp)) }
            Box(Modifier.weight(1f)) {
                if (query.isEmpty()) Text(stringResource(R.string.discover_search), fontSize = 16.sp, fontWeight = FontWeight.Medium, color = brand.inkSoft, maxLines = 1)
                BasicTextField(
                    value = query,
                    onValueChange = { query = it },
                    singleLine = true,
                    textStyle = sfStyle(fontSize = 16.sp, fontWeight = FontWeight.Medium, color = brand.ink),
                    // The app's tint, as the iPhone's caret is (review 2026-11-11: a moss caret
                    // after "lis" on the iPhone). It blinks on both phones, so a frame can miss it.
                    cursorBrush = SolidColor(brand.moss),
                    keyboardOptions = KeyboardOptions(autoCorrectEnabled = false, imeAction = ImeAction.Search),
                    // Search on the keyboard puts the keyboard away (.submitLabel(.search)).
                    keyboardActions = androidx.compose.foundation.text.KeyboardActions(onSearch = { keyboard?.hide() }),
                    modifier = Modifier.fillMaxWidth().focusRequester(focus),
                )
            }
            if (query.isNotEmpty()) {
                Box(
                    contentAlignment = Alignment.Center,
                    modifier = Modifier.size(width = 28.dp, height = SearchBarSpec.HEIGHT).clickable { query = "" }.semantics { contentDescription = clearSaid },
                ) { Icon(Sym.CancelFill, null, tint = brand.inkSoft, modifier = Modifier.size(20.dp)) }
            }
        }
        // The chips and the suggestions come in with the white.
        Column(Modifier.fillMaxSize().graphicsLayer { alpha = appear.value }) {
        if (query.length >= 2) {
            Row(
                horizontalArrangement = Arrangement.spacedBy(8.dp),
                modifier = Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp).padding(bottom = 6.dp),
            ) {
                // People only for a signed-in reader: names are signed-in only.
                for (l in Lane.entries.filter { who.signedIn || who.peopleDemo || it != Lane.PEOPLE }) {
                    val on = lane == l
                    Box(Modifier.height(44.dp).clickable { lane = l }, contentAlignment = Alignment.Center) {
                        Text(
                            stringResource(l.label),
                            fontSize = 14.sp,
                            fontWeight = FontWeight.SemiBold,
                            color = if (on) Color.White else brand.ink,
                            modifier = Modifier
                                .background(if (on) brand.canopy else brand.surface, RoundedCornerShape(50))
                                .then(if (on) Modifier else Modifier.border(1.dp, brand.hairline, RoundedCornerShape(50)))
                                .padding(horizontal = 14.dp, vertical = 9.dp),
                        )
                    }
                }
            }
        }
        Box(Modifier.fillMaxWidth().height(0.5.dp).background(brand.hairline))
        // Worked out once per query, lane and place, never per redraw: the screen
        // redraws for the geocoder's answer, the people lookup and the rise, and
        // each redraw ranked every place, species and tree again (2026-12-08).
        val ranked = remember(query, lane, origin, index) { rank(res, catalogue, index, query, lane, origin) }
        val nearby = remember(origin, catalogue) {
            catalogue.trees
                .filter { Geo.km(origin.lat, origin.lng, it.lat, it.lng) <= 100 }
                .sortedWith(compareBy<Tree>({ it.photo == null }, { Geo.km(origin.lat, origin.lng, it.lat, it.lng) }))
                .take(4)
        }
        LazyColumn(Modifier.fillMaxWidth().weight(1f).nestedScroll(dropKeyboard)) {
            if (query.length < 2) {
                val mine = recentRows(res, catalogue, index, recent.rows)
                if (mine.isNotEmpty()) {
                    item {
                        Row(
                            verticalAlignment = Alignment.CenterVertically,
                            modifier = Modifier.fillMaxWidth().padding(start = 16.dp, end = 4.dp).padding(top = 6.dp),
                        ) {
                            Eyebrow(stringResource(R.string.search_recent), Modifier.weight(1f))
                            Text(
                                stringResource(R.string.search_clear_all),
                                fontSize = 14.sp,
                                fontWeight = FontWeight.SemiBold,
                                color = brand.moss,
                                modifier = Modifier
                                    .clickable { scope.launch { recent.clear(who.token()) } }
                                    .padding(12.dp)
                                    .testTag("recent-clear"),
                            )
                        }
                    }
                    for (r in mine) item(key = "recent-" + r.entry.id) {
                        val removeSaid = stringResource(R.string.search_remove_recent, r.name)
                        Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth().testTag("recent-row")) {
                            Box(Modifier.weight(1f)) {
                                PlainResultRow(r.name, r.sub, Sym.History, onClick = { pick(r.hit) }, iconTint = brand.inkSoft)
                            }
                            Box(
                                contentAlignment = Alignment.Center,
                                modifier = Modifier
                                    .padding(end = 2.dp)
                                    .size(44.dp)
                                    .clickable { scope.launch { recent.remove(r.entry, who.token()) } }
                                    .semantics { contentDescription = removeSaid },
                            ) { Icon(Sym.Close, null, tint = brand.inkSoft, modifier = Modifier.size(19.dp)) }
                        }
                    }
                    item { Box(Modifier.padding(top = 10.dp).fillMaxWidth().height(0.5.dp).background(brand.hairline)) }
                }
                val near = nearby
                if (near.isNotEmpty()) {
                    item { Head(stringResource(R.string.feed_near)) }
                    for (t in near) item { Box(Modifier.testTag("search-result-tree")) { ResultRow(t.shownName, "${t.shownCommonName} · ${t.shownCity}", Sym.Park, query) { pick(SearchHit.OneTree(t)) } } }
                }
                item { Head(stringResource(R.string.search_places_worth)) }
                for (c in index.cities.take(6)) {
                    item {
                        ResultRow(PlaceShown.name(c.name), "${PlaceShown.country(c.country)} · ${treesLabel(res, c.count)}", Sym.Building, query) {
                            pick(SearchHit.City(c.slug, c.name, c.lat, c.lng))
                        }
                    }
                }
            } else {
                val r = ranked
                val showPlaces = lane == Lane.TOP || lane == Lane.PLACES
                val showSpecies = lane == Lane.TOP || lane == Lane.SPECIES
                val showTrees = lane == Lane.TOP || lane == Lane.TREES
                val ours = r.places.isEmpty() && r.species.isEmpty() && r.trees.isEmpty()
                val found = if (peopleFor == query) people else emptyList()
                val whoRows = when (lane) { Lane.PEOPLE -> found; Lane.TOP -> found.take(2); else -> emptyList() }
                val empty = (!showPlaces || r.places.isEmpty()) && (!showSpecies || r.species.isEmpty()) && (!showTrees || r.trees.isEmpty()) && whoRows.isEmpty()
                // NOTHING OF OURS BEGINS SO, BUT IT IS A PLACE (Hidde, 2026-10-25, and
                // every place since 2026-12-17). A species by that name comes first:
                // Cedar and Linden are towns too.
                val answer = if (showPlaces && answered == query && realPlaces.isNotEmpty()) {
                    PlaceAnswer.make(realPlaces, r.species.isNotEmpty(), nearestToTop?.second) { oursFor(catalogue, index, it) }.takeIf { !it.isEmpty }
                } else null
                val after = lane == Lane.TOP && r.species.isNotEmpty()
                // The card, our own places among the answers, the rest on the map, and
                // the nearest tree (MapSearch.swift elsewhere).
                fun elsewhere(a: PlaceAnswer, shown: List<String>) {
                    a.card?.let { town ->
                        item {
                            Box(Modifier.padding(horizontal = 16.dp).padding(top = 18.dp).testTag("empty-place-card")) {
                                EmptyPlaceCard(place = town.name, onAdd = who.addTree)
                            }
                        }
                    }
                    val mine = a.ours.mapNotNull { placeRow(res, catalogue, index, it) }.filter { it.id !in shown }
                    if (mine.isNotEmpty() || a.rest.isNotEmpty()) item { Head(stringResource(R.string.search_lane_places)) }
                    for (p in mine) item { ResultRow(p.name, p.sub, p.icon, query) { pick(p.hit) } }
                    for (pl in a.rest) item(key = "town-" + pl.id) {
                        Box(Modifier.testTag("empty-place-town")) {
                            PlainResultRow(
                                pl.name,
                                if (pl.place.isEmpty()) stringResource(R.string.search_show_on_map) else stringResource(R.string.search_country_show_on_map, pl.place),
                                Sym.PinDrop,
                                onClick = { pick(SearchHit.Place(pl.name, pl.lat, pl.lng, pl.span)) },
                            )
                        }
                    }
                    val top = a.from
                    val n = nearestToTop
                    if (top != null && n != null) {
                        item { Head(stringResource(R.string.search_nearest_tree)) }
                        item {
                            Box(Modifier.testTag("empty-place-nearest")) {
                                PlainResultRow(n.first.shownName, stringResource(R.string.search_distance_from, EmptyPlace.distance(n.second), top.name, n.first.shownCity), Sym.Park, onClick = { pick(SearchHit.OneTree(n.first)) })
                            }
                        }
                    }
                }
                if (answer != null && !after) {
                    elsewhere(answer, emptyList())
                } else if (ours && showPlaces && answered == query && whoRows.isEmpty()) {
                    item { Note(stringResource(R.string.search_nothing_matches, query)) }
                } else if (ours && showPlaces && query.trim().length >= 3) {
                    // Asking the list of places: a spinner at once, never an empty
                    // screen for the seconds it takes (the user walk, 2026-11-17).
                    item {
                        Box(Modifier.fillMaxWidth().padding(vertical = 24.dp).testTag("search-waiting"), contentAlignment = Alignment.Center) {
                            androidx.compose.material3.CircularProgressIndicator(color = brand.inkSoft, strokeWidth = 2.dp, modifier = Modifier.size(22.dp))
                        }
                    }
                } else if (empty && !(ours && showPlaces)) {
                    item { Note(stringResource(R.string.search_nothing_under, stringResource(lane.label).let { if (java.util.Locale.getDefault().language == "de") it else it.lowercase() })) }
                }
                if ((answer == null || after) && showPlaces && r.places.isNotEmpty()) {
                    if (lane == Lane.TOP) item { Head(stringResource(R.string.search_lane_places)) }
                    for (p in r.places) item { ResultRow(p.name, p.sub, p.icon, query) { pick(p.hit) } }
                }
                if (showSpecies && r.species.isNotEmpty()) {
                    if (lane == Lane.TOP) item { Head(stringResource(R.string.search_lane_species)) }
                    for ((s, hit) in r.species) {
                        item {
                            SpeciesResultRow(catalogue, s, hit, query) { pick(SearchHit.Species(s)) }
                        }
                    }
                }
                if (answer != null && after) elsewhere(answer, r.places.map { it.id })
                if (showTrees && r.trees.isNotEmpty()) {
                    if (lane == Lane.TOP) item { Head(stringResource(R.string.search_lane_trees)) }
                    for (t in r.trees) item { Box(Modifier.testTag("search-result-tree")) { ResultRow(t.shownName, "${t.shownCommonName} · ${t.shownCity}", Sym.Park, query) { pick(SearchHit.OneTree(t)) } } }
                }
                // Below everything of ours, as Spotify puts people under the music.
                if (whoRows.isNotEmpty()) {
                    if (lane == Lane.TOP) item { Head(stringResource(R.string.search_lane_people)) }
                    for (p in whoRows) item(key = "person-" + p.userId) { PersonResultRow(p, query) { pick(SearchHit.Person(p.userId)) } }
                }
            }
            item { Spacer(Modifier.height(24.dp)) }
        }
        }
    }
}

private fun countryRow(res: Resources, k: CountryRow) =
    PlaceRow("k:" + k.name, PlaceShown.country(k.name), countrySub(res, k), Sym.Public, SearchHit.Country(k.name))
private fun stateRow(res: Resources, c: Catalogue, st: app.ancienttrees.feed.USState) =
    PlaceRow("s:" + st.name, st.name, "${PlaceShown.country("United States")} · ${treesLabel(res, st.cities.sumOf { c.trees(it).size })}", Sym.Public, SearchHit.State(st.name))
private fun cityRow(res: Resources, city: CityRow) =
    PlaceRow("c:" + city.slug, PlaceShown.name(city.name), "${PlaceShown.country(city.country)} · ${treesLabel(res, city.count)}", Sym.Building, SearchHit.City(city.slug, city.name, city.lat, city.lng))

/** The row one of ours gets, the same as when our own search finds it. */
private fun placeRow(res: Resources, c: Catalogue, idx: SearchIndex, hit: SearchHit): PlaceRow? = when (hit) {
    is SearchHit.City -> idx.cities.firstOrNull { it.slug == hit.slug }?.let { cityRow(res, it) }
    is SearchHit.Country -> idx.countries.firstOrNull { it.name == hit.name }?.let { countryRow(res, it) }
    is SearchHit.State -> c.states.firstOrNull { it.name == hit.name }?.let { stateRow(res, c, it) }
    else -> null
}

private class Ranked(val places: List<PlaceRow>, val species: List<Pair<String, SpeciesHit>>, val trees: List<Tree>)

private fun rank(res: Resources, c: Catalogue, idx: SearchIndex, query: String, lane: Lane, origin: Here): Ranked {
    val q = fold(query)
    if (q.length < 2) return Ranked(emptyList(), emptyList(), emptyList())
    val places = ArrayList<PlaceRow>()
    fun startsAWord(name: String) = name.startsWith(q) || name.contains(" $q")
    // A country answers to its name in every language too (Suisse, Zwitserland, スイス;
    // Hidde 2026-12-08), as MapSearch.swift's countryOther and the website's countryAlt.
    fun countryOther(name: String) = c.countryAka(name).any { startsAWord(fold(it)) }
    for (k in idx.countries) {
        if (fold(k.name).startsWith(q) || countryOther(k.name)) {
            places.add(countryRow(res, k))
        }
    }
    // A US state answers like a country, in every language, where the website has its
    // page; its places answer to its names too (MapSearch.swift stateNamed, 2026-12-08).
    fun stateNamed(st: app.ancienttrees.feed.USState) =
        fold(st.name).startsWith(q) || st.aka.any { startsAWord(fold(it)) }
    for (st in c.states) {
        if (st.page != null && stateNamed(st)) {
            places.add(stateRow(res, c, st))
        }
    }
    for (city in idx.cities) {
        val n = fold(city.name)
        val other = c.aka(city.slug).any { startsAWord(fold(it)) }
        if (startsAWord(n) || fold(city.country).startsWith(q) || n.contains(q) || other || countryOther(city.country)
            || c.state(city.slug)?.let { stateNamed(it) } == true) {
            places.add(cityRow(res, city))
        }
    }
    val species = c.filterSpecies(c.speciesNames, query)
    var trees: List<Tree> = emptyList()
    if (q.length >= 4 || lane == Lane.TREES) {
        trees = idx.treesNamed(q).sortedWith(compareBy<Tree>({ it.photo == null }, { Geo.km(origin.lat, origin.lng, it.lat, it.lng) }))
    }
    if (lane != Lane.TOP) return Ranked(places.take(40), species.take(40), trees.take(40))
    val p = places.take(6)
    val s = species.take(if (p.isEmpty()) 6 else 2)
    val room = maxOf(0, 8 - p.size - s.size)
    return Ranked(p, s, trees.take(minOf(room, if (p.isEmpty()) 5 else 2)))
}

@Composable
private fun Head(text: String) {
    Eyebrow(text, Modifier.padding(horizontal = 16.dp).padding(top = 18.dp, bottom = 6.dp))
}

@Composable
private fun Note(text: String) {
    Text(text, fontSize = 15.sp, color = Brand.colors.inkSoft, modifier = Modifier.padding(horizontal = 16.dp).padding(top = 24.dp))
}

/**
 * The letters you typed, heavier (MapSearch.swift highlighted): what comes before
 * them regular, the typed part Black, the rest Bold; a name nothing matched is
 * Bold throughout. "Indianapo|lis|", "Elm, |lis|ted as Lombarts' Elm".
 */
private fun highlighted(name: String, query: String): AnnotatedString {
    val q = fold(query)
    val f = fold(name)
    val at = if (q.length >= 2) f.indexOf(q) else -1
    return buildAnnotatedString {
        if (at < 0 || at + q.length > name.length || f.length != name.length) {
            withStyle(SpanStyle(fontWeight = FontWeight.Bold)) { append(name) }
            return@buildAnnotatedString
        }
        append(name.substring(0, at))
        withStyle(SpanStyle(fontWeight = FontWeight.Black)) { append(name.substring(at, at + q.length)) }
        withStyle(SpanStyle(fontWeight = FontWeight.Bold)) { append(name.substring(at + q.length)) }
    }
}

@Composable
private fun ResultRow(name: String, sub: String, icon: ImageVector, query: String, onClick: () -> Unit) {
    val brand = Brand.colors
    PlainResultRow(
        name = name,
        sub = sub,
        icon = icon,
        onClick = onClick,
        title = {
            Text(highlighted(name, query), fontFamily = BrandFace, fontSize = 16.sp, color = brand.ink, maxLines = 1, overflow = TextOverflow.Ellipsis)
        },
    )
}

/** A person (2026-11-30): PlainResultRow's numbers with Find people's round face where
 *  the icon stands, 28 wide and 8 after it, so the name starts where every other row's does. */
@Composable
private fun PersonResultRow(p: app.ancienttrees.account.Profiles.Profile, query: String, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        modifier = Modifier
            .fillMaxWidth()
            .heightIn(min = 56.dp)
            .clickable(onClick = onClick)
            .padding(horizontal = 16.dp)
            .testTag("search-result-person"),
    ) {
        Avatar(p.avatarUrl, p.displayName, size = 28, initialSize = 12)
        Text(highlighted(p.displayName, query), fontFamily = BrandFace, fontSize = 16.sp, color = brand.ink,
             maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))
    }
}

/** A species: its name, then how it was found, the Latin in italics, and the count. */
@Composable
private fun SpeciesResultRow(c: Catalogue, name: String, hit: SpeciesHit, query: String, onClick: () -> Unit) {
    val brand = Brand.colors
    val count = treesLabel(LocalContext.current.resources, c.treesOfSpecies(name).size)
    val sci = c.scientificName(name)
    val via = (hit as? SpeciesHit.Other)?.via
    PlainResultRow(
        name = name,
        sub = "",
        icon = Sym.Leaf,
        onClick = onClick,
        title = {
            Text(highlighted(name, query), fontFamily = BrandFace, fontSize = 16.sp, color = brand.ink, maxLines = 1, overflow = TextOverflow.Ellipsis)
        },
        subLine = {
            Text(
                buildAnnotatedString {
                    if (via != null) append("$via · ")
                    if (sci != null) {
                        append(scientificName(sci)) // cultivar and rank words upright (scientificNameText)
                        append(" · ")
                    }
                    append(count)
                },
                fontSize = 12.sp,
                color = brand.inkSoft,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
        },
    )
}

/** One of our cities or countries carries exactly this name, in English or another language. */
private fun oursIsNamed(c: Catalogue, idx: SearchIndex, raw: String): Boolean {
    val q = fold(raw)
    if (idx.countries.any { k -> fold(k.name) == q || c.countryAka(k.name).any { fold(it) == q } }) return true
    // A US state's name in any language is ours too (MapSearch.swift oursIsNamed, 2026-12-08).
    if (c.states.any { st -> fold(st.name) == q || st.aka.any { fold(it) == q } }) return true
    return idx.cities.any { city -> fold(city.name) == q || c.aka(city.slug).any { fold(it) == q } }
}

/** One of our places is named so, or begins so (MapSearch.swift oursBegin). */
private fun oursBegin(c: Catalogue, idx: SearchIndex, raw: String): Boolean {
    val q = fold(raw)
    return oursIsNamed(c, idx, raw) || idx.cities.any { fold(it.name).startsWith(q) } ||
        idx.countries.any { fold(it.name).startsWith(q) } || c.states.any { it.page != null && fold(it.name).startsWith(q) }
}

/**
 * The place of ours one in the list stands for (MapSearch.swift oursFor): our city of
 * that name on that spot, our state, our country. Never "no trees" for one of ours.
 */
private fun oursFor(c: Catalogue, idx: SearchIndex, p: RealPlace): SearchHit? = when (p.kind) {
    "k" -> if (idx.countries.any { it.name == p.name }) SearchHit.Country(p.name) else null
    "r" -> if (p.country == "United States" && c.states.any { it.page != null && it.name == p.name }) SearchHit.State(p.name) else null
    "t", "n" -> {
        val w = fold(p.name)
        idx.cities.firstOrNull { city ->
            city.country == p.country && (fold(city.name) == w || c.aka(city.slug).any { fold(it) == w }) &&
                c.trees(city.slug).any { Geo.km(p.lat, p.lng, it.lat, it.lng) < 60 }
        }?.let { SearchHit.City(it.slug, it.name, it.lat, it.lng) }
    }
    else -> null
}

private fun countrySub(res: Resources?, k: CountryRow) = res?.getQuantityString(R.plurals.search_country_sub, k.cities, treesLabel(res, k.count), k.cities)
    ?: "${treesLabel(null, k.count)} in ${k.cities} ${if (k.cities == 1) "place" else "places"}"

/** What a pick is recorded as (MapSearch.entry(for:)). */
private fun entryFor(c: Catalogue, idx: SearchIndex, hit: SearchHit): RecentSearches.Entry? = when (hit) {
    is SearchHit.City -> RecentSearches.Entry(
        "city", hit.slug, hit.name,
        idx.cities.firstOrNull { it.slug == hit.slug }?.let { "${it.country} · ${treesLabel(null, it.count)}" }.orEmpty(),
    )
    is SearchHit.Country -> RecentSearches.Entry("country", hit.name, hit.name, idx.countries.firstOrNull { it.name == hit.name }?.let { countrySub(null, it) }.orEmpty())
    is SearchHit.Species -> RecentSearches.Entry("species", hit.name, hit.name, treesLabel(null, c.treesOfSpecies(hit.name).size))
    is SearchHit.OneTree -> RecentSearches.Entry("tree", hit.tree.id, hit.tree.name, "${hit.tree.commonName} · ${hit.tree.city}")
    // Only a town: the account keeps a point, not how wide to look at it.
    is SearchHit.Place -> if (hit.span != EmptyPlace.SPAN_METRES) null else RecentSearches.Entry(
        "place", String.format(java.util.Locale.US, "%.4f,%.4f", hit.lat, hit.lng), hit.name, "Show on the map",
    )
    // A person is not a search the account remembers (recent_searches holds places, species and trees).
    // Not kept: recent_searches takes city, country, species, tree and place (entry(for:)).
    is SearchHit.Person, is SearchHit.State -> null
}

private class RecentRow(val entry: RecentSearches.Entry, val name: String, val sub: String, val hit: SearchHit)

/** The account's rows read against today's catalogue; a row no longer ours is left out. */
private fun recentRows(res: Resources, c: Catalogue, idx: SearchIndex, rows: List<RecentSearches.Entry>): List<RecentRow> = rows.mapNotNull { e ->
    when (e.kind) {
        "city" -> idx.cities.firstOrNull { it.slug == e.ref }?.let {
            RecentRow(e, PlaceShown.name(it.name), "${PlaceShown.country(it.country)} · ${treesLabel(res, it.count)}", SearchHit.City(it.slug, it.name, it.lat, it.lng))
        }
        "country" -> idx.countries.firstOrNull { it.name == e.ref }?.let { RecentRow(e, PlaceShown.country(it.name), countrySub(res, it), SearchHit.Country(it.name)) }
        "species" -> if (e.ref in c.speciesNames) {
            val sci = c.scientificName(e.ref)
            val n = treesLabel(res, c.treesOfSpecies(e.ref).size)
            RecentRow(e, SpeciesShown.name(e.ref), if (sci != null) "$sci · $n" else n, SearchHit.Species(e.ref))
        } else null
        "tree" -> c.tree(e.ref)?.let { RecentRow(e, it.shownName, "${it.shownCommonName} · ${it.shownCity}", SearchHit.OneTree(it)) }
        "place" -> {
            val p = e.ref.split(",").mapNotNull { it.toDoubleOrNull() }
            // The account keeps the English words; the row speaks the phone's language.
            if (p.size == 2) RecentRow(e, e.label, e.sub.takeIf { it.isNotEmpty() && it != "Show on the map" } ?: res.getString(R.string.search_show_on_map), SearchHit.Place(e.label, p[0], p[1])) else null
        }
        else -> null
    }
}

/** Three rows for `-recentdemo`: Canada, Lisbon and a Lisbon tree, the mock's. */
private fun demoRecent(c: Catalogue, idx: SearchIndex): List<RecentSearches.Entry> {
    val out = ArrayList<RecentSearches.Entry>()
    (idx.countries.firstOrNull { it.name == "Canada" } ?: idx.countries.firstOrNull())?.let { k ->
        entryFor(c, idx, SearchHit.Country(k.name))?.let(out::add)
    }
    (idx.cities.firstOrNull { it.slug == "lisbon" } ?: idx.cities.firstOrNull())?.let { city ->
        entryFor(c, idx, SearchHit.City(city.slug, city.name, city.lat, city.lng))?.let(out::add)
        val ts = c.trees(city.slug)
        (ts.firstOrNull { it.name.contains("dragon", ignoreCase = true) } ?: ts.firstOrNull())?.let { t ->
            entryFor(c, idx, SearchHit.OneTree(t))?.let(out::add)
        }
    }
    return out
}


/**
 * THE ONE SEARCH BAR (MapSearch.swift `enum SearchBar`; Hidde, 2026-12-09, "ik zou
 * deze hetzelfde opbouwen ... mn voorkeur gaat uit naar de opmaak van de map
 * zoekbalk"): the map's bar, Discover's bar and the open field wear these numbers.
 */
object SearchBarSpec {
    val HEIGHT = 50.dp
    val TOP = 6.dp
    val GAP = 8.dp
}

/** The bar's capsule: the same on Map, Discover and while typing; [onClick] ripples inside it. */
@Composable
fun Modifier.searchBarFace(onClick: (() -> Unit)? = null): Modifier {
    val brand = Brand.colors
    val shape = RoundedCornerShape(50)
    return this
        .height(SearchBarSpec.HEIGHT)
        .shadow(8.dp, shape, ambientColor = Color.Black.copy(alpha = 0.10f), spotColor = Color.Black.copy(alpha = 0.10f))
        .background(brand.surface, shape)
        .border(1.dp, brand.hairline, shape)
        .clip(shape)
        .then(if (onClick != null) Modifier.clickable(onClick = onClick) else Modifier)
        .padding(horizontal = 16.dp)
}
