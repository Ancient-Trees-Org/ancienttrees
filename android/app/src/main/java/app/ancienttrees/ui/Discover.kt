// Discover, ported from ios Screens/Home.swift (HomeView), where every ruling
// behind this screen is written beside the code: shelves, not a settings list
// (2026-08-20); every row slides with the next card peeking (2026-10-10); the
// season hero (2026-10-10, 2026-10-13); New from visitors (2026-11-06); the
// order (2026-10-13); the stream at the end that keeps going (2026-10-10); the
// search field that slides away while you read down and comes back the moment
// you scroll up (Quick Return, 2026-10-12). Read the Swift before changing any
// of it here: Android copies the iPhone (DECISIONS.md 2026-11-10).
//
// ANDROID-FORCED DIFFERENCES (data/android-parity.json): Material Symbols for SF
// Symbols, Roboto for SF Pro, the system back, Material's pull-to-refresh spinner.

package app.ancienttrees.ui

import app.ancienttrees.feed.PlaceShown
import app.ancienttrees.feed.shownCity
import app.ancienttrees.feed.shownCountry
import androidx.compose.ui.platform.testTag
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.activity.compose.BackHandler
import androidx.compose.animation.core.animateIntAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.snapping.rememberSnapFlingBehavior
import androidx.compose.ui.semantics.Role
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.DropdownMenu
import androidx.compose.foundation.gestures.snapping.SnapPosition
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.wrapContentWidth
import androidx.compose.foundation.layout.requiredSize
import androidx.compose.foundation.layout.windowInsetsTopHeight
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyListScope
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.layout.onGloballyPositioned
import androidx.compose.ui.layout.positionInRoot
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.input.nestedscroll.NestedScrollConnection
import androidx.compose.ui.input.nestedscroll.NestedScrollSource
import androidx.compose.ui.input.nestedscroll.nestedScroll
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.layout.layout
import androidx.compose.ui.layout.onSizeChanged
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.feed.shownName
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.account.AmbassadorAsk
import app.ancienttrees.account.NewFromVisitors
import app.ancienttrees.account.Trending
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.Record
import app.ancienttrees.feed.Season
import app.ancienttrees.feed.Shelves
import app.ancienttrees.feed.SpeciesCard
import app.ancienttrees.feed.SpeciesSearch
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.TreeCollection
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import java.util.Calendar
import java.util.Locale

/** Where a tap on Discover goes that is not Discover's own page (Home.swift's navigator). */
class DiscoverActions(
    val openTree: (Tree) -> Unit,
    /** A city or a country: the map, framed on it (PlaceLink, never a pushed page). */
    val openPlace: (SearchHit) -> Unit,
    /** A species: its own page (Home.swift NavigationLink(Route.species)). */
    val openSpecies: (String) -> Unit,
    /** Somebody's public profile, signed in (Route.person). */
    val openPerson: (String) -> Unit,
    val showMap: () -> Unit,
    /** The Feed tab, New from visitors' See all (2026-11-26). */
    val openFeed: () -> Unit = {},
    /** Your Want to visit list (My trees). */
    val openWantToVisit: () -> Unit,
    /** The camera, as every other entry to it does (navigator.collectNearby). */
    val addTree: () -> Unit,
    /** Sign in, then [then] once the account is in (nudge.require). */
    val signIn: (then: (() -> Unit)?) -> Unit,
    val searching: (Boolean) -> Unit,
    /** A list or a See all, pushed on Discover's stack (Pages.kt). */
    val openPage: (DiscoverPage) -> Unit = {},
    /** Whether the server says you are signed in, read at the moment of use (account.isSignedIn). */
    val signedIn: () -> Boolean = { false },
    /** Your session's token, fresh, or null signed out (account.freshToken()). */
    val token: suspend () -> String? = { null },
    /** Follow (true) or unfollow (false) somebody; true when the account took it (Activity's Follow back). */
    val follow: suspend (userId: String, on: Boolean) -> Boolean = { _, _ -> false },
)

/** One page pushed on Discover's own stack: a list, or a See all. */
sealed class DiscoverPage {
    data class Collection(val slug: String) : DiscoverPage()
    data class Index(val kind: IndexKind) : DiscoverPage()
    /** Every photograph visitors sent, the See all behind New from visitors (Route.visitors). */
    data object Visitors : DiscoverPage()
    /** The hearts other people gave your photographs, behind the bell (Route.activity). */
    data object Activity : DiscoverPage()
}

enum class IndexKind { CITIES, COUNTRIES, SPECIES, OLDEST, ISLANDS }

private val TILE_WIDTH = 120.dp
private val TILE_SHAPE = RoundedCornerShape(12.dp)
internal val VISITOR_LINE_HEIGHT = 44.dp
private val VISITOR_LINE_ROOM = 28.dp

@Composable
fun treeCount(n: Int): String = pluralStringResource(R.plurals.discover_trees, n, n)

