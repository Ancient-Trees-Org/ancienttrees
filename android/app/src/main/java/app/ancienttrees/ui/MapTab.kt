// The map tab, ported from ios Screens/MapTab.swift, where Hidde's rulings
// behind every choice here are written down: Google Maps' model (points, not
// lines), the sheet always there with the list or the pin you last tapped, the
// search field fixed at the top at every height, four chips that add up, the
// count small and centred under the grip, Highlights then every tree in view
// as a row (direction C), a search that shows only that place until a finger
// moves the map (Airbnb), and the cross that clears it and leaves the map.

package app.ancienttrees.ui

import app.ancienttrees.feed.PlaceShown
import app.ancienttrees.feed.shownCity
import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.layout.onSizeChanged
import androidx.compose.ui.platform.testTag
import app.ancienttrees.R
import app.ancienttrees.feed.shownName
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.feed.shownCommonName
import app.ancienttrees.feed.shownAgeShort
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.platform.LocalContext
import androidx.compose.animation.core.tween
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.layout
import androidx.compose.ui.layout.onGloballyPositioned
import androidx.compose.ui.layout.positionInRoot
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.ViewBox
import app.ancienttrees.map.PinTap
import app.ancienttrees.map.MoveRequest
import app.ancienttrees.map.PlaceLabel
import app.ancienttrees.map.TreeMapView
import java.util.Calendar
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.roundToInt

/** The four chips (Kit/MapFilters.swift); each changes only itself. */
data class MapFilters(
    val favouritesOnly: Boolean = false,
    val collectedOnly: Boolean = false,
    val species: String? = null,
    val freeOnly: Boolean = false,
) {
    val isOn: Boolean get() = favouritesOnly || collectedOnly || freeOnly || species != null

    fun keeps(t: Tree, collected: Set<String>, favourites: Set<String>): Boolean {
        // WANT TO VISIT AND COLLECTED ADD UP (Hidde, 2026-11-17): two chips of the same
        // kind mean either, as filters in one group do everywhere; with only Want to
        // visit on, a collected tree is not on the map.
        if (collectedOnly || favouritesOnly) {
            val wanted = (collectedOnly && t.id in collected) || (favouritesOnly && t.id in favourites)
            if (!wanted) return false
        }
        if (freeOnly && t.paidEntry) return false
        if (species != null && t.commonName != species) return false
        return true
    }

    /**
     * A tree only you have (MapFilters.keeps(sighting) on the iPhone): it counts as
     * collected, so Want to visit alone leaves it off; species is read off it; free
     * and photo questions have no answer on it and keep it.
     */
    fun keepsMine(s: app.ancienttrees.account.OwnSighting, favourites: Set<String>): Boolean {
        if (collectedOnly || favouritesOnly) {
            val wanted = collectedOnly || (favouritesOnly && s.asTree().id in favourites)
            if (!wanted) return false
        }
        if (species != null && s.asTree().commonName != species) return false
        return true
    }
}

/** The city or country the map was sent to: the field keeps its name until its cross. */
sealed class FocusPlace {
    data class City(val slug: String) : FocusPlace()
    data class Country(val name: String) : FocusPlace()
    data class State(val name: String) : FocusPlace()
}

/** What a search result asks of the map (MapSearch.Hit). */
sealed class SearchHit {
    data class City(val slug: String, val name: String, val lat: Double, val lng: Double) : SearchHit()
    data class Country(val name: String) : SearchHit()
    /** A US state with a page on the website (2026-12-08, MapSearch.Hit.state). */
    data class State(val name: String) : SearchHit()
    data class Species(val name: String) : SearchHit()
    data class OneTree(val tree: Tree) : SearchHit()
    /** A place on the map that is no page of ours (EmptyPlace, 2026-10-25), and how wide to look at it. */
    data class Place(val name: String, val lat: Double, val lng: Double, val span: Double = EmptyPlace.SPAN_METRES) : SearchHit()
    /** Somebody's profile, by account id (2026-11-30, MapSearch.Hit.person). */
    data class Person(val userId: String) : SearchHit()
}

private data class Listed(val tree: Tree, val km: Double)

/** The map tab's own launch arguments (MapTab.swift debug scaffolding). */
data class MapLaunch(
    val sheet: SheetHeight = SheetHeight.PEEK,
    val select: String? = null,
    val search: String? = null,
)