@Composable
fun DiscoverScreen(
    catalogue: Catalogue,
    origin: Here,
    located: Boolean,
    signedIn: Boolean,
    email: String?,
    wantToVisit: Set<String>,
    token: suspend () -> String?,
    refresh: suspend () -> Unit,
    scrollToTop: Int,
    discoverTo: String?,
    act: DiscoverActions,
    /** A collection a link asked for, with a nonce so the same link twice opens it twice. */
    openCollection: Pair<Long, String>? = null,
    /** The places you look after (Profiles.myPlaces): their ambassador row is not yours to see. */
    myPlaces: List<String> = emptyList(),
    /** A page is pushed over Discover: Back from it may land on the search it came from. */
    covered: Boolean = false,
    /** -discoverloading: the server rows stay placeholders, for the loading state's picture. */
    holdLoading: Boolean = false,
) {
    val brand = Brand.colors
    val month = remember { Calendar.getInstance().get(Calendar.MONTH) + 1 }
    // Rebuilt when the catalogue changes, and when a fix arrives or moves a long
    // way: a tenth of a degree is about ten kilometres (Home.swift .task(id:)).
    val deck = remember(catalogue.version, located, (origin.lat * 10).toInt(), (origin.lng * 10).toInt()) {
        Shelves.build(catalogue, origin.lat, origin.lng, located, month)
    }
    var visitorRows by remember { mutableStateOf<List<NewFromVisitors.Row>>(emptyList()) }
    // Whether each server row has answered once: until then it stands as a
    // placeholder of its final shape, never again after (CONVENTIONS.md "A row
    // that loads from the server", 2026-11-29; Home.swift).
    var visitorsLoaded by remember { mutableStateOf(false) }
    // A ROW THAT DID NOT ARRIVE IS ASKED AGAIN when Discover comes back in front, on the
    // app's return and when the connection does (Home.swift, 2026-12-20); one that did,
    // once per account and once per catalogue.
    var returns by remember { mutableIntStateOf(0) }
    androidx.lifecycle.compose.LifecycleEventEffect(androidx.lifecycle.Lifecycle.Event.ON_RESUME) { if (visitorsLoaded) returns++ }
    val online = app.ancienttrees.account.Connection.back
    var visitorRowsFor by remember { mutableStateOf<Boolean?>(null) }
    LaunchedEffect(signedIn, covered, returns, online) {
        if (holdLoading || (visitorRowsFor == signedIn && visitorRows.isNotEmpty())) return@LaunchedEffect
        visitorRows = NewFromVisitors.load(token()) { NewFromVisitors.known(it) { id -> catalogue.tree(id) } }
        visitorRowsFor = signedIn
        visitorsLoaded = true
    }
    // Trending this month, from the server (account/Trending.kt).
    var trending by remember { mutableStateOf<List<Tree>>(emptyList()) }
    var trendingLoaded by remember { mutableStateOf(false) }
    var trendingFor by remember { mutableStateOf<String?>(null) }
    LaunchedEffect(catalogue.version, covered, returns, online) {
        if (holdLoading || trendingFor == catalogue.version) return@LaunchedEffect
        Trending.load(null) { catalogue.tree(it) }?.takeIf { it.isNotEmpty() }?.let {
            trending = it
            trendingFor = catalogue.version
        }
        trendingLoaded = true
    }
    LaunchedEffect(openCollection) { openCollection?.let { act.openPage(DiscoverPage.Collection(it.second)) } }
    var searching by remember { mutableStateOf(false) }
    // Where Discover's bar stands, so the search field opens on it (SearchBar).
    var barY by remember { androidx.compose.runtime.mutableFloatStateOf(0f) }
    // The search index is built while Discover is read, never at the tap (2026-12-09).
    LaunchedEffect(catalogue) { warmSearch(catalogue) }
    LaunchedEffect(searching) { act.searching(searching) }
    // BACK FROM A RESULT LANDS ON THE RESULTS (iOS walk 2026-11-25, F9): a species
    // or a tree picked from the search is a page pushed over Discover; when it goes,
    // the search comes back with the words as they were, as in Google Maps and AllTrails.
    var lastQuery by remember { mutableStateOf("") }
    var resumeQuery by remember { mutableStateOf<String?>(null) }
    var resumed by remember { mutableStateOf(false) }
    LaunchedEffect(covered, resumeQuery) {
        if (!covered && resumeQuery != null) {
            lastQuery = resumeQuery!!
            resumeQuery = null
            resumed = true
            searching = true
        }
    }

    val list = rememberLazyListState()
    val scope = rememberCoroutineScope()
    // A visitor's name, tapped signed out (Home.swift openVisitor): the server
    // hands the account id only to a signed-in caller, so after the sign-in the
    // row is asked again and the tap finishes on the profile it was for,
    // never back on Discover (Hidde, 2026-11-12, the web's Isabelle R.).
    val openVisitor: (NewFromVisitors.Row) -> Unit = { r ->
        val id = r.authorId
        if (id != null && signedIn) act.openPerson(id) else act.signIn {
            scope.launch {
                val rows = NewFromVisitors.load(token()) { NewFromVisitors.known(it) { id -> catalogue.tree(id) } }
                visitorRows = rows
                rows.firstOrNull { it.sightingId == r.sightingId }?.authorId?.let(act.openPerson)
            }
        }
    }
    val density = LocalDensity.current
    // QUICK RETURN (Hidde, 2026-10-12): the header slides away reading down and
    // returns on any scroll up; near the top it is always there.
    var headerPx by remember { mutableIntStateOf(with(density) { 140.dp.roundToPx() }) }
    val nearTop by remember {
        derivedStateOf { list.firstVisibleItemIndex == 0 && list.firstVisibleItemScrollOffset < headerPx }
    }
    // It follows the finger and settles when let go, as the Feed's (FeedHeader.kt;
    // tester build 13 found the flip jerky there, and this header flipped the same way).
    val extraPx = with(density) { 80.dp.roundToPx() }
    var shift by remember { androidx.compose.runtime.mutableFloatStateOf(0f) }
    val hideBy = { (headerPx + extraPx).toFloat() }
    val headerHidden = shift < 0f
    // .snappy(duration: 0.25) (Home.swift:261) for every settle.
    LaunchedEffect(nearTop) {
        if (nearTop) androidx.compose.animation.core.animate(shift, 0f, animationSpec = Motion.snappy(0.25f)) { v, _ -> shift = v }
    }
    val quickReturn = remember {
        object : NestedScrollConnection {
            override fun onPostScroll(consumed: Offset, available: Offset, source: NestedScrollSource): Offset {
                if (consumed.y > 0f || !nearTop) shift = FeedHeader.follow(shift, consumed.y, hideBy())
                return Offset.Zero
            }

            override suspend fun onPostFling(
                consumed: androidx.compose.ui.unit.Velocity,
                available: androidx.compose.ui.unit.Velocity,
            ): androidx.compose.ui.unit.Velocity {
                val target = FeedHeader.settle(shift, hideBy(), nearTop)
                if (target != shift) androidx.compose.animation.core.animate(shift, target, animationSpec = Motion.snappy(0.25f)) { v, _ -> shift = v }
                return androidx.compose.ui.unit.Velocity.Zero
            }
        }
    }
    val headerShift = shift.toInt()
    // Tapping Discover while on Discover scrolls back up.
    LaunchedEffect(scrollToTop) {
        if (scrollToTop > 0) {
            list.animateScrollToItem(0)
            androidx.compose.animation.core.animate(shift, 0f, animationSpec = Motion.snappy(0.25f)) { v, _ -> shift = v }
        }
    }
    // -discoverto=species or -discoverto=tail scrolls there for the sweep.
    LaunchedEffect(discoverTo, deck) {
        val to = discoverTo ?: return@LaunchedEffect
        delay(1500)
        runCatching { list.scrollToItem(keyIndex(deck, visitorRows, catalogue, to, trending.size)) }
    }

    Box(Modifier.fillMaxSize().background(brand.ground).testTag("explore-home")) {
        PullRefresh(onRefresh = refresh, under = with(density) { headerPx.toDp() }) {
            LazyColumn(
                state = list,
                contentPadding = PaddingValues(top = with(density) { headerPx.toDp() } + 6.dp),
                modifier = Modifier.fillMaxSize().nestedScroll(quickReturn),
            ) {
                discoverContent(
                    deck, catalogue, origin, located, signedIn, wantToVisit, visitorRows, email, token, act, myPlaces,
                    trending = trending,
                    trendingLoaded = trendingLoaded,
                    visitorsLoaded = visitorsLoaded,
                    open = act.openPage,
                    openVisitor = openVisitor,
                )
                item(key = "end") { Spacer(Modifier.height(30.dp + 90.dp)) } // clear of the floating tab bar
            }
        }
        // PINNED, sliding away and back (Home.swift safeAreaInset).
        Column(
            verticalArrangement = Arrangement.spacedBy(20.dp),
            modifier = Modifier
                .offset { androidx.compose.ui.unit.IntOffset(0, headerShift) }
                .onSizeChanged { headerPx = it.height }
                .testTag("discover-header")
                .fillMaxWidth()
                .background(brand.ground)
                .statusBarsPadding()
                .padding(horizontal = 16.dp)
                .padding(top = 4.dp, bottom = 10.dp),
        ) {
            androidx.compose.foundation.layout.Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    stringResource(R.string.tab_discover),
                    fontFamily = BrandFace,
                    fontWeight = FontWeight.Bold,
                    fontSize = 32.sp,
                    color = brand.ink,
                    modifier = Modifier.weight(1f).semantics { heading() },
                )
                // The bell moved to the Feed (2026-11-26, Instagram's and Strava's place).
            }
            SearchField(Modifier.onGloballyPositioned { barY = it.positionInRoot().y }) { searching = true }
        }
        // While the header is away, the status bar keeps a solid strip.
        Box(
            Modifier
                .fillMaxWidth()
                .windowInsetsTopHeight(WindowInsets.statusBars)
                .alpha(if (headerHidden) 1f else 0f)
                .background(brand.ground),
        )
    }


    val searchWho = LocalSearchAccount.current
    if (searching) {
        MapSearch(
            catalogue = catalogue,
            origin = origin,
            initial = if (resumed) lastQuery else "",
            onPick = { hit ->
                searching = false
                resumed = false
                // A PLACE LANDS ON THE MAP, as the map's own search does (2026-11-03).
                when (hit) {
                    is SearchHit.City, is SearchHit.Country, is SearchHit.State, is SearchHit.Place -> act.openPlace(hit)
                    is SearchHit.Species -> { resumeQuery = lastQuery; act.openSpecies(hit.name) }
                    is SearchHit.OneTree -> { resumeQuery = lastQuery; TreeSource.mark("search"); act.openTree(hit.tree) }
                    // Somebody's profile, pushed; Back returns to the results.
                    is SearchHit.Person -> { resumeQuery = lastQuery; searchWho.openPerson(hit.userId) }
                }
            },
            onBack = { searching = false; resumed = false },
            onQuery = { lastQuery = it },
            instant = resumed,
            fromY = barY,
        )
    }
}

/** The LazyColumn index of a section, for -discoverto (counted the way discoverContent emits). */
private fun keyIndex(deck: Shelves, rows: List<NewFromVisitors.Row>, c: Catalogue, to: String, trending: Int = 0): Int {
    val keys = ArrayList<String>()
    if (deck.best.size >= 3) keys += "best"
    if (trending >= 3) keys += "discover-trending"
    if (NewFromVisitors.tiles(rows) { c.tree(it) }.size >= NewFromVisitors.MINIMUM) keys += "visitors"
    keys += "cities"
    deck.here?.let { (slug, _) -> if (c.ambassadors(slug).isEmpty() && !c.seated(slug)) keys += "ambassador" }
    if (listTiles(deck, c) >= 3) keys += "discover-lists"
    keys += "discover-want"
    if (deck.countries.isNotEmpty()) keys += "countries"
    if (deck.species.isNotEmpty()) keys += "discover-species"
    keys += "growing"
    keys += "discover-tail"
    return keys.indexOf("discover-$to").coerceAtLeast(0)
}

/** Home.swift's search field, a button that opens MapSearch. */
@Composable
private fun SearchField(modifier: Modifier = Modifier, onClick: () -> Unit) {
    val brand = Brand.colors
    // THE MAP'S BAR (MapSearch.kt searchBarFace; Hidde, 2026-12-09: Map and
    // Discover one component, the map's look).
    Row(
        horizontalArrangement = Arrangement.spacedBy(SearchBarSpec.GAP),
        verticalAlignment = Alignment.CenterVertically,
        modifier = modifier
            .fillMaxWidth()
            .searchBarFace(onClick)
            .testTag("explore-search"),
    ) {
        Icon(Sym.SearchSemibold, null, tint = brand.ink, modifier = Modifier.size(22.dp))
        Text(
            stringResource(R.string.discover_search),
            fontSize = 16.sp,
            fontWeight = FontWeight.Medium,
            color = brand.inkSoft,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

/** The islands' face for the lists shelf: from three islands, the first with a photograph. */
private fun islandFace(deck: Shelves, c: Catalogue): Tree? =
    if (deck.islands.size >= 3) deck.islands.firstNotNullOfOrNull { c.faceOfCity(it.slug) } else null

/** How many tiles the lists shelf holds: the records, the lists, the islands as one. */
private fun listTiles(deck: Shelves, c: Catalogue): Int =
    deck.records.size + deck.lists.size + (if (islandFace(deck, c) != null) 1 else 0)

// MARK: - the page, in Hidde's order of 2026-11-27 (Home.swift `shelves`): At
// their best now opens, Trending, New from visitors (high, not the opener),
// the cities and the seat, one lists shelf, Want to visit, the indexes.

private fun LazyListScope.discoverContent(
    deck: Shelves,
    c: Catalogue,
    origin: Here,
    located: Boolean,
    signedIn: Boolean,
    want: Set<String>,
    visitorRows: List<NewFromVisitors.Row>,
    email: String?,
    token: suspend () -> String?,
    act: DiscoverActions,
    myPlaces: List<String>,
    trending: List<Tree>,
    trendingLoaded: Boolean,
    visitorsLoaded: Boolean,
    open: (DiscoverPage) -> Unit,
    openVisitor: (NewFromVisitors.Row) -> Unit,
) {
    fun tag(t: Tree): String = tagFor(t, origin, located)

    // The first block emitted sits at the top with no gap above it.
    var top = true
    fun block(key: String, content: @Composable () -> Unit) {
        block(key, first = top, content = content)
        top = false
    }

    if (deck.best.size >= 3) {
        block("best") {
            Section(stringResource(R.string.discover_best)) { TileShelf(deck.best, ::tag, onOpen = { TreeSource.mark("discover/best"); act.openTree(it) }) }
        }
    }

    // TRENDING THIS MONTH after the first shelf, where Polarsteps puts it (2026-11-26).
    // Until the server answers, the row stands in its final shape and the
    // content fades in where it stood (CONVENTIONS.md "A row that loads from
    // the server", Home.swift).
    if (trending.size >= 3 || !trendingLoaded) {
        block("discover-trending") {
            Section(stringResource(R.string.discover_trending)) {
                androidx.compose.animation.Crossfade(trending.size >= 3, animationSpec = androidx.compose.animation.core.tween(200), label = "trending") { ready ->
                    if (ready) TrendingShelf(trending) { TreeSource.mark("discover/trending"); act.openTree(it) } else TrendingLoading()
                }
            }
        }
    }

    // NEW FROM VISITORS (Hidde, 2026-11-06): one tile per tree, the person under it.
    val fresh = NewFromVisitors.tiles(visitorRows) { c.tree(it) }
    if (fresh.size >= NewFromVisitors.MINIMUM || !visitorsLoaded) {
        block("visitors") {
            Section(stringResource(R.string.discover_visitors), seeAll = { act.openFeed() }) {
              androidx.compose.animation.Crossfade(fresh.size >= NewFromVisitors.MINIMUM, animationSpec = androidx.compose.animation.core.tween(200), label = "visitors") { ready ->
               if (!ready) VisitorsLoading() else
                Shelf(Modifier.trimBottom(VISITOR_LINE_ROOM)) {
                    items(fresh, key = { it.first.sightingId }) { (row, tree, shot) ->
                        Column(verticalArrangement = Arrangement.spacedBy(7.dp)) {
                            Tile(tree, tree.shownCity, Modifier.width(TILE_WIDTH).testTag("visitor-tile"), shot = shot, saveable = true) { TreeSource.mark("discover/visitors"); act.openTree(tree) }
                            // The tree's name, then who and when (Home.swift, 2026-11-20).
                            Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                                VisitorTitle(tree.shownName, TILE_WIDTH, Modifier.height(36.dp).clickable { TreeSource.mark("discover/visitors"); act.openTree(tree) })
                                VisitorLine(row, TILE_WIDTH, openVisitor)
                            }
                        }
                    }
                }
              }
            }
        }
    }

    // Under the trees other people added, since 2026-12-22 (Home.swift growingCard).
    block("growing") { GrowingCard(act.addTree) }

    block("cities") {
        Section(stringResource(R.string.discover_cities), seeAll = { open(DiscoverPage.Index(IndexKind.CITIES)) }) {
            Shelf(Modifier.padding(bottom = 4.dp)) {
                items(deck.cities.take(14), key = { it.slug }) { city ->
                    PlaceCard(PlaceShown.name(city.name), treeCount(city.count), c.faceOfCity(city.slug)) {
                        TreeSource.tapped("cities")
                        act.openPlace(SearchHit.City(city.slug, city.name, 0.0, 0.0))
                    }
                }
            }
        }
    }

    // The open seat of the city you are standing in, right after the cities (Hidde, 2026-10-14).
    deck.here?.let { (slug, name) ->
        if (c.ambassadors(slug).isEmpty() && !c.seated(slug)) {
            block("ambassador") {
                AmbassadorWantedRow(name, signedIn, email, token, act, myPlaces, Modifier.padding(horizontal = 16.dp))
            }
        }
    }

    // LISTS WITH AN OPINION, one shelf: the records first, then the
    // hand-made lists, then the islands as one more list (2026-11-27).
    val islands = islandFace(deck, c)
    if (listTiles(deck, c) >= 3) {
        block("discover-lists") {
            Section(stringResource(R.string.discover_lists)) {
                Shelf {
                    items(deck.records, key = { "record-" + it.kind.name }) { r ->
                        Tile(r.tree, recordLabel(r), Modifier.width(TILE_WIDTH)) {
                            TreeSource.tapped("records")
                            when (r.kind) {
                                Record.Kind.OLDEST -> open(DiscoverPage.Index(IndexKind.OLDEST))
                                else -> r.collection?.let { open(DiscoverPage.Collection(it)) }
                            }
                        }
                    }
                    items(deck.lists, key = { it.collection.slug }) { l ->
                        Tile(l.face, l.collection.title, Modifier.width(TILE_WIDTH)) { TreeSource.tapped("lists"); open(DiscoverPage.Collection(l.collection.slug)) }
                    }
                    if (islands != null) {
                        item(key = "islands") {
                            Tile(islands, stringResource(R.string.discover_islands), Modifier.width(TILE_WIDTH)) {
                                TreeSource.tapped("islands")
                                open(DiscoverPage.Index(IndexKind.ISLANDS))
                            }
                        }
                    }
                }
            }
        }
    }

    // Full or empty, after the finding rows (2026-10-13; kept full 2026-11-27).
    block("discover-want") {
        val mine = want.mapNotNull { c.tree(it) }.sortedBy { Geo.km(origin.lat, origin.lng, it.lat, it.lng) }
        if (mine.isNotEmpty()) WantToVisitFull(mine, ::tag, act) else WantToVisitEmpty(signedIn, act)
    }

    if (deck.countries.isNotEmpty()) {
        block("countries") {
            Section(stringResource(R.string.discover_countries), seeAll = { open(DiscoverPage.Index(IndexKind.COUNTRIES)) }) {
                Shelf(Modifier.padding(bottom = 4.dp)) {
                    items(deck.countries.take(14), key = { it.name }) { k ->
                        PlaceCard(PlaceShown.country(k.name), treeCount(k.count), k.photo) { TreeSource.tapped("countries"); act.openPlace(SearchHit.Country(k.name)) }
                    }
                }
            }
        }
    }

    if (deck.species.isNotEmpty()) {
        block("discover-species") {
            Section(stringResource(R.string.discover_species), seeAll = { open(DiscoverPage.Index(IndexKind.SPECIES)) }) {
                SpeciesRows(deck.species) { TreeSource.tapped("species"); act.openSpecies(it) }
            }
        }
    }

    // DOWN, NOT SIDEWAYS, AND IT DOES NOT END (Hidde, 2026-10-10): a grid of
    // three, nearest first. Only the rows on screen are drawn.
    if (deck.tail.isNotEmpty()) {
        block("discover-tail") {
            ShelfHeader(
                stringResource(if (located) R.string.discover_more_near else R.string.discover_more_trees),
                seeAll = act.showMap,
            )
        }
        val rows = deck.tail.chunked(3)
        items(rows.size, key = { "tail-$it" }) { i ->
            Row(
                horizontalArrangement = Arrangement.spacedBy(6.dp),
                modifier = Modifier.padding(horizontal = 16.dp).padding(top = if (i == 0) 12.dp else 6.dp),
            ) {
                for (t in rows[i]) Tile(t, tag(t), Modifier.weight(1f).testTag("tree-card"), saveable = true) { TreeSource.mark("discover/more-near-you"); act.openTree(t) }
                repeat(3 - rows[i].size) { Spacer(Modifier.weight(1f)) }
            }
        }
    }
}

/**
 * TRENDING THIS MONTH (Home.swift trendingShelf, CONVENTIONS.md "Trending this
 * month"): a numbered list three rows deep that pages sideways a column at a
 * time, the next column peeking in at the right edge, Polarsteps' Verkennen
 * shelf. A row: a 60 rounded square photograph, the rank in the name's own
 * type, the tree's name with its place under it, and the row's menu (⋮, the
 * system's overflow sign on Android, Airbnb's line).
 */
@Composable
private fun TrendingShelf(trees: List<Tree>, onOpen: (Tree) -> Unit) {
    val columns = trees.withIndex().chunked(3)
    val state = rememberLazyListState()
    val conf = androidx.compose.ui.platform.LocalConfiguration.current
    // One column is the screen less the margin and the next column's peek. The
    // iPhone's containerRelativeFrame measures the scroll view less its 16+16
    // content margins and then takes 16+16+44 off again, so its column is the
    // screen less 108; with 76 here only ~11% of the next column showed and no
    // rank (build 45 pass 3).
    val colWidth = (conf.screenWidthDp - 16 - 16 - 16 - 16 - 44).dp
    LazyRow(
        state = state,
        contentPadding = PaddingValues(horizontal = 16.dp),
        horizontalArrangement = Arrangement.spacedBy(16.dp),
        flingBehavior = rememberSnapFlingBehavior(state, SnapPosition.Start),
        modifier = Modifier.testTag("discover-trending"),
    ) {
        items(columns.size, key = { "trend-$it" }) { c ->
            Column(verticalArrangement = Arrangement.spacedBy(12.dp), modifier = Modifier.width(colWidth)) {
                for ((i, t) in columns[c]) TrendRow(i + 1, t) { onOpen(t) }
            }
        }
    }
}

/** Trending's final shape while the server answers: three rows of photo and two lines (Home.swift). */
@Composable
private fun TrendingLoading() {
    Column(verticalArrangement = Arrangement.spacedBy(12.dp), modifier = Modifier.padding(horizontal = 16.dp).testTag("discover-trending-loading")) {
        for (i in 0 until 3) {
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp), verticalAlignment = Alignment.CenterVertically) {
                LoadingBlock(60.dp, 60.dp, corner = 12.dp, index = i)
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    LoadingBlock(170.dp, 14.dp, index = i)
                    LoadingBlock(90.dp, 12.dp, index = i)
                }
            }
        }
    }
}