@Composable
fun MapTab(
    catalogue: Catalogue?,
    /** A page is pushed over the map (a tree, a species): the map's own back steps wait. */
    covered: Boolean = false,
    origin: Here,
    located: Boolean,
    granted: Boolean,
    locationRefused: Boolean,
    signedIn: Boolean,
    launch: MapLaunch,
    showDot: Boolean,
    onUseMyLocation: () -> Unit,
    /** The tree that opens by itself, once, after the location question (feed/FirstTree.kt). */
    first: app.ancienttrees.feed.FirstTree.Offer? = null,
    /** The origin is the country of the phone's clock (FirstTree.home). */
    atHome: Boolean = false,
    /** Nothing in front of the map: a first tree never opens behind a page, a sheet or another tab. */
    inFront: Boolean = true,
    onNeedsSignIn: (then: () -> Unit) -> Unit,
    onOpen: (Tree) -> Unit,
    onCollect: (Tree) -> Unit,
    onAddTree: () -> Unit,
    /** "Add a tree here" on a dropped pin: the add flow, its place map at the pin. */
    onAddTreeAt: (Double, Double) -> Unit = { _, _ -> },
    /** A second tap on Map: the card or pin goes and the map comes back to you (MapTab.swift, 2026-11-22). */
    retap: Int = 0,
    onShare: (Tree) -> Unit,
    onSearching: (Boolean) -> Unit,
    /** The stop the sheet settled on (the tab bar hides at the bar, build 42). */
    onSheetStop: (SheetHeight) -> Unit = {},
    /** A snackbar is up: it takes the Map pill's place. */
    snackShowing: Boolean = false,
    raise: Int,
    /** A place, species or tree a tree page sends here, until their own pages are ported. */
    go: Pair<Long, SearchHit>? = null,
    /** Your own trees (TreeMap.setMine) and how to fetch each one's photograph. */
    mine: List<app.ancienttrees.account.OwnSighting> = emptyList(),
    minePhoto: suspend (String) -> ByteArray? = { null },
    onMine: (String) -> Unit = {},
    /** The store your trees' photographs come from, for the Collected shelf's tiles. */
    myTrees: app.ancienttrees.account.MyTrees? = null,
    /** The page a pin's card grows into (TreeRise.kt); null pushes the page as before. */
    rise: TreeRise? = null,
) {
    val brand = Brand.colors
    val density = LocalDensity.current
    val marks = LocalTreeMarks.current
    val sheet = remember { SheetState(launch.sheet) }
    var selected by remember { mutableStateOf<Tree?>(null) }
    // That tree's card while it is the one shown: it has the distance and the one
    // sentence. Another pin, or letting go, ends it (MapTab.swift opened).
    var opened by remember { mutableStateOf<app.ancienttrees.feed.FirstTree.Offer?>(null) }
    fun openedAs(t: Tree) = opened?.takeIf { it.tree.id == t.id }
    var together by remember { mutableStateOf<app.ancienttrees.map.Together?>(null) }
    LaunchedEffect(selected?.id) { if (selected?.id != opened?.tree?.id) opened = null }
    val riseScope = rememberCoroutineScope()
    // Your own tree selects too, the same step as ours (MapTab.swift, 2026-10-20);
    // its page is a page of its own, so nothing rises under its card.
    fun ownOf(t: Tree?) = t?.let { c -> mine.firstOrNull { "mine-" + it.id == c.id } }
    // The page waits for the chosen tree; another pin or a closed card lets it go.
    LaunchedEffect(selected?.id) {
        if (rise != null && rise.tree?.id != selected?.id) { rise.reset(); rise.tree = selected.takeIf { ownOf(it) == null } }
    }
    if (rise != null && selected != null) SideEffect { if (!rise.standing && rise.top == null) rise.cardTop = sheet.topPx }
    fun openCard(t: Tree) {
        // Counted apart from a pin somebody chose.
        TreeSource.mark(if (openedAs(t) == null) "map/pin" else "map/first")
        ownOf(t)?.let { onMine(it.id); return }
        if (rise == null) { onOpen(t); return }
        rise.tree = t
        rise.cardTop = sheet.topPx
        rise.rise(riseScope)
    }
    var before by remember { mutableStateOf<SheetHeight?>(null) }
    // THE ONE DROPPED PIN (MapTab.swift dropped; DroppedPin.swift): a tree and a
    // pin are never chosen together.
    var dropped by remember { mutableStateOf<Here?>(null) }
    var beforeDrop by remember { mutableStateOf<SheetHeight?>(null) }
    fun clearDropped() {
        dropped = null
        beforeDrop?.let { sheet.height = it }
        beforeDrop = null
    }
    var region by remember { mutableStateOf<ViewBox?>(null) }
    var filters by remember { mutableStateOf(MapFilters()) }
    var focusPlace by remember { mutableStateOf<FocusPlace?>(null) }
    /** The town a search flew to, for the empty card's title (MapTab.flownPlace). */
    var flownPlace by remember { mutableStateOf<SearchHit.Place?>(null) }
    var moveTo by remember { mutableStateOf<MoveRequest?>(null) }
    var recentre by remember { mutableIntStateOf(0) }
    // Going back to yourself ends a search too (RecentreButton onCentre; Hidde, 2026-12-23).
    LaunchedEffect(recentre) { if (recentre > 0) focusPlace = null }
    var searching by remember { mutableStateOf(launch.search != null) }
    // The search index is built while the map is looked at, never at the tap (2026-12-09).
    LaunchedEffect(catalogue) { catalogue?.let { warmSearch(it) } }
    var pickingSpecies by remember { mutableStateOf(false) }
    var searchBottom by remember { mutableFloatStateOf(0f) }
    var chromeBottom by remember { mutableFloatStateOf(0f) }
    val trees = catalogue?.trees.orEmpty()
    val month = remember { Calendar.getInstance().get(Calendar.MONTH) + 1 }

    // BACK WHERE YOU WERE (Pages.kt navSaver, 2026-12-07): Android ended the app in
    // the background most often right after a pin was tapped. The chosen tree and
    // the map's view go into the saved state, and come back with the person.
    var savedSelected by androidx.compose.runtime.saveable.rememberSaveable { mutableStateOf<String?>(null) }
    var savedView by androidx.compose.runtime.saveable.rememberSaveable { mutableStateOf<List<Double>?>(null) }
    val restoring = remember { savedSelected != null || savedView != null }
    var restored by remember { mutableStateOf(!restoring) }
    LaunchedEffect(Unit) {
        if (restoring) savedView?.let { v -> MapRestore.box(v)?.let { b -> moveTo = MoveRequest(System.nanoTime(), b); region = b } }
    }
    LaunchedEffect(selected?.id, restored) { if (restored) savedSelected = selected?.id }
    LaunchedEffect(region, restored) { if (restored) region?.let { savedView = MapRestore.list(it) } }

    LaunchedEffect(searching) { onSearching(searching) }
    LaunchedEffect(raise) { if (raise > 0) sheet.height = SheetHeight.HALF }
    LaunchedEffect(catalogue) {
        val c = catalogue ?: return@LaunchedEffect
        launch.select?.let { id -> c.tree(id)?.let { selected = it } }
        if (!restored) {
            if (launch.select == null) savedSelected?.let { id -> c.tree(id)?.let { selected = it } }
            restored = true
        }
    }

    // A tapped pin (TreePlaceSheet.swift PinSelection): the card stop while a
    // tree is chosen, the height it had once it is let go; down to peek lets it go.
    LaunchedEffect(selected?.id) {
        if (selected != null) {
            if (before == null) before = sheet.height
            sheet.height = SheetHeight.CARD
        } else {
            before?.let { sheet.height = it }
            before = null
        }
    }
    LaunchedEffect(sheet.height) {
        // The sheet's stop, for the root: the tab bar steps away at the bar, and the
        // snackbar stands where the pill stands at full (Navigator.mapTakesScreen).
        // A tree card dragged down closes back to the list with the tab bar
        // (PinSelection on the iPhone, Hidde 2026-11-26: "dan gaat het hele menu
        // weg"): the bar stop, where the tab bar steps away, is the list's own.
        if (sheet.height == SheetHeight.BAR && selected != null) {
            before = null
            selected = null
            sheet.height = SheetHeight.PEEK
            return@LaunchedEffect
        }
        onSheetStop(sheet.height)
        if (sheet.height == SheetHeight.PEEK && selected != null) {
            before = null
            selected = null
        }
    }
    // A FILTER THAT HIDES THE CHOSEN TREE CLOSES ITS CARD (iOS walk 2026-11-25:
    // Want to visit took the pin away and left the card of a tree that was not
    // saved). Google Maps and Airbnb drop a card whose result a filter removes;
    // the same question the pins answer (MapFilters.keeps).
    LaunchedEffect(filters) {
        val t = selected ?: return@LaunchedEffect
        if (ownOf(t)?.let { !filters.keepsMine(it, marks.saved) } ?: !filters.keeps(t, marks.collected, marks.saved)) selected = null
    }
    // Never while a page covers the map: there back closed the hidden card or cleared
    // the searched place, and the page stayed (the user walk, 2026-11-17).
    BackHandler(enabled = !covered && selected != null) { selected = null }
    LaunchedEffect(retap) {
        if (retap > 0) {
            selected = null
            if (dropped != null) clearDropped()
            // As the locate arrow does, refused included (MapTab.swift; 2027-01-01).
            if (granted) recentre++ else onUseMyLocation()
        }
    }
    // Back takes the pin away, as on Google Maps for Android.
    BackHandler(enabled = !covered && dropped != null && selected == null) { clearDropped() }
    LaunchedEffect(selected?.id) { if (selected != null && dropped != null) { dropped = null; beforeDrop = null } }
    LaunchedEffect(sheet.height) {
        if ((sheet.height == SheetHeight.PEEK || sheet.height == SheetHeight.BAR) && dropped != null) { dropped = null; beforeDrop = null }
    }
    // BACK FROM A SEARCHED PLACE RETURNS TO THE MAP, as the field's cross does
    // (visual review 2026-11-11, flow 163: it left the app). Below a chosen tree.
    BackHandler(enabled = !covered && focusPlace != null && selected == null) { focusPlace = null }

    val focus = region?.let { Here((it.south + it.north) / 2, (it.west + it.east) / 2) } ?: origin
    val box = region ?: ViewBox(origin.lat - 0.05, origin.lng - 0.08, origin.lat + 0.05, origin.lng + 0.08)
    val placeTrees = remember(catalogue, focusPlace) {
        when (val p = focusPlace) {
            is FocusPlace.City -> catalogue?.trees(p.slug).orEmpty()
            is FocusPlace.Country -> catalogue?.treesInCountry(p.name).orEmpty()
            is FocusPlace.State -> catalogue?.treesInState(p.name).orEmpty()
            null -> emptyList()
        }
    }
    val placeTitle = when (val p = focusPlace) {
        is FocusPlace.City -> placeTrees.firstOrNull()?.city ?: p.slug
        is FocusPlace.Country -> p.name
        is FocusPlace.State -> p.name
        null -> ""
    }
    // THE PLACE'S NAME ON THE MAP while the search holds (MapTab.swift
    // placeLabelSpot; Hidde, 2026-12-17, "Ja, bouw het"): the country's mainland
    // box when it has one, else the middle 96 percent of the place's trees.
    // The name in the phone's language, for every line that prints it; the English one
    // stays with what is sent (PlaceBox) and with the map's own label (MapTab.swift).
    val placeShown = when (focusPlace) {
        is FocusPlace.City -> PlaceShown.name(placeTitle)
        is FocusPlace.Country -> PlaceShown.country(placeTitle)
        else -> placeTitle
    }
    val placeLabel = remember(focusPlace, placeTrees, placeTitle, placeShown) {
        val p = focusPlace ?: return@remember null
        if (placeTitle.isEmpty()) return@remember null
        val box = (p as? FocusPlace.Country)?.let { catalogue?.focus(it.name) }
        val own = when (p) {
            is FocusPlace.Country -> PlaceLabel.COUNTRY
            is FocusPlace.State -> PlaceLabel.STATE
            is FocusPlace.City -> PlaceLabel.CITY
        }
        if (box != null) return@remember PlaceLabel(placeTitle, placeShown, Here((box.south + box.north) / 2, (box.west + box.east) / 2), own)
        if (placeTrees.isEmpty()) return@remember null
        val lats = placeTrees.map { it.lat }.sorted()
        val lngs = placeTrees.map { it.lng }.sorted()
        val lo = ((placeTrees.size - 1) * 0.02).toInt()
        val hi = kotlin.math.ceil((placeTrees.size - 1) * 0.98).toInt()
        PlaceLabel(placeTitle, placeShown, Here((lats[lo] + lats[hi]) / 2, (lngs[lo] + lngs[hi]) / 2), own, overOneTree = placeTrees.size == 1)
    }
    val filtered = remember(trees, filters, marks.collected, marks.saved) {
        if (!filters.isOn) trees else trees.filter { filters.keeps(it, marks.collected, marks.saved) }
    }
    // WHILE A SEARCH HOLDS, ONLY THAT PLACE'S PINS (Hidde, 2026-11-06).
    val mapTrees = remember(filtered, placeTrees, focusPlace) {
        if (focusPlace == null) filtered else placeTrees.map { it.id }.toSet().let { ids -> filtered.filter { it.id in ids } }
    }
    val source = if (focusPlace == null) trees else placeTrees
    val inReach = remember(source, region, focus, filters, marks.collected, marks.saved) {
        treesInReach(source, region, focus, filters, marks.collected, marks.saved)
    }
    val listed = remember(source, box, focus, filters, marks.collected, marks.saved) {
        val near = source
            .filter { box.contains(it.lat, it.lng) && filters.keeps(it, marks.collected, marks.saved) }
            .map { Listed(it, Geo.km(focus.lat, focus.lng, it.lat, it.lng)) }
            .sortedBy { it.km }
            .take(if (focusPlace == null) 60 else 200)
        leadWithAPhotograph(near)
    }
    // THE TREE YOU ARE STANDING IN FRONT OF, measured from the phone, never the
    // camera, and only with a real fix (MapTab.arrival).
    val arrived = remember(trees, origin, located, selected) {
        if (!located || selected != null) null
        else trees.filter { kotlin.math.abs(it.lat - origin.lat) <= 0.12 / 111.0 * 2 }
            .map { it to Geo.km(origin.lat, origin.lng, it.lat, it.lng) }
            .filter { it.second <= 0.12 }
            .minByOrNull { it.second }?.first
    }
    val nothingInView = inReach == 0 && arrived == null && selected == null && !filters.isOn
    // THE MAP IS STILL ON ITS WAY: the list goes by the box asked for, and the screen shows more
    // than that box, so two trees beside Santa Rosa were "No trees mapped yet" until it landed
    // (2026-12-29). Until the map says where it stands, nothing is called empty.
    val onTheWay = EmptyPlace.onTheWay(asked = moveTo?.box, region = region)
    // The town's name while the map still looks at the town a search flew to.
    val placeInView = flownPlace?.let { p -> if (Geo.km(focus.lat, focus.lng, p.lat, p.lng) < 15) p.name else null }

    fun fly(lat: Double, lng: Double, metres: Double) {
        val dLat = metres / 2 / 111_320.0
        val dLng = metres / 2 / (111_320.0 * cos(lat * PI / 180)).coerceAtLeast(1.0)
        val b = ViewBox(lat - dLat, lng - dLng, lat + dLat, lng + dLng)
        moveTo = MoveRequest(System.nanoTime(), b)
        region = b
    }

    val searchWho = LocalSearchAccount.current
    // What a search result does to the map: one function (MapTab.take).
    fun take(hit: SearchHit) {
        // Somebody's profile is pushed over the map and leaves the map as it was.
        if (hit is SearchHit.Person) { searchWho.openPerson(hit.userId); return }
        focusPlace = when (hit) {
            is SearchHit.City -> FocusPlace.City(hit.slug)
            is SearchHit.Country -> FocusPlace.Country(hit.name)
            is SearchHit.State -> FocusPlace.State(hit.name)
            else -> null
        }
        // A PLACE OPENS THE LIST HALFWAY, ALWAYS (MapTab.swift; Hidde, 2026-12-23): under a list
        // pulled to the top the map moved unseen.
        if (hit is SearchHit.City || hit is SearchHit.Country || hit is SearchHit.State || hit is SearchHit.Place) sheet.height = SheetHeight.HALF
        flownPlace = hit as? SearchHit.Place
        selected = null
        val c = catalogue ?: return
        when (hit) {
            is SearchHit.City -> {
                val ts = c.trees(hit.slug)
                if (ts.isNotEmpty()) {
                    val minLat = ts.minOf { it.lat }
                    val maxLat = ts.maxOf { it.lat }
                    val minLng = ts.minOf { it.lng }
                    val maxLng = ts.maxOf { it.lng }
                    val cLat = (minLat + maxLat) / 2
                    val latM = (maxLat - minLat) * 111_320
                    val lngM = (maxLng - minLng) * 111_320 * cos(cLat * PI / 180)
                    fly(cLat, (minLng + maxLng) / 2, maxOf(1_500.0, minOf(maxOf(latM, lngM) * 1.35, 60_000.0)))
                } else {
                    fly(hit.lat, hit.lng, 6000.0)
                }
            }
            is SearchHit.Country -> {
                val ts = c.treesInCountry(hit.name)
                if (ts.isNotEmpty()) {
                    val f = c.focus(hit.name)
                    val (s, n, w, e) = if (f != null) {
                        listOf(f.south, f.north, f.west, f.east)
                    } else {
                        // The middle 96 percent, so one island cannot pull the frame to sea.
                        val lats = ts.map { it.lat }.sorted()
                        val lngs = ts.map { it.lng }.sorted()
                        val lo = ((ts.size - 1) * 0.02).toInt()
                        val hi = ((ts.size - 1) * 0.98).toInt()
                        listOf(lats[lo], lats[hi], lngs[lo], lngs[hi])
                    }
                    val cLat = (s + n) / 2
                    val latM = (n - s) * 111_320
                    val lngM = (e - w) * 111_320 * cos(cLat * PI / 180)
                    fly(cLat, (w + e) / 2, maxOf(20_000.0, minOf(maxOf(latM, lngM) * 1.15, 6_000_000.0)))
                }
            }
            // The state in view: the middle 96 percent of its trees (MapTab.swift .state).
            is SearchHit.State -> {
                val ts = c.treesInState(hit.name)
                if (ts.isNotEmpty()) {
                    val lats = ts.map { it.lat }.sorted()
                    val lngs = ts.map { it.lng }.sorted()
                    val lo = ((ts.size - 1) * 0.02).toInt()
                    val hi = ((ts.size - 1) * 0.98).toInt()
                    val cLat = (lats[lo] + lats[hi]) / 2
                    val latM = (lats[hi] - lats[lo]) * 111_320
                    val lngM = (lngs[hi] - lngs[lo]) * 111_320 * cos(cLat * PI / 180)
                    fly(cLat, (lngs[lo] + lngs[hi]) / 2, maxOf(20_000.0, minOf(maxOf(latM, lngM) * 1.15, 2_500_000.0)))
                }
            }
            is SearchHit.Species -> filters = filters.copy(species = hit.name)
            is SearchHit.OneTree -> {
                fly(hit.tree.lat, hit.tree.lng, 1200.0)
                selected = hit.tree
            }
            // Any place (MapTab.showPlace): filters off, flown to as wide as it is.
            is SearchHit.Place -> {
                filters = MapFilters()
                fly(hit.lat, hit.lng, hit.span)
            }
            is SearchHit.Person -> Unit   // handled at the top
        }
    }

    LaunchedEffect(go) { go?.let { take(it.second) } }

    val stopCoverage = with(density) {
        when (sheet.height) {
            SheetHeight.BAR -> SheetStops.BAR.toPx()
            SheetHeight.PEEK -> SheetStops.PEEK.toPx()
            SheetHeight.CARD -> SheetStops.CARD.toPx()
            else -> sheet.halfPx
        }
    }
    val navBottom = WindowInsets.navigationBars.getBottom(density).toFloat()

    // How much of the map the card that opens by itself covers, the bars included: the
    // tapped pin's own card, its sentence and the ask under it (MapTab.swift firstCover).
    val farAway = stringResource(R.string.far_away)
    fun firstCover(o: app.ancienttrees.feed.FirstTree.Offer): Float = with(density) {
        // Bigger letters make a taller card (measured at the largest on the iPhone: 460).
        val big = fontScale.coerceIn(1f, 1.6f)
        (PinTap.COVER_DP + (big - 1) * 70 + big * ((if (o.why == null) 0 else 52) + (if (o.far) 60 else 0))).dp.toPx()
    }
    // The map goes out to you and the tree, and only then does its card rise. Never over
    // something somebody is already doing (MapTab.swift show).
    val inFrontNow by androidx.compose.runtime.rememberUpdatedState(inFront)
    LaunchedEffect(first) {
        val o = first ?: return@LaunchedEffect
        fun free() = inFrontNow && selected == null && dropped == null && !searching && focusPlace == null &&
            !MapMoved.sent && System.currentTimeMillis() - o.at < 6_000
        // A moment on your own place first, or the two moves read as one jump.
        if (o.you != null) kotlinx.coroutines.delay(500)
        if (!free()) return@LaunchedEffect
        // Not known where you are: the "Location off" chip (44, 12 off the sheet) stands over the map there.
        val chip = if (o.you == null) with(density) { 56.dp.toPx() } else 0f
        together = app.ancienttrees.map.Together(o.tree.id, o.you, Here(o.tree.lat, o.tree.lng), firstCover(o) + chip) {
            free().also { yes ->
                if (yes) {
                    opened = o
                    selected = o.tree
                    app.ancienttrees.account.Measure.event("first_tree", mapOf(
                        "tree" to o.tree.id, "away" to app.ancienttrees.feed.FirstTree.band(o.km),
                        "answer" to if (o.you == null) "denied" else "allowed",
                    ))
                }
            }
        }
    }
    // Wide enough for a few trees (FirstTree.span), worked out once per place.
    val openingSpan = remember(catalogue?.version, (origin.lat * 100).toInt(), (origin.lng * 100).toInt()) {
        app.ancienttrees.feed.FirstTree.span(origin, trees)
    }

    Box(Modifier.fillMaxSize()) {
        TreeMapView(
            trees = mapTrees,
            selected = selected,
            onSelect = { selected = it },
            cardAnswers = true,
            origin = origin,
            located = located,
            dot = showDot,
            recentre = recentre,
            onView = { region = it },
            placeLabel = placeLabel,
            onUserMove = {
                if (focusPlace != null) focusPlace = null
                // Once per launch, as MapTab.swift does (2026-11-15).
                if (!MapMoved.sent) {
                    MapMoved.sent = true
                    app.ancienttrees.account.Measure.event("map_moved")
                }
            },
            topCover = chromeBottom,
            // The sheet's stops stand on the system bar, never less than the iPhone's 34
            // (MapSheet homeLift): without it a place was framed 17 too low, and on a
            // small phone its name went under the sheet (2026-12-18).
            bottomCover = (stopCoverage + with(density) { (34.dp.toPx() - navBottom).coerceAtLeast(0f) })
                .let { c -> minOf(c, sheet.halfPx.takeIf { it > 0 } ?: c) }
                .let { c ->
                    // A TREE'S CARD COVERS WHAT IT COVERS (iOS TreeMap.settle, 2026-12-24): its
                    // stop says 400 and the card is about 200, so a pin in the middle of the
                    // screen counted as covered and the map slid up under the finger.
                    if (selected != null && sheet.height == SheetHeight.CARD)
                        minOf(c + navBottom, with(density) { PinTap.COVER_DP.dp.toPx() }) else c + navBottom
                },
            moveTo = moveTo,
            quietSelect = launch.select,
            mine = if (!filters.isOn) mine else mine.filter { filters.keepsMine(it, marks.saved) },
            minePhoto = minePhoto,
            onMine = { id -> mine.firstOrNull { it.id == id }?.let { selected = it.asTree() } },
            collected = marks.collected,
            favourites = marks.saved,
            onLongPress = { lat, lng ->
                selected = null
                if (dropped == null) beforeDrop = sheet.height
                dropped = Here(lat, lng)
                app.ancienttrees.account.Measure.event("pin_dropped")
                sheet.height = SheetHeight.CARD
            },
            onTapEmpty = { if (dropped != null) clearDropped() },
            dropped = dropped,
            openingSpan = openingSpan,
            atHome = atHome,
            together = together,
            modifier = Modifier.fillMaxSize().graphicsLayer { translationY = sheet.parallax() },
        )

        // The locate control and the location chip ride the sheet's top edge
        // (TreeMap.recentrePlacement), then the sheet closes over them.
        val place by remember {
            derivedStateOf {
                with(density) {
                    recentrePlacement(
                        coverage = sheet.points,
                        visible = sheet.screen - navBottom,
                        cardPx = SheetStops.CARD.toPx(),
                        // 120 above the iPhone's 34 home indicator: over the 24 gesture bar
                        // the 10 between them too, as the sheet's stops (MapSheet homeLift).
                        minLift = 120.dp.toPx() + (34.dp.toPx() - navBottom).coerceAtLeast(0f),
                        gap = 12.dp.toPx(),
                        fade = 60.dp.toPx(),
                    )
                }
            }
        }
        // FADED OUT IS GONE (ButtonWalk, 2026-11-27: at a full sheet the arrow had
        // faded to nothing and still took a tap and a screen reader's focus, a
        // button nobody can see). Read through its own derivedStateOf, so a drag
        // recomposes only when it crosses the line, not every frame.
        val controlsShown by remember { derivedStateOf { place.second > 0.01f } }
        if (!searching && controlsShown && !(snackUp && selected != null)) {
            Box(
                Modifier
                    .fillMaxSize()
                    .navigationBarsPadding()
                    .graphicsLayer { alpha = place.second },
            ) {
                if (!located) {
                    LocationOffChip(
                        refused = locationRefused,
                        onClick = onUseMyLocation,
                        // Clear of the locate arrow on the right (44 wide, 12 in, 12 between).
                        modifier = Modifier
                            .align(Alignment.BottomStart)
                            .padding(end = 12.dp + 44.dp + 12.dp + 12.dp)
                            .offset { IntOffset(12.dp.roundToPx(), -place.first.roundToInt()) },
                    )
                }
                RecentreButton(
                    onClick = {
                        if (granted) recentre++ else onUseMyLocation()
                    },
                    modifier = Modifier
                        .align(Alignment.BottomEnd)
                        .padding(end = 12.dp)
                        .offset { IntOffset(0, -place.first.roundToInt()) },
                )
            }
        }

        MapSheet(
            state = sheet,
            fullInset = if (searchBottom > 0) searchBottom + with(density) { 10.dp.toPx() } else 0f,
            cardFits = selected != null,
            // A swipe up on the tapped tree's card opens it, as a tap does (2026-12-04).
            cardOpen = selected?.let { t -> { openCard(t) } },
            // The card's top as it stands NOW, read when the finger starts: the
            // SideEffect above only runs when this screen recomposes, which can be
            // before the sheet has measured its card (a tree chosen at launch left
            // it at 0, so the page stood at the top under a finger held halfway;
            // CardSwipeWalk.aPinsCardRisesIntoItsPageAndFallsBackIntoIt).
            cardFollow = if (rise != null && selected != null && ownOf(selected) == null) { raw ->
                if (rise.top == null) rise.cardTop = sheet.topPx
                rise.follow(raw)
            } else null,
            cardBack = if (rise != null) { { rise.fall(riseScope) } } else null,
            // Airbnb's results list (Hidde, 2026-11-08, build 42; MapTab.swift sheetResults).
            results = true,
            header = {
                val t = selected
                androidx.compose.foundation.layout.Column {
                    val d = dropped
                    if (t == null && d != null) {
                        DroppedPinHeader(d, onClose = { clearDropped() })
                    } else if (t == null) {
                        CountStrip(inReach, onTheWay, fold = sheet.pageProgress, atBar = sheet.height == SheetHeight.BAR, place = placeShown)
                    } else {
                        TreePlaceHeader(
                            t, onOpen = { openCard(t) }, onClose = { selected = null }, own = ownOf(t), mine = myTrees, tab = 0,
                            near = openedAs(t)?.let { firstNear(it, farAway) },
                            why = openedAs(t)?.why,
                            onAddCloser = if (openedAs(t)?.far == true) onAddTree else null,
                        )
                    }
                    // THE IPHONE AS IT SHIPS (Hidde, 2026-11-12, "maak hem verder af"):
                    // MapTab.swift's header stacks the count or the place row and the
                    // map-idle marker (1 point, once the map is idle) with its 8
                    // spacing, so 9 more stand under it, count and place row alike.
                    // Under a tree's card too: the iPhone's stands 21 over the tab item
                    // (measured 2026-12-24), and without them this one stood 9.
                    androidx.compose.foundation.layout.Spacer(Modifier.height(9.dp))
                }
            },
        ) {
            val t = selected
            val d = dropped
            if (t != null) {
                TreePlaceBody()
            } else if (d != null) {
                DroppedPinBody(d, onAdd = {
                    clearDropped()
                    onAddTreeAt(d.lat, d.lng)
                })
            } else {
                Column(
                    Modifier.fillMaxWidth().padding(horizontal = 16.dp).padding(bottom = 110.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp),
                ) {
                    if (arrived != null && sheet.height != SheetHeight.PEEK && sheet.height != SheetHeight.BAR) {
                        ArrivalCard(arrived, collected = arrived.id in marks.collected, onCollect = { onCollect(arrived) })
                    }
                    if (!nothingInView) {
                        PlaceList(
                            listed, inReach, onOpen,
                            city = (focusPlace as? FocusPlace.City)?.let { it.slug to placeTitle },
                            catalogue = catalogue,
                            // minesInView: your trees on the part of the map in view.
                            mines = region?.let { box -> mine.filter { box.contains(it.lat, it.lng) } }.orEmpty(),
                            myTrees = myTrees,
                            onMine = onMine,
                        )
                    }
                    if (nothingInView && onTheWay) {
                        // Nothing yet: the map has not landed.
                    } else if (nothingInView) {
                        catalogue?.let { c ->
                            val nearest = c.trees.minByOrNull { Geo.km(focus.lat, focus.lng, it.lat, it.lng) }
                            val km = nearest?.let { Geo.km(focus.lat, focus.lng, it.lat, it.lng) }
                            if (EmptyPlace.asks(km, searching = focusPlace != null)) {
                                EmptyPlaceCard(place = placeInView, onAdd = onAddTree)
                            }
                            nearest?.let { n ->
                                Column {
                                    Eyebrow(stringResource(R.string.map_nearest), Modifier.padding(vertical = 6.dp))
                                    PlainResultRow(
                                        name = n.shownName,
                                        sub = "${far(Geo.km(focus.lat, focus.lng, n.lat, n.lng))} · ${n.shownCity}",
                                        icon = Sym.Park,
                                        inset = 0,
                                        onClick = { onOpen(n) },
                                    )
                                }
                            }
                        }
                    } else if (listed.isEmpty() && !filters.isOn) {
                        // WITH A FILTER ON, THE HEADER ALONE, as the iPhone shows it
                        // (map-parity 2026-12-03, settled 2026-12-10): "No trees in
                        // view" already says it, and the fifty-kilometre line was about
                        // all our trees, not the species filtered for.
                        val lookingAtYou = region == null || Geo.km(focus.lat, focus.lng, origin.lat, origin.lng) < 3
                        Text(
                            stringResource(if (lookingAtYou) R.string.map_none_within_fifty else R.string.map_none_in_view),
                            fontSize = 13.sp,
                            color = brand.inkSoft,
                            textAlign = TextAlign.Center,
                            // 8, not 30: at peek only the first line under the
                            // header clears the floating tab bar (where Highlights
                            // sits), and at 30 this line sat half under it
                            // (CA-2026-11-29-walk1-species-empty).
                            modifier = Modifier.fillMaxWidth().padding(top = 8.dp),
                        )
                    }
                }
            }
        }

        // The field stays where it is at every height; the chips leave with the
        // map as the sheet becomes the page.
        if (!searching) {
            Column(
                Modifier.fillMaxWidth().statusBarsPadding(),
                verticalArrangement = Arrangement.spacedBy(8.dp),
            ) {
                SearchField(
                    place = if (focusPlace == null) null else placeShown,
                    onOpen = { searching = true },
                    onClear = {
                        focusPlace = null
                        selected = null
                    },
                    modifier = Modifier.onGloballyPositioned {
                        searchBottom = it.positionInRoot().y + it.size.height
                    },
                )
                FilterRow(
                    filters = filters,
                    onFavourites = {
                        if (!signedIn) onNeedsSignIn { filters = filters.copy(favouritesOnly = true) }
                        else filters = filters.copy(favouritesOnly = !filters.favouritesOnly)
                    },
                    onCollected = {
                        if (!signedIn) onNeedsSignIn { filters = filters.copy(collectedOnly = true) }
                        else filters = filters.copy(collectedOnly = !filters.collectedOnly)
                    },
                    onSpecies = {
                        if (filters.species != null) filters = filters.copy(species = null) else pickingSpecies = true
                    },
                    onFree = { filters = filters.copy(freeOnly = !filters.freeOnly) },
                    modifier = Modifier
                        .graphicsLayer { alpha = 1f - sheet.pageProgress }
                        .onGloballyPositioned { chromeBottom = it.positionInRoot().y + it.size.height },
                )
            }
        }

        // AT FULL HEIGHT ONLY: the way back to the map (Hidde, 2026-08-25).
        AnimatedVisibility(
            // The snackbar takes the pill's place while it shows (MapTab.swift).
            visible = sheet.height == SheetHeight.FULL && !searching && !snackShowing,
            enter = fadeIn(tween(200, easing = Motion.EaseOut)),
            exit = fadeOut(tween(200, easing = Motion.EaseOut)),
            // 70 above the iPhone's 34 home indicator, 104 from the edge as its tab bar
            // counts; over the 24 gesture bar the 10 between them is added (it stood
            // 18 above the tab bar against the iPhone's 28, 2026-11-12).
            modifier = Modifier.align(Alignment.BottomCenter).navigationBarsPadding()
                .padding(bottom = 70.dp + (34.dp - with(LocalDensity.current) {
                    WindowInsets.navigationBars.getBottom(this).toDp()
                }).coerceAtLeast(0.dp)),
        ) {
            // Down to the count bar, the map's whole screen (Airbnb's Map pill, build 42).
            MapPill { sheet.height = SheetHeight.BAR }
        }

        if (searching && catalogue != null) {
            MapSearch(
                catalogue = catalogue,
                origin = origin,
                initial = launch.search.orEmpty(),
                // The map flies to the place while the cover slides down, as on the iPhone
                // (review 2026-11-11, flow 162: the map lagged a second behind the sheet).
                onPickStart = { take(it) },
                onPick = {
                    searching = false
                },
                onBack = { searching = false },
            )
        }
        if (pickingSpecies && catalogue != null) {
            SpeciesPicker(
                catalogue = catalogue,
                nearby = remember(mapTrees) { mapTrees.map { it.commonName }.toSet() },
                selection = filters.species,
                onPick = { filters = MapFilters(species = it) },
                onDismiss = { pickingSpecies = false },
            )
        }
    }
}