/** New from visitors' final shape while the server answers: tiles, the name and the person line (Home.swift). */
@Composable
private fun VisitorsLoading() {
    Shelf(Modifier.trimBottom(VISITOR_LINE_ROOM).testTag("discover-visitors-loading")) {
        items(4) { i ->
            Column(verticalArrangement = Arrangement.spacedBy(7.dp)) {
                LoadingBlock(TILE_WIDTH, TILE_WIDTH * 4 / 3, corner = 12.dp, index = i)
                Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Box(Modifier.height(36.dp)) { LoadingBlock(96.dp, 12.dp, index = i) }
                    Box(Modifier.width(TILE_WIDTH).heightIn(min = VISITOR_LINE_HEIGHT)) {
                        Row(horizontalArrangement = Arrangement.spacedBy(5.dp), verticalAlignment = Alignment.CenterVertically) {
                            LoadingBlock(16.dp, 16.dp, index = i, circle = true)
                            LoadingBlock(64.dp, 10.dp, index = i)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun TrendRow(rank: Int, t: Tree, onOpen: () -> Unit) {
    val brand = Brand.colors
    val marks = LocalTreeMarks.current
    val context = LocalContext.current
    var menu by remember { mutableStateOf(false) }
    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(4.dp)) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(12.dp),
            modifier = Modifier.weight(1f).clickable(onClick = onOpen),
        ) {
            Box(Modifier.size(60.dp).clip(RoundedCornerShape(12.dp)).background(brand.surfaceMuted)) {
                t.photo?.let { RemoteImage(it.card, null, Modifier.fillMaxSize()) }
            }
            // THE NUMBER IN THE NAME'S OWN TYPE (Hidde, 2026-11-26: "de getallen
            // zijn belachelijk groot").
            // Equal-width digits, so every title starts on one line (the iPhone's
            // .monospacedDigit(); Hidde on build 9, 2026-11-29: "not aligned").
            Text("$rank", fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink,
                style = androidx.compose.ui.text.TextStyle(fontFeatureSettings = "tnum"))
            // One line at the usual size; at large text the name may take three
            // and the place two rather than a single cut word (Home.swift, build 45
            // walk 2: "The Totte..."). Android's large sizes start at 1.3 (the
            // iPhone's accessibility sizes start a little above its largest
            // standard one).
            val large = androidx.compose.ui.platform.LocalDensity.current.fontScale >= 1.3f
            Column(verticalArrangement = Arrangement.spacedBy(2.dp), modifier = Modifier.weight(1f)) {
                Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink,
                    maxLines = if (large) 3 else 1, overflow = TextOverflow.Ellipsis)
                Text(t.shownCity, fontSize = 15.sp, color = brand.inkSoft, maxLines = if (large) 2 else 1, overflow = TextOverflow.Ellipsis)
            }
        }
        // The iPhone's More button: 44 wide, laid out as 24 (Home.swift trendRow,
        // .padding(.trailing, -20)), so the row keeps 20 more for the name and the
        // dots hang into the gap beside the column. Was 32 wide inside the column,
        // 14 left of the iPhone's dots (android_spacing, night QA 2026-12-08).
        Box(Modifier.width(24.dp).wrapContentWidth(Alignment.Start, unbounded = true)) {
            val more = stringResource(R.string.trending_more, t.shownName)
            Box(
                contentAlignment = Alignment.Center,
                modifier = Modifier.size(width = 44.dp, height = 44.dp)
                    .clickable(role = Role.Button) { menu = true }
                    .semantics { contentDescription = more },
            ) { Icon(Sym.MoreVert, null, tint = brand.inkSoft, modifier = Modifier.size(20.dp)) }
            DropdownMenu(expanded = menu, onDismissRequest = { menu = false }, containerColor = brand.surface) {
                val saved = t.id in marks.saved
                DropdownMenuItem(
                    text = { MenuText(stringResource(if (saved) R.string.trending_remove_want else R.string.want_to_visit)) },
                    leadingIcon = { Icon(if (saved) Sym.BookmarkFill else Sym.Bookmark, null, tint = brand.ink) },
                    onClick = { menu = false; marks.onSave(t) },
                )
                DropdownMenuItem(
                    text = { MenuText(stringResource(R.string.share_tree)) },
                    leadingIcon = { Icon(Sym.Share, null, tint = brand.ink) },
                    onClick = {
                        menu = false
                        if (t.url.isNotEmpty()) {
                            app.ancienttrees.account.Measure.event("share_tapped", mapOf("where" to "trending"))
                            val link = "https://ancienttrees.app" + t.url + (if ('?' in t.url) "&" else "?") +
                                "utm_source=share&utm_medium=app&utm_campaign=trending"
                            val send = Intent(Intent.ACTION_SEND).apply {
                                type = "text/plain"
                                putExtra(Intent.EXTRA_SUBJECT, t.shownName)
                                putExtra(Intent.EXTRA_TEXT, link)
                            }
                            context.startActivity(Intent.createChooser(send, null))
                        }
                    },
                )
            }
        }
    }
}

/** One block of the page, 30 below the one before (Home.swift's VStack spacing). */
private fun LazyListScope.block(key: String, first: Boolean = false, content: @Composable () -> Unit) {
    item(key = key) {
        Column {
            if (!first) Spacer(Modifier.height(30.dp))
            content()
        }
    }
}

/** The tag on a tree tile: its city, and the distance within a day trip (Hidde, 2026-10-10). */
private fun tagFor(t: Tree, origin: Here, located: Boolean): String {
    if (!located) return t.shownCity
    val d = Geo.km(origin.lat, origin.lng, t.lat, t.lng)
    if (d > 30) return t.shownCity
    // A no-break space before the dot, so a line that must wrap breaks after it and
    // the dot stays with the place, as on the iPhone (build 45 pass 3: the second
    // line began "· 8.8 km"). The distance itself never splits from its unit.
    return "${t.shownCity} · " + Units.label(d).replace(' ', ' ')
}

@Composable
private fun recordLabel(r: Record): String = when (r.kind) {
    Record.Kind.OLDEST -> r.label?.let { stringResource(R.string.discover_oldest_age, it) } ?: stringResource(R.string.discover_oldest)
    Record.Kind.THICKEST -> r.label?.let { stringResource(R.string.discover_thickest_m, it) } ?: stringResource(R.string.discover_thickest)
    Record.Kind.TALLEST -> stringResource(R.string.discover_tallest)
}

/** Takes [room] back off the bottom of a view without moving it (SwiftUI's negative padding). */
private fun Modifier.trimBottom(room: Dp): Modifier = layout { measurable, constraints ->
    val p = measurable.measure(constraints)
    val cut = room.roundToPx()
    layout(p.width, (p.height - cut).coerceAtLeast(0)) { p.place(0, 0) }
}

// MARK: - pieces

/** Home.swift section(): a ShelfHeader and its content, 12 apart. */
@Composable
private fun Section(title: String, seeAll: (() -> Unit)? = null, content: @Composable () -> Unit) {
    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
        ShelfHeader(title, seeAll)
        content()
    }
}

/**
 * Style.swift ShelfHeader: the title and See all on one line, on one baseline
 * (HStack(alignment: .firstTextBaseline)). Centred, the title sat 3 lower than
 * on the iPhone under every shelf with a See all (android_spacing.py).
 */
@Composable
fun ShelfHeader(title: String, seeAll: (() -> Unit)? = null) {
    val brand = Brand.colors
    Row(
        modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp),
    ) {
        Text(
            title,
            fontFamily = BrandFace,
            fontWeight = FontWeight.Bold,
            fontSize = 21.sp,
            color = brand.ink,
            modifier = Modifier.weight(1f).alignByBaseline().semantics { heading() },
        )
        if (seeAll != null) {
            // Style.swift: the words, HStack's 5 and a .caption2 chevron about 5.3 wide
            // ending on the margin (the words stood 7 further in here, 2026-11-12).
            Row(
                horizontalArrangement = Arrangement.spacedBy(5.dp),
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .alignByBaseline()
                    // No 44 tall row (Style.swift ShelfHeader, Hidde 2026-11-26: the gap
                    // under a shelf's title differed by 11 with and without See all);
                    // Compose widens a small clickable's touch area to 48 by itself.
                    .padding(start = 8.dp)
                    .clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, onClick = seeAll),
            ) {
                Text(stringResource(R.string.see_all), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
                Box(Modifier.width(6.dp), contentAlignment = Alignment.Center) {
                    Icon(Sym.ChevronRight, null, tint = brand.moss, modifier = Modifier.requiredSize(14.dp))
                }
            }
        }
    }
}