/** Editorial.leadWithAPhotograph: a photograph within the first twelve leads the list. */
private fun leadWithAPhotograph(list: List<Listed>): List<Listed> {
    val first = list.firstOrNull() ?: return list
    if (first.tree.photo != null) return list
    val i = list.take(12).indexOfFirst { it.tree.photo != null }
    if (i < 0) return list
    val out = list.toMutableList()
    out.add(0, out.removeAt(i))
    return out
}

/** EmptyPlace.distance: one decimal under ten. */
private fun far(km: Double): String = Units.label(km)

/** DIRECTION C: Highlights, Collected, then every tree in view as a row. */
@Composable
private fun PlaceList(
    listed: List<Listed>,
    inReach: Int,
    onOpen: (Tree) -> Unit,
    /** The searched city (slug, title): its white box under the shelves, Plus under the trees (PlaceAmbassadors.swift). */
    city: Pair<String, String>? = null,
    catalogue: Catalogue? = null,
    mines: List<app.ancienttrees.account.OwnSighting> = emptyList(),
    myTrees: app.ancienttrees.account.MyTrees? = null,
    onMine: (String) -> Unit = {},
) {
    val marks = LocalTreeMarks.current
    val highlights = remember(listed) {
        listed.filter { it.tree.isHighlight }.sortedBy { it.tree.highlightRank ?: Int.MAX_VALUE }.take(10)
    }
    if (highlights.isNotEmpty()) {
        SheetSectionHead(stringResource(R.string.map_highlights))
        Shelf(highlights.map { it.tree }, onOpen)
    }
    val collected = remember(listed, marks.collected) { listed.filter { it.tree.id in marks.collected }.take(10) }
    // COLLECTED, A SHELF LIKE THE HIGHLIGHTS (Hidde, 2026-11-06): the trees you
    // added first, then the trees of ours you collected, in view (MapTab.swift).
    val shownMines = if (myTrees != null) mines else emptyList()
    if (shownMines.isNotEmpty() || collected.isNotEmpty()) {
        SheetSectionHead(stringResource(R.string.mt_collected))
        val collectedRow = androidx.compose.foundation.lazy.rememberLazyListState()
        LazyRow(
            state = collectedRow,
            // .viewAligned to the 16 margin (MapTab.swift:1097).
            flingBehavior = androidx.compose.foundation.gestures.snapping.rememberSnapFlingBehavior(collectedRow, androidx.compose.foundation.gestures.snapping.SnapPosition.Start),
            horizontalArrangement = Arrangement.spacedBy(12.dp),
            contentPadding = PaddingValues(horizontal = 16.dp),
            modifier = Modifier.fillMaxWidth().padding(bottom = 6.dp).layoutBleed(16.dp),
        ) {
            items(shownMines, key = { "mine-" + it.id }) { s -> MineTile(s, myTrees!!) { onMine(s.id) } }
            items(collected.map { it.tree }, key = { it.id }) { tr -> HighlightCard(tr) { onOpen(tr) } }
        }
    }
    // UNDER THE HIGHLIGHTS (Hidde, 2026-11-06): the searched city's asks, while its trees are in view.
    val cityInView = city != null && catalogue != null && listed.any { it.tree.citySlug == city.first }
    if (cityInView) PlaceAsksBox(city!!.first, city.second, catalogue!!, Modifier.padding(bottom = 6.dp))
    if (listed.isNotEmpty()) {
        SheetSectionHead(
            when {
                inReach > listed.size -> stringResource(R.string.map_the_nearest, listed.size)
                listed.size == 1 -> stringResource(R.string.map_the_one_tree)
                else -> stringResource(R.string.map_all_trees, listed.size)
            },
        )
        Column {
            for (hit in listed) TreeRow(hit.tree) { onOpen(hit.tree) }
        }
    }
    // The Plus question after the trees, the searched city only (map.ts _focusCity).
    if (cityInView) PlusUnderBox(city!!.second, Modifier.padding(top = 4.dp))
}