/** EVERY SECTION SLIDES (Hidde, 2026-10-10): one shelf, one gap, one snap, the next card peeking. */
@Composable
private fun Shelf(modifier: Modifier = Modifier, spacing: Dp = 12.dp, content: LazyListScope.() -> Unit) {
    val state = rememberLazyListState()
    LazyRow(
        state = state,
        // .viewAligned: a card's leading edge comes to rest on the 16 margin (Home.swift:516).
        flingBehavior = rememberSnapFlingBehavior(state, androidx.compose.foundation.gestures.snapping.SnapPosition.Start),
        contentPadding = PaddingValues(horizontal = 16.dp),
        horizontalArrangement = Arrangement.spacedBy(spacing),
        verticalAlignment = Alignment.Top,
        modifier = modifier.fillMaxWidth(),
        content = content,
    )
}

@Composable
private fun TileShelf(trees: List<Tree>, tag: (Tree) -> String, onOpen: (Tree) -> Unit, ghosts: Int = 0) {
    val brand = Brand.colors
    Shelf {
        items(trees, key = { it.id }) { t ->
            Tile(t, tag(t), Modifier.width(TILE_WIDTH).testTag("tree-card"), saveable = true) { onOpen(t) }
        }
        // Grey bookmark tiles finishing a short row, not tappable (Hidde, 2026-10-12, 2026-10-13).
        items(ghosts) {
            Box(
                Modifier.size(TILE_WIDTH, TILE_WIDTH * 4 / 3).clip(TILE_SHAPE).background(brand.surfaceMuted),
                contentAlignment = Alignment.Center,
            ) { GhostMark() }
        }
    }
}

@Composable
private fun GhostMark() {
    Icon(Sym.Bookmark, null, tint = Brand.colors.inkSoft.copy(alpha = 0.45f), modifier = Modifier.size(26.dp))
}

/** CollectedTile.swift (.ours): a photograph in a 3:4 tile and its tag, nothing else. */
@Composable
private fun Tile(tree: Tree, tag: String, modifier: Modifier = Modifier, shot: app.ancienttrees.feed.Photo? = null, saveable: Boolean = false, onOpen: () -> Unit) {
    val brand = Brand.colors
    Box(
        modifier
            .aspectRatio(3f / 4f)
            .clip(TILE_SHAPE)
            .background(brand.surfaceMuted)
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, onClick = onOpen),
    ) {
        val p = shot ?: tree.photo
        if (p != null) {
            RemoteImage(p.card, null, Modifier.fillMaxSize())
        } else {
            Text(
                tree.shownName,
                fontFamily = BrandFace,
                fontWeight = FontWeight.Bold,
                fontSize = 12.sp,
                color = brand.inkSoft,
                textAlign = TextAlign.Center,
                maxLines = 4,
                modifier = Modifier.align(Alignment.Center).padding(8.dp),
            )
        }
        if (tag.isNotEmpty()) TagPill(tag, Modifier.align(Alignment.BottomStart).padding(6.dp))
        // The card save on a tile that is a tree (Hidde, 2026-11-20, Airbnb's
        // line: a heart on every listing card, never on a place, list or
        // person; Home.swift's overlay, SaveHeart .onPhoto padded 6).
        if (saveable) Box(Modifier.align(Alignment.TopEnd).padding(6.dp)) { SaveMark(tree, onPhoto = true) }
    }
}