@Composable
private fun Shelf(trees: List<Tree>, onOpen: (Tree) -> Unit) {
    val row = androidx.compose.foundation.lazy.rememberLazyListState()
    LazyRow(
        state = row,
        // .viewAligned to the 16 margin (MapTab.swift:1127).
        flingBehavior = androidx.compose.foundation.gestures.snapping.rememberSnapFlingBehavior(row, androidx.compose.foundation.gestures.snapping.SnapPosition.Start),
        horizontalArrangement = Arrangement.spacedBy(12.dp),
        contentPadding = PaddingValues(horizontal = 16.dp),
        modifier = Modifier.fillMaxWidth().padding(bottom = 6.dp).layoutBleed(16.dp),
    ) {
        items(trees, key = { it.id }) { t -> HighlightCard(t) { onOpen(t) } }
    }
}

/** Reaches past the list's own 16 so the shelf runs to the screen's edges. */
private fun Modifier.layoutBleed(by: androidx.compose.ui.unit.Dp): Modifier =
    this.layout { measurable, constraints ->
        val extra = by.roundToPx() * 2
        val p = measurable.measure(constraints.copy(maxWidth = constraints.maxWidth + extra, minWidth = constraints.minWidth + extra))
        layout(constraints.maxWidth, p.height) { p.place(-by.roundToPx(), 0) }
    }

/** How many of these trees the map shows; `source` is the searched place's while a search holds (MapTab.swift oursInReach). */
internal fun treesInReach(
    source: List<Tree>, region: ViewBox?, focus: Here, filters: MapFilters, collected: Set<String>, saved: Set<String>,
): Int = if (region == null) {
    source.count { filters.keeps(it, collected, saved) && Geo.km(focus.lat, focus.lng, it.lat, it.lng) <= 6 }
} else {
    source.count { region.contains(it.lat, it.lng) && filters.keeps(it, collected, saved) }
}

/** The count, small and centred under the grip; its words go at full height, the strip stays. */
@Composable
private fun CountStrip(inReach: Int, onTheWay: Boolean, fold: Float, atBar: Boolean = false, place: String = "") {
    // AT FULL HEIGHT THE STRIP GOES, words and room alike, folding with the sheet
    // frame by frame (Hidde, 2026-11-08, Airbnb, build 42; MapTab.swift countStrip).
    Text(
        // The searched place in the count while the search holds (Airbnb's "in
        // Ede", 2026-12-17), the bare count once you move the map yourself.
        if (inReach == 0 && onTheWay) ""
        else if (inReach == 0) stringResource(R.string.map_no_trees_in_view)
        else if (place.isNotEmpty()) androidx.compose.ui.res.pluralStringResource(R.plurals.trees_in_place, inReach, inReach, place)
        else androidx.compose.ui.res.pluralStringResource(R.plurals.trees_in_view, inReach, inReach),
        fontFamily = BrandFace,
        // Airbnb's weight and ink, and lower under the handle at the bar
        // (MapTab.swift countStrip; Hidde, 2026-11-30: "maak ook de tekst niet zo dik").
        fontWeight = FontWeight.Medium,
        fontSize = 16.sp,
        color = Brand.colors.ink,
        textAlign = TextAlign.Center,
        modifier = Modifier
            .fillMaxWidth()
            .testTag("map-count")
            .padding(top = if (atBar) 16.dp else 0.dp)
            .layout { m, c ->
                val p = m.measure(c)
                val height = (p.height * (1f - fold)).toInt()
                layout(p.width, height) { p.placeRelativeWithLayer(0, 0) { alpha = 1f - fold } }
            }
            .padding(bottom = if (atBar) 2.dp else 11.dp),
    )
}