/** THE tag (Hidde, 2026-10-10: white background, green letters). */
@Composable
fun TagPill(text: String, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    // A tag on a photograph grows only so far (2026-12-01, the large-text walk:
    // at the largest text a one-word place broke mid-word, "Powellto / wn"): up to
    // 1.3 times, like the tab bar, so the tag stays a tag on its photo.
    val scale = androidx.compose.ui.platform.LocalDensity.current.fontScale
    val k = minOf(scale, 1.3f) / scale
    Text(
        text,
        fontSize = (10f * k).sp,
        fontWeight = FontWeight.SemiBold,
        color = brand.moss,
        // Three lines, so a long place keeps its distance whole: at two,
        // "Santiago de / Compostela · 1…" read as one km (2026-12-14).
        maxLines = 3,
        overflow = TextOverflow.Ellipsis,
        lineHeight = (12f * k).sp,
        modifier = modifier.background(brand.surface, RoundedCornerShape(8.dp)).padding(horizontal = 6.dp, vertical = 3.dp),
    )
}


/** A place: wide, because a place is a landscape (Airbnb's destination row). */
@Composable
private fun PlaceCard(name: String, sub: String, cover: Tree?, onOpen: () -> Unit) {
    Box(
        Modifier
            .size(172.dp, 120.dp)
            .clip(RoundedCornerShape(14.dp))
            .background(leafTile())
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, onClick = onOpen),
    ) {
        val url = cover?.photo?.card
        if (url != null) {
            // Over the leaf tile, its placeholder (Home.swift:981).
            RemoteImage(url, null, Modifier.fillMaxSize(), placeholder = false)
        } else {
            SpeciesMark(cover?.species ?: "Pedunculate Oak", Color.White.copy(alpha = 0.85f), Modifier.size(46.dp).align(Alignment.Center))
        }
        Box(Modifier.fillMaxSize().background(Brush.verticalGradient(0.5f to Color.Transparent, 1f to Color.Black.copy(alpha = 0.55f))))
        Column(Modifier.align(Alignment.BottomStart).padding(10.dp), verticalArrangement = Arrangement.spacedBy(1.dp)) {
            Text(name, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = Color.White, maxLines = 1, overflow = TextOverflow.Ellipsis)
            Text(sub, fontSize = 11.sp, color = Color.White.copy(alpha = 0.85f))
        }
    }
}


/**
 * Who sent it: a small avatar and the name. A public profile's name shows to
 * everyone; a tap opens the profile, signed out it asks for a sign-in first
 * (Hidde, 2026-11-06). No public profile: "A visitor", not a link. Apple's 44
 * points to tap on a 16 point line, the room hanging below (VISITOR_LINE_ROOM).
 */
@Composable
internal fun VisitorLine(r: NewFromVisitors.Row, width: Dp, openVisitor: (NewFromVisitors.Row) -> Unit) {
    val brand = Brand.colors
    val real = r.authorName
    val name = real ?: stringResource(R.string.discover_a_visitor)
    var m: Modifier = Modifier.heightIn(min = VISITOR_LINE_HEIGHT)
    if (real != null) {
        m = m.clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current) {
            openVisitor(r)
        }.testTag("visitor-name")
    }
    // The heart at the line's end, beside the name and never inside its tap
    // (VisitorPhotos.swift VisitorLine, 2026-11-20).
    Row(Modifier.width(width), verticalAlignment = Alignment.Top) {
    Box(m.then(Modifier.weight(1f)), contentAlignment = Alignment.TopStart) {
        Row(horizontalArrangement = Arrangement.spacedBy(5.dp), verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.size(16.dp).clip(CircleShape).background(brand.moss.copy(alpha = 0.15f)), contentAlignment = Alignment.Center) {
                val a = r.authorAvatar
                if (a != null) {
                    RemoteImage(a, null, Modifier.fillMaxSize())
                } else {
                    Text(name.take(1), fontSize = 9.sp, fontWeight = FontWeight.Bold, color = brand.moss)
                }
            }
            Text(name, fontSize = 12.sp, fontWeight = FontWeight.Medium, color = brand.inkSoft, maxLines = 1, overflow = TextOverflow.Ellipsis,
                modifier = Modifier.weight(1f, fill = false))
            // When it was sent (VisitorPhotos.swift, Hidde 2026-11-20): never
            // squeezed, so a long name gives way to it.
            SentAgo.short(r.publishedAt)?.let { when_ ->
                Text("· $when_", fontSize = 12.sp, color = brand.inkSoft.copy(alpha = 0.75f), maxLines = 1, softWrap = false)
            }
        }
    }
    // 44 to tap, centred on the 16-point name line above it (as the iPhone's
    // frame(height: 16) lets its 44-point button hang over).
    Box(Modifier.offset(y = (-14).dp)) { PhotoHeart(r.sightingId.lowercase()) }
    }
}

/** The tree's name under a visitor's photograph, two lines at most (VisitorPhotos.swift VisitorTitle; Hidde, 2026-11-20: "A, met boomnaam"). */
@Composable
internal fun VisitorTitle(name: String, width: Dp, modifier: Modifier = Modifier) {
    Text(
        name,
        fontSize = 14.sp,
        fontWeight = FontWeight.Bold,
        color = Brand.colors.ink,
        maxLines = 2,
        overflow = TextOverflow.Ellipsis,
        lineHeight = 18.sp,
        modifier = modifier.width(width),
    )
}

/** A visitor's face in a byline (VisitorPhotos.swift VisitorFace): picture, else the initial on moss, 16 round. */
@Composable
internal fun VisitorFace(name: String, avatar: String?, size: Int = 16) {
    val brand = Brand.colors
    Box(Modifier.size(size.dp).clip(CircleShape).background(brand.moss.copy(alpha = 0.15f)), contentAlignment = Alignment.Center) {
        if (avatar != null) RemoteImage(avatar, null, Modifier.fillMaxSize())
        else Text(name.take(1), fontSize = (size * 0.56f).sp, fontWeight = FontWeight.Bold, color = brand.moss)
    }
}

/** The sheet's grey pill (Style.swift BrandButtonStyle(prominent: false)): 48 tall, full width. */
@Composable
internal fun SecondaryButton(text: String, icon: ImageVector?, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        horizontalArrangement = Arrangement.Center,
        verticalAlignment = Alignment.CenterVertically,
        modifier = modifier
            .fillMaxWidth()
            .height(48.dp)
            .clip(CircleShape)
            .background(brand.creamDark)
            .clickable(onClick = onClick),
    ) {
        if (icon != null) {
            Icon(icon, null, tint = brand.ink, modifier = Modifier.size(18.dp))
            Spacer(Modifier.width(8.dp))
        }
        Text(text, fontSize = 16.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
    }
}

/** WANT TO VISIT, with trees: read live from your account (Netflix's My List). */
@Composable
private fun WantToVisitFull(mine: List<Tree>, tag: (Tree) -> String, act: DiscoverActions) {
    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
        ShelfHeader(stringResource(R.string.want_to_visit), seeAll = act.openWantToVisit)
        TileShelf(mine.take(3), tag, { TreeSource.mark("discover/want"); act.openTree(it) }, ghosts = maxOf(0, 3 - mine.size))
        // A SHORT LIST STILL INVITES MORE (Hidde, 2026-10-12).
        if (mine.size < 3) {
            SecondaryButton(stringResource(R.string.discover_find_near), Sym.Map, Modifier.padding(horizontal = 16.dp), act.showMap)
        }
    }
}

/** WANT TO VISIT, empty: the row's own shape, and signed out the ask for the account (Hidde, 2026-10-12). */
@Composable
private fun WantToVisitEmpty(signedIn: Boolean, act: DiscoverActions) {
    val brand = Brand.colors
    Column(verticalArrangement = Arrangement.spacedBy(12.dp), modifier = Modifier.testTag("discover-favourites-empty")) {
        ShelfHeader(stringResource(R.string.want_to_visit))
        Shelf {
            items(3) { i ->
                Box(
                    Modifier.size(TILE_WIDTH, TILE_WIDTH * 4 / 3).clip(TILE_SHAPE).background(brand.surfaceMuted),
                    contentAlignment = Alignment.Center,
                ) { if (i == 0) GhostMark() }
            }
        }
        if (signedIn) {
            SecondaryButton(stringResource(R.string.discover_find_near), Sym.Map, Modifier.padding(horizontal = 16.dp), act.showMap)
        } else {
            Text(
                stringResource(R.string.discover_want_signin),
                fontSize = 15.sp,
                color = brand.inkSoft,
                modifier = Modifier.padding(horizontal = 16.dp),
            )
            SecondaryButton(
                stringResource(R.string.sign_in),
                null,
                Modifier.padding(horizontal = 16.dp).testTag("discover-want-signin"),
            ) { act.signIn(null) }
        }
    }
}