/**
 * A DROPPED PIN's card (DroppedPin.swift): Apple Maps' place row with "Dropped pin"
 * and Google's coordinates under it, then Add a tree here and Directions.
 */
@Composable
private fun DroppedPinHeader(spot: Here, onClose: () -> Unit) {
    val brand = Brand.colors
    val context = LocalContext.current
    val title = stringResource(R.string.dropped_pin)
    val coords = droppedCoords(spot)
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
        modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp).offset(y = (-14).dp).padding(bottom = 2.dp),
    ) {
        PlaceCircle(Sym.Share, stringResource(R.string.dropped_share)) {
            app.ancienttrees.account.Measure.event("share_tapped", mapOf("where" to "dropped_pin"))
            val link = "https://ancienttrees.app/explore?utm_source=share&utm_medium=app&utm_campaign=dropped_pin#map=17/" +
                String.format(java.util.Locale.ROOT, "%.5f/%.5f", spot.lat, spot.lng)
            val send = android.content.Intent(android.content.Intent.ACTION_SEND).apply {
                type = "text/plain"
                putExtra(android.content.Intent.EXTRA_SUBJECT, title)
                putExtra(android.content.Intent.EXTRA_TEXT, "$coords $link")
            }
            context.startActivity(android.content.Intent.createChooser(send, null))
        }
        Column(Modifier.weight(1f), horizontalAlignment = Alignment.CenterHorizontally) {
            Text(title, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 20.sp, lineHeight = 24.sp,
                color = brand.ink, maxLines = 1, textAlign = TextAlign.Center)
            androidx.compose.foundation.text.selection.SelectionContainer {
                Text(coords, fontSize = 15.sp, color = brand.inkSoft, maxLines = 1)
            }
        }
        PlaceCircle(Sym.Close, stringResource(R.string.close), onClose)
    }
}

@Composable
private fun DroppedPinBody(spot: Here, onAdd: () -> Unit) {
    val context = LocalContext.current
    Column(Modifier.fillMaxWidth().padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        BigButton(stringResource(R.string.dropped_add), Sym.Add, Modifier.fillMaxWidth().testTag("dropped-add"), onClick = onAdd)
        SecondaryButton(stringResource(R.string.settings_directions), Sym.TurnRight, Modifier.testTag("dropped-directions")) {
            Directions.walk(context, spot.lat, spot.lng)
        }
    }
}

/** Five decimals, about a metre: what Google's card prints. */
private fun droppedCoords(h: Here) = String.format(java.util.Locale.ROOT, "%.5f, %.5f", h.lat, h.lng)

/**
 * A tapped pin: a small card floating over the map, ALLTRAILS' OWN
 * (TreePlaceSheet.swift TreePlaceHeader, Hidde 2026-12-23 "Zoals AllTrails"): 16
 * from the edges, corners of 22, the photograph 96 square 8 in, the words from the
 * top so the title never jumps, the cross over the save, each 56 to hit. The sheet
 * it lives in draws no ground meanwhile (MapSheet cardFits).
 * [own]: a tree you added, which wears your photograph and has no save.
 */
@Composable
internal fun TreePlaceHeader(
    tree: Tree,
    onOpen: () -> Unit,
    onClose: () -> Unit,
    own: app.ancienttrees.account.OwnSighting? = null,
    mine: app.ancienttrees.account.MyTrees? = null,
    /** The tab this card stands on, for the snackbar over it (pinCardHeight). */
    tab: Int,
    /**
     * The card that opened by itself (feed/FirstTree.kt): how far away, one sentence
     * why, and, when it is far, the ask for a tree closer by.
     */
    near: String? = null,
    why: String? = null,
    onAddCloser: (() -> Unit)? = null,
) {
    androidx.compose.runtime.DisposableEffect(tab) { onDispose { pinCardHeight.remove(tab) } }
    // The tapped pin has its answer once this card has had a frame.
    LaunchedEffect(tree.id) {
        androidx.compose.runtime.withFrameNanos { }
        app.ancienttrees.account.TapWatch.answered()
    }
    val brand = Brand.colors
    val marks = LocalTreeMarks.current
    val shape = RoundedCornerShape(22.dp)
    val large = LocalDensity.current.fontScale > 1.5f
    // Stops growing here, as the iPhone's card does (dynamicTypeSize up to accessibility1).
    val capped = LocalDensity.current.let { androidx.compose.ui.unit.Density(it.density, minOf(it.fontScale, 1.6f)) }
    androidx.compose.runtime.CompositionLocalProvider(LocalDensity provides capped) {
    Column(
        Modifier
            .onSizeChanged { pinCardHeight[tab] = it.height }
            .fillMaxWidth()
            .padding(horizontal = 16.dp)
            .padding(top = 14.dp)
            .shadow(8.dp, shape, ambientColor = Color.Black.copy(alpha = 0.4f), spotColor = Color.Black.copy(alpha = 0.4f))
            .background(brand.surface, shape)
            .testTag("place-header"),
    ) {
        Box {
            Row(
                verticalAlignment = Alignment.Top,
                horizontalArrangement = Arrangement.spacedBy(12.dp),
                modifier = Modifier
                    .fillMaxWidth()
                    .clip(if (why == null && onAddCloser == null) shape else RoundedCornerShape(topStart = 22.dp, topEnd = 22.dp))
                    .clickable(role = Role.Button, onClick = onOpen)
                    .testTag("place-card")
                    .padding(8.dp)
                    .padding(end = 42.dp),
            ) {
                Box(Modifier.size(96.dp).clip(RoundedCornerShape(14.dp)).background(leafTile())) {
                    val mark: @Composable () -> Unit = {
                        Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                            SpeciesMark(tree.species, Color.White.copy(alpha = 0.9f), Modifier.size(52.dp))
                        }
                    }
                    val photo = tree.photo
                    when {
                        own != null && mine != null -> OwnPhoto(own, mine, Modifier.fillMaxSize(), maxSide = 400, none = mark)
                        photo != null -> RemoteImage(photo.card, null, Modifier.fillMaxSize(), fallback = {})
                        else -> mark()
                    }
                    // The tick of the "Collected" tag, whose word has no room here.
                    if (tree.id in marks.collected) {
                        val seen = stringResource(R.string.seen_it_done)
                        Box(
                            Modifier.align(Alignment.BottomStart).padding(6.dp).size(22.dp).background(Color.White, CircleShape)
                                .semantics { contentDescription = seen }.testTag("tree-card-seen"),
                            contentAlignment = Alignment.Center,
                        ) { Icon(Sym.CheckCircleFill, null, tint = brand.canopy, modifier = Modifier.size(22.dp)) }
                    }
                }
                Column(Modifier.weight(1f).padding(top = 3.dp), verticalArrangement = Arrangement.spacedBy(3.dp)) {
                    Text(
                        tree.shownName,
                        fontFamily = BrandFace,
                        fontWeight = FontWeight.Bold,
                        fontSize = 18.sp,
                        lineHeight = 22.sp,
                        color = brand.ink,
                        maxLines = if (large) 5 else 3,
                        overflow = TextOverflow.Ellipsis,
                    )
                    PlaceMeta(listOfNotNull(tree.shownCommonName.ifEmpty { null }, tree.shownAgeShort?.ifEmpty { null } ?: tree.cardAge, near))
                }
            }
            val close = stringResource(R.string.close)
            Box(
                contentAlignment = Alignment.Center,
                modifier = Modifier.align(Alignment.TopEnd).size(56.dp).clip(CircleShape)
                    .clickable(role = Role.Button, onClick = onClose)
                    .semantics { contentDescription = close }
                    .testTag("place-close"),
            ) { Icon(Sym.Close, null, tint = brand.ink, modifier = Modifier.size(24.dp)) }
            if (own == null) Box(Modifier.align(Alignment.BottomEnd)) { SaveMark(tree, onPhoto = false, onCard = true) }
        }
        if (why != null) {
            Text(
                why,
                fontSize = 15.sp,
                lineHeight = 20.sp,
                color = brand.ink,
                maxLines = 4,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier
                    .fillMaxWidth()
                    .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null, onClick = onOpen)
                    .padding(start = 14.dp, end = 14.dp, top = 2.dp, bottom = 14.dp)
                    .testTag("place-why"),
            )
        }
        // The largest letters on a small phone leave no room for it above the tab bar.
        if (onAddCloser != null && !(large && androidx.compose.ui.platform.LocalConfiguration.current.screenHeightDp < 700)) CloserRow(onAddCloser)
    }
    }
}