/** THREE ROWS OF SPECIES THAT SCROLL TOGETHER (Hidde, 2026-10-10), dealt across the rows in turn. */
@Composable
private fun SpeciesRows(species: List<SpeciesCard>, onOpen: (String) -> Unit) {
    val rows = (0 until 3).map { r -> species.filterIndexed { i, _ -> i % 3 == r } }
    Column(
        verticalArrangement = Arrangement.spacedBy(8.dp),
        modifier = Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp),
    ) {
        for (row in rows) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                for (sp in row) SpeciesPill(sp) { onOpen(sp.name) }
            }
        }
    }
}

@Composable
private fun SpeciesPill(sp: SpeciesCard, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier
            .height(44.dp)
            .background(brand.surface, CircleShape)
            .border(1.dp, brand.hairline, CircleShape)
            .clip(CircleShape)
            .clickable(onClick = onClick)
            .padding(start = 5.dp, end = 12.dp),
    ) {
        Box(Modifier.size(34.dp).clip(CircleShape).background(brand.surfaceMuted)) {
            sp.photo?.photo?.card?.let { RemoteImage(it, null, Modifier.fillMaxSize()) }
        }
        Text(SpeciesShown.name(sp.name), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = brand.ink, maxLines = 1)
        Text("${sp.count}", fontSize = 13.sp, color = brand.inkSoft, style = TextStyle(fontFeatureSettings = "tnum"))
    }
}

/** THE MAP IS NOT FINISHED (Hidde, 2026-08-29), under New from visitors since 2026-12-22. */
@Composable
private fun GrowingCard(addTree: () -> Unit) {
    val brand = Brand.colors
    Column(
        verticalArrangement = Arrangement.spacedBy(10.dp),
        modifier = Modifier
            .padding(horizontal = 16.dp)
            .fillMaxWidth()
            .clip(RoundedCornerShape(12.dp))
            .background(brand.surface)
            .border(1.dp, brand.hairline, RoundedCornerShape(12.dp))
            .padding(16.dp),
    ) {
        Text(stringResource(R.string.discover_growing_title), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 19.sp, color = brand.ink)
        Text(stringResource(R.string.discover_growing_body), fontSize = 15.sp, color = brand.inkSoft)
        SecondaryButton(stringResource(R.string.discover_add_tree), Sym.PhotoCameraFill, onClick = addTree)
    }
}

/**
 * The open seat (AmbassadorBadge.swift AmbassadorWantedRow, look .row): the
 * whole row is the control (Hidde, 2026-10-04), a plain button on a scrolling
 * page (2026-11-08). Signed out it asks for the account first, then the
 * explainer; nothing is sent until Apply.
 */
@Composable
private fun AmbassadorWantedRow(
    place: String,
    signedIn: Boolean,
    email: String?,
    token: suspend () -> String?,
    act: DiscoverActions,
    myPlaces: List<String>,
    modifier: Modifier = Modifier,
) {
    // You look after this place already, so the ask is not yours (AmbassadorBadge.swift isMine).
    if (myPlaces.any { it.equals(place, ignoreCase = true) }) return
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    var asked by remember { mutableStateOf(false) }
    var sending by remember { mutableStateOf(false) }
    var confirming by remember { mutableStateOf(false) }
    var sent by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    LaunchedEffect(signedIn) { asked = AmbassadorAsk.asked(place, token()) }
    fun tap() {
        if (!signedIn) act.signIn { confirming = true } else confirming = true
    }
    Row(
        horizontalArrangement = Arrangement.spacedBy(10.dp),
        verticalAlignment = Alignment.CenterVertically,
        modifier = modifier
            .fillMaxWidth()
            .heightIn(min = 44.dp)
            .clickable(enabled = !(asked || sending), onClick = ::tap)
            .testTag("ambassador-wanted"),
    ) {
        Box(Modifier.size(32.dp), contentAlignment = Alignment.Center) {
            val moss = brand.moss
            Canvas(Modifier.fillMaxSize()) {
                val w = 1.5.dp.toPx()
                drawCircle(
                    moss,
                    radius = size.minDimension / 2 - w / 2,
                    style = Stroke(w, pathEffect = PathEffect.dashPathEffect(floatArrayOf(3.dp.toPx(), 3.dp.toPx()))),
                )
            }
            Icon(Sym.Verified, null, tint = moss, modifier = Modifier.size(16.dp))
        }
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(1.dp)) {
            Text(stringResource(R.string.discover_ambassador_wanted, PlaceShown.name(place)), fontSize = 14.sp, fontWeight = FontWeight.Bold, color = brand.ink)
            if (asked) Text(stringResource(R.string.discover_request_sent), fontSize = 12.sp, color = brand.inkSoft)
        }
    }
    if (confirming) {
        val close = { confirming = false; sent = false }
        // ONE SHEET WITH TWO STEPS (AmbassadorBadge.swift AmbassadorApplySheet on
        // Kit/BrandSheet.swift): the explainer and its one button, then the receipt.
        if (sent) {
            BrandSheet(
                title = stringResource(R.string.discover_amb_sent_title),
                icon = Sym.Check,
                message = stringResource(R.string.discover_amb_sent_body) +
                    (email?.let { stringResource(R.string.discover_amb_write_to, it) } ?: ""),
                onDismiss = close,
                buttons = listOf(SheetButton(stringResource(R.string.discover_done), SheetKind.PRIMARY, action = close)),
            )
        } else {
            BrandSheet(
                title = stringResource(R.string.discover_amb_title, PlaceShown.name(place)),
                icon = Sym.Verified,
                message = stringResource(R.string.discover_amb_message),
                points = listOf(
                    stringResource(R.string.discover_amb_p1),
                    stringResource(R.string.discover_amb_p2),
                    stringResource(R.string.discover_amb_p3),
                ),
                onDismiss = close,
                buttons = listOf(
                    SheetButton(stringResource(if (sending) R.string.discover_sending else R.string.discover_apply), SheetKind.PRIMARY) {
                        if (sending) return@SheetButton
                        sending = true
                        scope.launch {
                            // A request needs a LIVE session: no token opens the sign-in first.
                            val t = token()
                            if (t == null) {
                                sending = false
                                confirming = false
                                act.signIn { confirming = true }
                                return@launch
                            }
                            val ok = AmbassadorAsk.request(place, t)
                            sending = false
                            if (ok) {
                                asked = true
                                sent = true
                            } else {
                                confirming = false
                                failed = true
                            }
                        }
                    },
                    SheetButton(stringResource(R.string.discover_not_now), SheetKind.QUIET, action = close),
                ),
            )
        }
    }
    if (failed) {
        // News is the iPhone's snackbar; one line on the one sheet until Android has a shared one.
        BrandSheet(
            title = stringResource(R.string.discover_amb_failed),
            onDismiss = { failed = false },
            buttons = listOf(SheetButton(stringResource(R.string.discover_done), SheetKind.PRIMARY) { failed = false }),
        )
    }
}

// MARK: - the pages behind the shelves

/** A pushed page's top bar: Settings.kt's PushedBar, the one iOS 26 inline bar (54). */
@Composable
private fun PageBar(title: String, onBack: () -> Unit) = PushedBar(title, onBack)

/** A Discover page on the stack (Pages.kt): a list, or a See all. */
@Composable
fun DiscoverPageScreen(p: DiscoverPage, catalogue: Catalogue, act: DiscoverActions, onBack: () -> Unit) {
    when (p) {
        is DiscoverPage.Collection -> catalogue.collections.firstOrNull { it.slug == p.slug }?.let { c ->
            CollectionPage(c, catalogue, onBack = onBack, onOpen = act.openTree)
        } ?: Box(Modifier.fillMaxSize().background(Brand.colors.ground))
        is DiscoverPage.Index -> IndexPage(p.kind, catalogue, act, onBack = onBack)
        DiscoverPage.Visitors -> VisitorPhotosPage(catalogue, act, onBack = onBack)
        DiscoverPage.Activity -> ActivityPage(catalogue, act, onBack = onBack)
    }
}

/** Home.swift CollectionView: the list's intro, then its trees. */
@Composable
private fun CollectionPage(c: TreeCollection, catalogue: Catalogue, onBack: () -> Unit, onOpen: (Tree) -> Unit) {
    val brand = Brand.colors
    Column(Modifier.fillMaxSize().background(brand.ground)) {
        PageBar(c.title, onBack)
        LazyColumn(
            verticalArrangement = Arrangement.spacedBy(14.dp),
            contentPadding = PaddingValues(top = 6.dp, bottom = 90.dp),
        ) {
            c.intro?.takeIf { it.isNotEmpty() }?.let { intro ->
                item {
                    // .callout's leading, 21 between lines (Text.kt), as the species intro.
                    Text(intro, fontSize = 16.sp, lineHeight = 21.sp, color = brand.inkSoft, modifier = Modifier.padding(horizontal = 16.dp).padding(top = 4.dp))
                }
            }
            items(catalogue.treesOf(c), key = { it.id }) { t ->
                TreeCard(t, { onOpen(t) }, Modifier.padding(horizontal = 16.dp))
            }
        }
    }
}

/** IndexPages.swift: the four See all pages, one screen with four kinds of row. */
@Composable
private fun IndexPage(kind: IndexKind, c: Catalogue, act: DiscoverActions, onBack: () -> Unit) {
    val brand = Brand.colors
    var search by remember { mutableStateOf("") }
    val searchKeyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
    fun matches(s: String) = search.isEmpty() || s.lowercase().contains(search.lowercase())
    val title = stringResource(
        when (kind) {
            IndexKind.CITIES -> R.string.discover_index_cities
            IndexKind.COUNTRIES -> R.string.discover_countries
            IndexKind.SPECIES -> R.string.discover_index_species
            IndexKind.OLDEST -> R.string.discover_index_oldest
            IndexKind.ISLANDS -> R.string.discover_islands
        },
    )
    Column(Modifier.fillMaxSize().background(brand.ground)) {
        PageBar(title, onBack)
        // .searchable(prompt: "Search"): the field under the title.
        androidx.compose.foundation.text.BasicTextField(
            value = search,
            onValueChange = { search = it },
            singleLine = true,
            textStyle = sfStyle(fontSize = 17.sp, color = brand.ink),
            cursorBrush = androidx.compose.ui.graphics.SolidColor(brand.moss),
            // .searchable's Search key puts the keyboard away (MapSearch.kt's field).
            keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(imeAction = androidx.compose.ui.text.input.ImeAction.Search),
            keyboardActions = androidx.compose.foundation.text.KeyboardActions(onSearch = { searchKeyboard?.hide() }),
            modifier = Modifier.padding(horizontal = 16.dp, vertical = 6.dp).fillMaxWidth(),
            decorationBox = { inner ->
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                    modifier = Modifier.fillMaxWidth().height(36.dp).background(brand.surfaceMuted, RoundedCornerShape(10.dp)).padding(horizontal = 8.dp),
                ) {
                    Icon(Sym.Search, null, tint = brand.inkSoft, modifier = Modifier.size(18.dp))
                    Box(Modifier.weight(1f)) {
                        if (search.isEmpty()) Text(stringResource(R.string.discover_index_search), fontSize = 17.sp, color = brand.inkSoft)
                        inner()
                    }
                    // .searchable's clear button once there is text (MapSearch.kt's),
                    // as tall as this 36 field.
                    if (search.isNotEmpty()) {
                        val clearSaid = androidx.compose.ui.res.stringResource(app.ancienttrees.R.string.pin_address_clear)
                        Box(
                            contentAlignment = Alignment.Center,
                            modifier = Modifier.size(36.dp).clickable { search = "" }
                                .semantics { contentDescription = clearSaid },
                        ) { Icon(Sym.CancelFill, null, tint = brand.inkSoft, modifier = Modifier.size(18.dp)) }
                    }
                }
            },
        )
        LazyColumn(
            verticalArrangement = Arrangement.spacedBy(10.dp),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, top = 6.dp, bottom = 80.dp),
        ) {
            when (kind) {
                IndexKind.CITIES -> {
                    val all = c.byCity.map { (slug, ts) -> Triple(slug, ts[0], ts.size) }
                        .filter { matches(it.second.city) || matches(it.second.country) || matches(it.second.shownCity) || matches(it.second.shownCountry) }
                        .sortedByDescending { it.third }
                    items(all, key = { it.first }) { (slug, t, n) ->
                        IndexRow(t.shownCity, t.shownCountry, n) { act.openPlace(SearchHit.City(slug, t.city, t.lat, t.lng)) }
                    }
                }
                IndexKind.COUNTRIES -> {
                    val all = c.byCountry.map { (name, ts) -> Triple(name, ts.size, ts.map { it.citySlug }.toSet().size) }
                        .filter { matches(it.first) || matches(PlaceShown.country(it.first)) }
                        .sortedByDescending { it.second }
                    items(all, key = { it.first }) { (name, n, places) ->
                        IndexRow(PlaceShown.country(name), pluralPlaces(places), n) { act.openPlace(SearchHit.Country(name)) }
                    }
                }
                IndexKind.SPECIES -> {
                    val all = c.bySpecies.filter { it.key.isNotEmpty() }.map { it.key to it.value.size }
                        .filter { search.isEmpty() || SpeciesSearch.hit(it.first, c.scientificName(it.first), c.otherNames[it.first].orEmpty(), search) != null }
                        .sortedByDescending { it.second }
                    items(all, key = { it.first }) { (name, n) -> SpeciesIndexRow(name, n) { act.openSpecies(name) } }
                }
                // The islands in the website's order (IndexPages.swift islands).
                IndexKind.ISLANDS -> {
                    val all = c.islands.mapNotNull { slug -> c.trees(slug).firstOrNull()?.let { Triple(slug, it, c.trees(slug).size) } }
                        .filter { matches(it.second.city) || matches(it.second.country) || matches(it.second.shownCity) || matches(it.second.shownCountry) }
                    items(all, key = { it.first }) { (slug, t, n) ->
                        IndexRow(t.shownCity, t.shownCountry, n) { act.openPlace(SearchHit.City(slug, t.city, t.lat, t.lng)) }
                    }
                }
                IndexKind.OLDEST -> {
                    val all = c.trees.filter { (it.ageMin ?: 0) > 0 && (matches(it.name) || matches(it.city) || matches(it.shownCity)) }
                        .sortedByDescending { it.ageMin ?: 0 }.take(120)
                    items(all, key = { it.id }) { t -> TreeCard(t, { act.openTree(t) }, Modifier.padding(bottom = 6.dp)) }
                }
            }
        }
    }
}

@Composable
private fun pluralPlaces(n: Int) = pluralStringResource(R.plurals.discover_places, n, n)

@Composable
private fun IndexRow(title: String, subtitle: String, count: Int, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
        modifier = Modifier
            .fillMaxWidth()
            .heightIn(min = 60.dp)
            .clip(RoundedCornerShape(12.dp))
            .background(brand.surface)
            .border(1.dp, brand.hairline, RoundedCornerShape(12.dp))
            .clickable(onClick = onClick)
            .padding(horizontal = 16.dp),
    ) {
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            Text(title, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink, maxLines = 1)
            Text(subtitle, fontSize = 12.sp, color = brand.inkSoft, maxLines = 1)
        }
        Text("$count", fontSize = 15.sp, color = brand.inkSoft)
    }
}

@Composable
private fun SpeciesIndexRow(name: String, count: Int, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
        modifier = Modifier
            .fillMaxWidth()
            .heightIn(min = 56.dp)
            .clip(RoundedCornerShape(12.dp))
            .background(brand.surface)
            .border(1.dp, brand.hairline, RoundedCornerShape(12.dp))
            .clickable(onClick = onClick)
            .padding(horizontal = 16.dp),
    ) {
        SpeciesMark(name, brand.moss, Modifier.size(30.dp))
        Text(SpeciesShown.name(name), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink, maxLines = 1, modifier = Modifier.weight(1f))
        Text("$count", fontSize = 15.sp, color = brand.inkSoft)
    }
}