/** A tree closer by than the far one that opened: a side step, so words in green rather than a full button. */
@Composable
private fun CloserRow(onAdd: () -> Unit) {
    val brand = Brand.colors
    Column {
        Box(Modifier.padding(horizontal = 14.dp).fillMaxWidth().height(1.dp).background(brand.hairline))
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(12.dp),
            modifier = Modifier.fillMaxWidth().padding(horizontal = 14.dp, vertical = 8.dp),
        ) {
            Text(stringResource(R.string.first_tree_closer), fontSize = 15.sp, lineHeight = 20.sp, color = brand.inkSoft, modifier = Modifier.weight(1f))
            Box(
                contentAlignment = Alignment.Center,
                modifier = Modifier
                    .height(44.dp)
                    .clip(RoundedCornerShape(10.dp))
                    .clickable(role = Role.Button, onClick = onAdd)
                    .testTag("first-tree-add"),
            ) {
                Text(stringResource(R.string.cf_add_tree), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss, maxLines = 1)
            }
        }
    }
}

/** "500 m", "op 36 km", or the place where we do not know how far it is (MapTab.swift nearLine). */
private fun firstNear(o: app.ancienttrees.feed.FirstTree.Offer, farAway: String): String? {
    // The name says the place already as often as not.
    val km = o.km ?: return o.tree.shownCity.takeIf { !o.tree.name.contains(o.tree.city, ignoreCase = true) && !o.tree.shownName.contains(it, ignoreCase = true) }
    val d = if (km < 10) Geo.short(km, Units.now) else EmptyPlace.distance(km)
    return if (o.far) String.format(farAway, d) else d
}

/** Species, age and distance on one line where they fit, else the species over the rest, never a line that ends in the dot. */
@Composable
private fun PlaceMeta(parts: List<String>) {
    if (parts.isEmpty()) return
    val style = sfStyle(fontSize = 15.sp, color = Brand.colors.inkSoft)
    val measurer = androidx.compose.ui.text.rememberTextMeasurer()
    val line = parts.joinToString(" · ")
    androidx.compose.foundation.layout.BoxWithConstraints(Modifier.fillMaxWidth()) {
        val fits = remember(line, constraints.maxWidth, style) { measurer.measure(line, style, maxLines = 1).size.width <= constraints.maxWidth }
        Column {
            for (t in if (fits) listOf(line) else listOf(parts.first(), parts.drop(1).joinToString(" · ")).filter { it.isNotEmpty() }) {
                androidx.compose.foundation.text.BasicText(t, style = style, maxLines = if (LocalDensity.current.fontScale > 1.5f) 2 else 1, overflow = TextOverflow.Ellipsis)
            }
        }
    }
}

@Composable
private fun PlaceCircle(icon: ImageVector, label: String, onClick: () -> Unit) {
    val brand = Brand.colors
    Box(
        contentAlignment = Alignment.Center,
        modifier = Modifier
            .size(38.dp)
            .clip(CircleShape)
            .clickable(role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.ink.copy(alpha = 0.08f), CircleShape)
            .semantics { contentDescription = label },
    ) {
        Icon(icon, null, tint = brand.ink, modifier = Modifier.size(18.dp))
    }
}

/** The floating search field: the whole sentence, or the place you picked and a cross. */
@Composable
private fun SearchField(place: String?, onOpen: () -> Unit, onClear: () -> Unit, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    Box(modifier.padding(horizontal = 16.dp).padding(top = 6.dp)) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            modifier = Modifier
                .fillMaxWidth()
                .searchBarFace(onOpen),
        ) {
            Icon(Sym.SearchSemibold, null, tint = brand.ink, modifier = Modifier.size(22.dp))
            Text(
                place ?: stringResource(R.string.discover_search),
                fontSize = 16.sp,
                fontWeight = FontWeight.Medium,
                color = if (place == null) brand.inkSoft else brand.ink,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.weight(1f),
            )
            if (place != null) Spacer(Modifier.width(28.dp))
        }
        if (place != null) {
            val clearSaid = stringResource(R.string.pin_address_clear)
            Box(
                contentAlignment = Alignment.Center,
                modifier = Modifier
                    .align(Alignment.CenterEnd)
                    .padding(end = 6.dp)
                    .size(44.dp)
                    .clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, onClick = onClear)
                    .semantics { contentDescription = clearSaid },
            ) {
                Box(Modifier.size(24.dp).background(brand.surfaceMuted, CircleShape), contentAlignment = Alignment.Center) {
                    // xmark at 11 bold in the muted disc (MapTab.swift leavePlace).
                    Icon(Sym.CloseBold, null, tint = brand.inkSoft, modifier = Modifier.size(15.dp))
                }
            }
        }
    }
}

/** The words on every search field (Kit/Search.swift): R.string.discover_search. */

@Composable
private fun FilterRow(
    filters: MapFilters,
    onFavourites: () -> Unit,
    onCollected: () -> Unit,
    onSpecies: () -> Unit,
    onFree: () -> Unit,
    modifier: Modifier = Modifier,
) {
    Row(
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        modifier = modifier.fillMaxWidth().horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp),
    ) {
        // The iPhone's chip glyphs are .caption2.weight(.semibold) (FilterChip.swift).
        FilterChip(stringResource(R.string.want_to_visit), Sym.BookmarkSemibold, filters.favouritesOnly, onFavourites)
        FilterChip(stringResource(R.string.mt_collected), Sym.VerifiedSemibold, filters.collectedOnly, onCollected)
        FilterChip(filters.species?.let(SpeciesShown::name) ?: stringResource(R.string.species), Sym.LeafSemibold, filters.species != null, onSpecies)
        FilterChip(stringResource(R.string.map_free_to_visit), Sym.TicketSemibold, filters.freeOnly, onFree)
    }
}

/** FilterChip.swift: a 32 point capsule in a 44 point target. */
@Composable
fun FilterChip(label: String, icon: ImageVector?, on: Boolean, onClick: () -> Unit) {
    val brand = Brand.colors
    Box(
        contentAlignment = Alignment.Center,
        modifier = Modifier
            .height(44.dp)
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, role = Role.Button, onClick = onClick)
            .semantics { selected = on },
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(5.dp),
            modifier = Modifier
                .shadow(if (on) 0.dp else 2.dp, RoundedCornerShape(50), ambientColor = Color.Black.copy(alpha = 0.05f), spotColor = Color.Black.copy(alpha = 0.05f))
                .background(if (on) brand.moss else brand.surface, RoundedCornerShape(50))
                .then(if (on) Modifier else Modifier.border(1.dp, brand.hairline, RoundedCornerShape(50)))
                .padding(horizontal = 12.dp, vertical = 8.dp),
        ) {
            // .caption2 is 11 pt: 15 dp of the set's 24 grid draws the glyph as tall (SF pt x 4/3).
            if (icon != null) Icon(icon, null, tint = if (on) Color.White else brand.ink, modifier = Modifier.size(15.dp))
            Text(label, fontFamily = BrandFace, fontWeight = FontWeight.Medium, fontSize = 13.sp, color = if (on) Color.White else brand.ink)
        }
    }
}

/** The way back to the map at full height, in the tab bar's own glass. */
@Composable
private fun MapPill(onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp),
        modifier = Modifier
            .testTag("map-pill")
            .heightIn(min = 44.dp)
            // THE SAME MATERIAL THE TAB BAR WEARS (MapTab.swift: .regularMaterial, shadow
            // 0.18 radius 8 y 2): the ground with the bar's 6 percent ink wash and white
            // edge, so it stands off the white rows it floats over (review 2026-11-11).
            .shadow(12.dp, RoundedCornerShape(50), ambientColor = Color.Black.copy(alpha = 0.25f), spotColor = Color.Black.copy(alpha = 0.30f))
            .clip(RoundedCornerShape(50))
            .clickable(role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.ground, RoundedCornerShape(50))
            .background(brand.ink.copy(alpha = 0.06f), RoundedCornerShape(50))
            .border(0.5.dp, Color.White.copy(alpha = 0.25f), RoundedCornerShape(50))
            .padding(horizontal = 18.dp, vertical = 11.dp),
    ) {
        // Label("Map", systemImage: "map.fill") at .brand(15, .bold): the glyph at 15 pt.
        Icon(Sym.MapFill, null, tint = brand.ink, modifier = Modifier.size(20.dp))
        Text(stringResource(R.string.tab_map), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink)
    }
}

/** Back to you, north up (RecentreButton): a rounded square, the moss arrow. */
@Composable
internal fun RecentreButton(onClick: () -> Unit, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    val backSaid = stringResource(R.string.map_back_to_my_location)
    Box(
        contentAlignment = Alignment.Center,
        modifier = modifier
            // The iPhone's identifier on every map that draws it (My trees too), for the walks.
            .testTag("map-recentre")
            .size(44.dp)
            .shadow(5.dp, RoundedCornerShape(10.dp), ambientColor = Color.Black.copy(alpha = 0.15f), spotColor = Color.Black.copy(alpha = 0.15f))
            .clip(RoundedCornerShape(10.dp))
            .clickable(role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.raised.copy(alpha = 0.92f), RoundedCornerShape(10.dp))
            .semantics { contentDescription = backSaid },
    ) {
        Icon(Sym.NearMeFill, null, tint = brand.moss, modifier = Modifier.size(22.dp))
    }
}

/** Only the ASK survives: "Location off · Use my location". */
@Composable
private fun LocationOffChip(refused: Boolean, onClick: () -> Unit, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp),
        modifier = modifier
            .height(44.dp)
            .shadow(6.dp, RoundedCornerShape(50), ambientColor = Color.Black.copy(alpha = 0.12f), spotColor = Color.Black.copy(alpha = 0.12f))
            .clip(RoundedCornerShape(50))
            .clickable(role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.ground.copy(alpha = 0.96f), RoundedCornerShape(50))
            .padding(horizontal = 14.dp),
    ) {
        Icon(Sym.LocationOff, null, tint = brand.ink, modifier = Modifier.size(16.dp))
        // The whole sentence when it fits; at large text the action alone, which is the
        // half worth tapping (MapTab.swift's ViewThatFits; walk 2026-11-25: at XXL the
        // chip ran into the locate arrow).
        val action = stringResource(if (refused) R.string.turn_on_location else R.string.use_my_location)
        FitsOrElse(
            whole = {
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text(stringResource(R.string.location_off), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 1, softWrap = false)
                    Text("·", fontSize = 15.sp, color = brand.inkSoft, maxLines = 1)
                    Text(action, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss, maxLines = 1, softWrap = false)
                }
            },
            short = {
                Text(action, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss, maxLines = 1,
                    overflow = androidx.compose.ui.text.style.TextOverflow.Ellipsis)
            },
        )
    }
}

/** SwiftUI's ViewThatFits for two: [whole] when its natural width fits, else [short]. */
@Composable
private fun FitsOrElse(whole: @Composable () -> Unit, short: @Composable () -> Unit) {
    androidx.compose.ui.layout.SubcomposeLayout { c ->
        val w = subcompose("whole", whole).map { it.measure(c.copy(minWidth = 0, maxWidth = androidx.compose.ui.unit.Constraints.Infinity)) }
        val fits = w.maxOfOrNull { it.width }?.let { it <= c.maxWidth } ?: true
        val ps = if (fits) w else subcompose("short", short).map { it.measure(c.copy(minWidth = 0)) }
        val width = ps.maxOfOrNull { it.width } ?: 0
        val height = ps.maxOfOrNull { it.height } ?: 0
        layout(width, height) { ps.forEach { it.place(0, (height - it.height) / 2) } }
    }
}

/** The moment the whole product exists for, where the person already is. */
@Composable
private fun ArrivalCard(tree: Tree, collected: Boolean, onCollect: () -> Unit) {
    val brand = Brand.colors
    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(10.dp),
        modifier = Modifier.fillMaxWidth().background(brand.surfaceMuted, RoundedCornerShape(14.dp)).padding(16.dp),
    ) {
        Text(stringResource(R.string.map_standing_in_front), fontSize = 12.sp, color = brand.inkSoft)
        Text(tree.shownName, fontSize = 20.sp, fontWeight = FontWeight.Bold, color = brand.ink, textAlign = TextAlign.Center)
        Row(
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically,
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(50))
                .clickable(role = Role.Button, onClick = onCollect)
                // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
                .background(if (collected) brand.inkSoft else brand.canopy, RoundedCornerShape(50))
                .padding(vertical = 13.dp),
        ) {
            Icon(if (collected) Sym.Verified else Sym.PhotoCameraFill, null, tint = Color.White, modifier = Modifier.size(16.dp))
            Spacer(Modifier.width(6.dp))
            Text(stringResource(if (collected) R.string.mt_collected else R.string.map_photograph_to_collect), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = Color.White)
        }
    }
}

/** EmptyPlaceCard: no trees here yet, and the ask to add the first one. */
@Composable
fun EmptyPlaceCard(place: String? = null, onAdd: () -> Unit) {
    val brand = Brand.colors
    Column(
        verticalArrangement = Arrangement.spacedBy(14.dp),
        modifier = Modifier.fillMaxWidth().background(brand.surfaceMuted, RoundedCornerShape(14.dp)).padding(16.dp),
    ) {
        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Icon(Sym.Park, null, tint = brand.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(24.dp))
            Text(if (place != null) stringResource(R.string.map_none_mapped_in, place) else stringResource(R.string.map_none_mapped_here), fontSize = 16.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
            Text(stringResource(R.string.map_know_an_old_tree), fontSize = 14.sp, color = brand.inkSoft)
        }
        Row(
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically,
            modifier = Modifier
                .fillMaxWidth()
                .height(48.dp)
                .clip(RoundedCornerShape(50))
                .clickable(role = Role.Button, onClick = onAdd)
                // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
                .background(brand.surface, RoundedCornerShape(50)),
        ) {
            Icon(Sym.PhotoCameraFill, null, tint = brand.ink, modifier = Modifier.size(17.dp))
            Spacer(Modifier.width(6.dp))
            Text(stringResource(R.string.cf_add_tree), fontSize = 16.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
        }
    }
}

/** EmptyPlaceRow and MapSearch's row: a moss glyph, a bold name, a small line under it. */
@Composable
fun PlainResultRow(
    name: String,
    sub: String,
    icon: ImageVector,
    inset: Int = 16,
    onClick: () -> Unit,
    /** Moss for a result; the grey of history for a recent search. */
    iconTint: Color? = null,
    title: @Composable (() -> Unit)? = null,
    subLine: @Composable (() -> Unit)? = null,
) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(14.dp),
        modifier = Modifier
            .fillMaxWidth()
            .heightIn(min = 56.dp)
            .clickable(onClick = onClick)
            .padding(horizontal = inset.dp),
    ) {
        Icon(icon, null, tint = iconTint ?: brand.moss, modifier = Modifier.size(22.dp))
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            if (title != null) title() else Text(name, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink, maxLines = 1, overflow = TextOverflow.Ellipsis)
            if (subLine != null) subLine() else Text(sub, fontSize = 12.sp, color = brand.inkSoft, maxLines = 1, overflow = TextOverflow.Ellipsis)
        }
    }
}

/** Whether map_moved went out since the app started (MapTab.swift, 2026-11-15). */
internal object MapMoved { var sent = false }

/** The map's view as four numbers for the saved state, and back; nonsense comes back as null. */
internal object MapRestore {
    fun list(b: ViewBox): List<Double> = listOf(b.south, b.west, b.north, b.east)
    fun box(v: List<Double>): ViewBox? {
        if (v.size != 4 || v.any { it.isNaN() || it.isInfinite() }) return null
        val (s, w, n, e) = v
        if (s < -90 || n > 90 || s >= n || w < -180 || e > 180) return null
        return ViewBox(s, w, n, e)
    }
}
