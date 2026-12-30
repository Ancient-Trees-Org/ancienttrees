// My trees: the game, and the only tab that is about you rather than about trees.
// Ported from ios Screens/Collect.swift (CollectView) and Screens/CollectedTile.swift.
// Every ruling behind an order, a size or a word is written beside it in the
// Swift; this file names the Swift piece each part copies.
//
// The map under the sheet is the same live map the map tab draws, and the sheet
// is the same component (MapWithSheet, Hidde 2026-08-26: "je wilt deze interactie
// als component hebben en overal hetzelfde hebben"). Everything shown comes from
// the account and is held in memory only (hard rule 11; account/MyTrees.kt).

package app.ancienttrees.ui

import app.ancienttrees.feed.PlaceShown
import app.ancienttrees.feed.shownCity
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.draw.rotate
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.util.LruCache
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.wrapContentHeight
import androidx.compose.ui.layout.layout
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.zIndex
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.navigationBars
import androidx.activity.compose.BackHandler
import app.ancienttrees.R
import app.ancienttrees.feed.shownName
import app.ancienttrees.account.MyTrees
import app.ancienttrees.account.OwnSighting
import app.ancienttrees.account.Saves
import app.ancienttrees.account.SentTip
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.CollectRules
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.ViewBox
import app.ancienttrees.map.PinTap
import app.ancienttrees.map.MoveRequest
import app.ancienttrees.map.TreeMapView
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlin.math.roundToInt

/** Where the page sends you; the screens behind them belong to MainActivity. */
class MyTreesActions(
    val openTree: (Tree) -> Unit,
    val openMine: (String) -> Unit,
    val signIn: () -> Unit,
    val settings: () -> Unit,
    val editProfile: () -> Unit,
    val findPeople: () -> Unit,
    val followList: (followers: Boolean) -> Unit,
    val showMap: () -> Unit,
    /** My trees' empty state: the camera (false) or the photo library (true), no tree in mind. */
    val addPhoto: (fromLibrary: Boolean) -> Unit = {},
    /** The Add a tree tile: the sheet the camera disc opens (navigator.collectNearby). */
    val addTree: () -> Unit = {},
    /** The Activity bell beside the gear (Collect.swift, Hidde 2026-11-26), signed in only. */
    val bell: @Composable () -> Unit = {},
    /** What you added, as numbers, under your name (ProfileStatsPage.kt), signed in only. */
    val stats: @Composable () -> Unit = {},
    /** Your trees did not load: read them again. */
    val reload: () -> Unit = {},
)

/** CollectView.TreesLane: two lanes, not three (Hidde, 2026-08-24). */
enum class TreesLane { SEEN, WANT }

/** CollectView.TimelineItem: My trees as one list over time. */
private sealed class TimelineItem(val key: String, val date: Long) {
    // Newest UPLOAD first, not the photograph's own date (Collect.swift, 2026-11-26).
    class Mine(val s: OwnSighting) : TimelineItem("m:" + s.id, s.addedAt ?: s.date)
    class Sent(val t: SentTip) : TimelineItem("s:" + t.id, t.sentAt ?: Long.MIN_VALUE)
    class Ours(val t: Tree, at: Long) : TimelineItem("t:" + t.id, at)
}

@Composable
fun MyTreesScreen(
    catalogue: Catalogue,
    origin: Here,
    located: Boolean,
    granted: Boolean,
    signedIn: Boolean,
    email: String?,
    saves: Saves,
    mine: MyTrees,
    actions: MyTreesActions,
    initialSheet: SheetHeight = SheetHeight.HALF,
    /** A second tap on My trees scrolls the list back up (Collect.swift sheetScrollTop, 2026-11-22). */
    scrollTop: Int = 0,
    initialLane: TreesLane = TreesLane.SEEN,
    onUseMyLocation: () -> Unit = {},
    /** This tab is the one in front (its map may let go in the background otherwise). */
    active: Boolean = true,
    /** A page or another tab lies over it: Back is theirs then. */
    covered: Boolean = false,
) {
    PlainText {
        MyTreesInner(catalogue, origin, located, granted, signedIn, email, saves, mine, actions, initialSheet, initialLane, onUseMyLocation, scrollTop, active, covered)
    }
}

/** Whether My trees keeps its map: always while it is the tab in front; let go once
 *  the app leaves the screen with another tab in front; made again only when the
 *  tab is in front again (not merely because the app came back). */
internal object HiddenMap {
    fun keep(kept: Boolean, active: Boolean, onScreen: Boolean): Boolean = active || (kept && onScreen)
}

@Composable
private fun MyTreesInner(
    catalogue: Catalogue,
    origin: Here,
    located: Boolean,
    granted: Boolean,
    signedIn: Boolean,
    email: String?,
    saves: Saves,
    mine: MyTrees,
    actions: MyTreesActions,
    initialSheet: SheetHeight,
    initialLane: TreesLane,
    onUseMyLocation: () -> Unit,
    scrollTop: Int = 0,
    active: Boolean = true,
    covered: Boolean = false,
) {
    val density = LocalDensity.current
    // -sheet=full opens the sheet as the page (the Polarsteps transition).
    val sheet = remember { SheetState(initialSheet) }
    // OPENS ON YOUR OWN TREES, not on the wishlist (Hidde, 2026-08-26).
    var lane by remember { mutableStateOf(initialLane) }
    // The country chip, nil for all of them (Hidde, 2026-10-09).
    var country by remember { mutableStateOf<String?>(null) }
    var selected by remember { mutableStateOf<Tree?>(null) }
    var missionRaised by remember { mutableStateOf(false) }
    var before by remember { mutableStateOf<SheetHeight?>(null) }
    var recentre by remember { mutableIntStateOf(0) }

    // SIGNED OUT, THE PAGE KEEPS ITS SHAPE AND LOSES ITS CONTENTS (Hidde, 2026-08-29).
    val shows = signedIn
    val ownTrees = if (shows) mine.yoursOnly else emptyList()
    val byTree = remember(catalogue) { catalogue.trees.associateBy { it.id } }
    val visited = if (shows) saves.collectedAt.entries.sortedByDescending { it.value }.mapNotNull { byTree[it.key] } else emptyList()
    val wishlist = if (shows) saves.heartedAt.entries.sortedByDescending { it.value }.mapNotNull { byTree[it.key] } else emptyList()
    // The last tree of the chosen country taken off: back to All (iOS Collect.swift, build 45 walk 1).
    LaunchedEffect(wishlist.map { it.id }, lane) {
        val c = country
        if (lane == TreesLane.WANT && c != null && wishlist.none { it.country == c }) country = null
    }

    // nearestTree: the tree of ours a find of yours is placed by, worked out ONCE per find.
    // With how far off it stands, null when it is ours by id (CollectRules.placeLabel).
    val placeOf = remember(mine.version, catalogue) {
        mine.all.associate { s ->
            val own = s.treeId?.let { byTree[it] }
            val place: Pair<Tree, Double?>? = if (own != null) Pair(own, null)
                else catalogue.nearest(s.lat, s.lng, 1, 50.0).firstOrNull()?.let { Pair(it.first, it.second) }
            s.id to place
        }
    }
    val countryOfCity = remember(catalogue) {
        val m = HashMap<String, String>()
        for (t in catalogue.trees) if (t.city !in m) m[t.city] = t.country
        m
    }
    fun countryOf(i: TimelineItem): String? = when (i) {
        is TimelineItem.Ours -> i.t.country
        is TimelineItem.Mine -> placeOf[i.s.id]?.first?.country
        is TimelineItem.Sent -> countryOfCity[i.t.city]
    }
    fun cityOf(i: TimelineItem): String? = when (i) {
        is TimelineItem.Ours -> i.t.city
        is TimelineItem.Mine -> placeOf[i.s.id]?.let { CollectRules.placeLabel(it.first.city, it.second) }
        is TimelineItem.Sent -> i.t.city
    }
    // TICKED TREES ONLY (Hidde, 2026-10-10): a photograph alone does not put one of ours here.
    val timeline = run {
        val items = ArrayList<TimelineItem>()
        if (shows) {
            ownTrees.forEach { items.add(TimelineItem.Mine(it)) }
            mine.sent.forEach { items.add(TimelineItem.Sent(it)) }
            val seen = HashSet<String>()
            for ((id, at) in saves.collectedAt) {
                val t = byTree[id] ?: continue
                if (seen.add(t.id)) items.add(TimelineItem.Ours(t, at))
            }
        }
        items.sortedByDescending { it.date }
    }

    // A tapped pin (TreePlaceSheet.swift PinSelection), as on the map tab.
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
        if (sheet.height == SheetHeight.PEEK && selected != null) {
            before = null
            selected = null
        }
    }
    // Never while a page or another tab covers it: there the first Back lowered this
    // hidden sheet and the page stayed (the user walk on 16, 2026-12-16; MapTab's rule).
    BackHandler(enabled = !covered && selected != null) { selected = null }
    BackHandler(enabled = !covered && selected == null && sheet.height == SheetHeight.FULL) { sheet.height = SheetHeight.HALF }

    // centreOfYours and spanOfYours: the map opens on your collection, or where you are.
    // WHERE MOST OF YOUR TREES ARE, when they cannot all be in one view (Hidde, 2026-11-17:
    // a collection from Spain to Japan opened on empty Central Asia, the world's floor
    // zoom showing about 100 degrees across). MapFrame.densest, the iPhone's too.
    // The lane the tab opens on decides (build 45 pass 3: opened on Want to visit,
    // the map framed the collected trees, or none, and showed the saved ones off screen).
    val points = app.ancienttrees.map.MapFrame.densest(
        if (initialLane == TreesLane.WANT) wishlist.map { it.lat to it.lng }
        else visited.map { it.lat to it.lng } + ownTrees.map { it.lat to it.lng },
    )
    val centre = if (points.isEmpty()) origin else Here(points.map { it.first }.average(), points.map { it.second }.average())
    val span = if (!shows || points.isEmpty()) 3000.0 else {
        val m = maxOf(
            (points.maxOf { it.first } - points.minOf { it.first }) * 111_000,
            (points.maxOf { it.second } - points.minOf { it.second }) * 111_000 * 0.62,
        )
        maxOf(m * 1.4, 1200.0)
    }
    // FIT THE TREES THEMSELVES (TreeMap fitsTrees on the iPhone): around the centre
    // a square of the span missed trees on another continent (Hidde's collection from
    // Lisbon to Japan opened on Asia with one pin, 2026-11-17), so the box is the
    // trees' own bounds with a fifth of air on each side, never under the span's
    // 1200 m floor. Nothing yet: the 3000 m around where you are, as before.
    // ONCE PER VISIT (Hidde's recording, 2026-11-17: after the locate arrow the map
    // jumped from Asia to Norway to the Mediterranean): the frame is made when your
    // trees first arrive, never again when a reload or a lane change brings the same
    // trees back, so it does not fight the arrow or a finger.
    val frame = remember(shows, points.isEmpty()) {
        val box = if (shows && points.isNotEmpty()) {
            val loLat = points.minOf { it.first }; val hiLat = points.maxOf { it.first }
            val loLng = points.minOf { it.second }; val hiLng = points.maxOf { it.second }
            val minLat = 1200.0 / 111_320.0
            val padLat = maxOf((hiLat - loLat) * 0.2, minLat / 2)
            val padLng = maxOf((hiLng - loLng) * 0.2, minLat / 2 / kotlin.math.cos(Math.toRadians(centre.lat)).coerceAtLeast(0.01))
            ViewBox(loLat - padLat, loLng - padLng, hiLat + padLat, hiLng + padLng)
        } else {
            val dLat = span / 2 / 111_320.0
            val dLng = span / 2 / (111_320.0 * kotlin.math.cos(Math.toRadians(centre.lat))).coerceAtLeast(1.0)
            ViewBox(centre.lat - dLat, centre.lng - dLng, centre.lat + dLat, centre.lng + dLng)
        }
        MoveRequest(System.nanoTime(), box)
    }
    // A LANE SWITCH FRAMES THAT LANE'S TREES (iOS walk 2026-11-25: Collected kept
    // the map where Want to visit had left it and showed none of the collected
    // trees). AllTrails' lists reframe their map on each switch; an empty lane
    // leaves the map where it is. Only on a switch, never on a reload.
    var laneMove by remember { mutableStateOf<MoveRequest?>(null) }
    fun frameLane(to: TreesLane) {
        val pts = if (!shows) emptyList() else if (to == TreesLane.WANT) wishlist.map { it.lat to it.lng }
            else visited.map { it.lat to it.lng } + ownTrees.map { it.lat to it.lng }
        laneBox(app.ancienttrees.map.MapFrame.densest(pts))?.let { laneMove = MoveRequest(System.nanoTime(), it) }
    }
    val ownAsTrees = remember(mine.version, shows) { ownTrees.associate { s -> s.asTree().id to s } }
    val navBottom = WindowInsets.navigationBars.getBottom(density).toFloat()

    // THIS TAB'S MAP LETS GO IN THE BACKGROUND (2026-12-07, build 11: Android ended
    // the app for memory four times in five minutes on a tester's phone). A second
    // live map held ~30 MB of the ~125 MB native heap on the emulator, and
    // MapView.onLowMemory gave back only ~5 MB of it. While the app is on screen
    // nothing changes; once it leaves the screen with another tab in front, this
    // map is let go, and it is made again (framed on the lane) when the tab returns.
    val lifecycle = androidx.lifecycle.compose.LocalLifecycleOwner.current.lifecycle
    val started by lifecycle.currentStateFlow.collectAsState()
    var keepMap by remember { mutableStateOf(true) }
    val onScreen = started.isAtLeast(androidx.lifecycle.Lifecycle.State.STARTED)
    LaunchedEffect(active, onScreen) { keepMap = HiddenMap.keep(keepMap, active, onScreen) }

    Box(Modifier.fillMaxSize().background(Brand.colors.ground).testTag("collection-tab")) {
        if (keepMap) TreeMapView(
            // Ours as pins; YOUR OWN in your photograph, as the iPhone's TreeMap(mine:)
            // and our Map tab draw them (Hidde 2026-11-17: "waarom zoveel grijs").
            // THE MAP FOLLOWS THE LANE, as Collect.swift's coverMap (Hidde,
            // 2026-11-20): Collected draws your collected trees and your own,
            // Want to visit the trees you saved.
            trees = if (lane == TreesLane.WANT) wishlist else visited,
            mine = if (lane == TreesLane.WANT) emptyList() else ownTrees,
            // The tick and the bookmark on their pins, as Collect.swift's coverMap
            // (saved.collectedIds, .favouriteIds; build 45 pass 3: no corner here).
            collected = remember(visited) { visited.map { it.id }.toSet() },
            favourites = remember(wishlist) { wishlist.map { it.id }.toSet() },
            minePhoto = { path -> mine.photoBytes(path) },
            onMine = { id -> ownTrees.firstOrNull { it.id == id }?.let { selected = it.asTree() } },
            selected = selected,
            onSelect = { selected = it },
            cardAnswers = true,
            origin = centre,
            located = located,
            dot = granted,
            recentre = recentre,
            onView = {},
            moveTo = laneMove ?: frame,
            // A tapped tree's card covers its own height, as on the Map tab (2026-12-24).
            bottomCover = with(density) {
                when {
                    selected != null && sheet.height == SheetHeight.CARD -> PinTap.COVER_DP.dp.toPx()
                    sheet.height == SheetHeight.PEEK -> SheetStops.PEEK.toPx()
                    else -> sheet.halfPx
                }
            },
            modifier = Modifier.fillMaxSize().graphicsLayer { translationY = sheet.parallax() },
        )

        // The locate control rides the sheet's top edge, then the sheet closes over it.
        val place by remember {
            derivedStateOf {
                with(density) {
                    recentrePlacement(
                        coverage = sheet.points,
                        visible = sheet.screen - navBottom,
                        cardPx = SheetStops.CARD.toPx(),
                        minLift = 120.dp.toPx(),
                        gap = 12.dp.toPx(),
                        fade = 60.dp.toPx(),
                    )
                }
            }
        }
        if (!(snackUp && selected != null)) Box(Modifier.fillMaxSize().navigationBarsPadding().graphicsLayer { alpha = place.second }) {
            RecentreButton(
                onClick = { if (granted) recentre++ else onUseMyLocation() },
                modifier = Modifier
                    .align(Alignment.BottomEnd)
                    .padding(end = 12.dp)
                    .offset { IntOffset(0, -place.first.roundToInt()) },
            )
        }

        MapSheet(
            scrollTop = scrollTop,
            state = sheet,
            cardFits = selected != null,
            // A swipe up on the tapped tree's card opens it, as a tap does (2026-12-04).
            cardOpen = selected?.let { t -> {
                val own = ownAsTrees[t.id]
                if (own != null) actions.openMine(own.id) else actions.openTree(t)
            } },
            halfFits = !signedIn && selected == null,
            // Back to the map wins: the empty page's own rise, waiting its half second,
            // brought the page straight back (ButtonWalk, 2026-12-24).
            pageClose = { missionRaised = true; sheet.height = SheetHeight.HALF },
            header = {
                val t = selected
                if (t != null) {
                    val own = ownAsTrees[t.id]
                    TreePlaceHeader(
                        t, onOpen = { if (own != null) actions.openMine(own.id) else actions.openTree(t) },
                        onClose = { selected = null }, own = own, mine = mine, tab = 2,
                    )
                } else {
                    Box(Modifier.padding(horizontal = 20.dp).padding(bottom = 12.dp)) {
                        WhoYouAre(signedIn, email, mine, actions)
                    }
                }
            },
        ) {
            val t = selected
            if (t != null) {
                TreePlaceBody()
            } else {
                Column(
                    Modifier.fillMaxWidth().padding(horizontal = 20.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp),
                ) {
                    // YOUR OWN TREES COUNT AS HAVING STARTED.
                    val nothing = visited.isEmpty() && wishlist.isEmpty() && ownTrees.isEmpty() && mine.sent.isEmpty()
                    val missed = nothing && (mine.missed || saves.missed)
                    if (shows && missed) NotLoaded(actions.reload)
                    // BOTH TABS FROM THE FIRST DAY (Collect.swift; Hidde, 2026-12-23): each explains
                    // itself until it holds its first tree.
                    if (shows && !missed && (if (lane == TreesLane.SEEN) timeline.isEmpty() else wishlist.isEmpty())) {
                        // Open at full height while it is empty, once (Collect.swift mission): at half the
                        // two buttons stood under the tab bar on a small phone.
                        LaunchedEffect(Unit) {
                            if (missionRaised) return@LaunchedEffect
                            kotlinx.coroutines.delay(500)
                            if (missionRaised) return@LaunchedEffect
                            missionRaised = true
                            if (sheet.height == SheetHeight.HALF) sheet.height = SheetHeight.FULL
                        }
                    }
                    if (!shows || !missed) {
                        val lands = if (lane == TreesLane.SEEN) timeline.mapNotNull(::countryOf) else wishlist.map { it.country }
                        LanePicker(lane, filter = { m ->
                            if (shows) CountryFilter(countriesOf(lands), if (lane == TreesLane.SEEN) timeline.size else wishlist.size, country, m) { country = it }
                        }) {
                            if (it != lane) frameLane(it)
                            lane = it
                            country = null
                        }
                        LaneContent(
                            lane = lane,
                            shows = shows,
                            timeline = timeline,
                            wishlist = wishlist,
                            country = country,
                                            countryOf = ::countryOf,
                            cityOf = ::cityOf,
                            mine = mine,
                            actions = actions,
                            mission = { Mission(lane == TreesLane.WANT, catalogue, origin, saves, mine, actions) },
                        )
                    }
                    Spacer(Modifier.height(24.dp))
                }
            }
        }

        // POLARSTEPS' GEAR: it never leaves, and fills in as the list becomes the page.
        // THE BELL BESIDE THE GEAR (Hidde, 2026-11-26: "de notificatiebutton die nu op
        // feed staat ... naast de instellingenknop bij My Trees"), 12 apart, one disc size.
        androidx.compose.foundation.layout.Row(
            horizontalArrangement = Arrangement.spacedBy(12.dp),
            modifier = Modifier.align(Alignment.TopEnd).statusBarsPadding().padding(top = (12f * (1f - sheet.pageProgress)).dp, end = 16.dp),
        ) {
            actions.bell()
            SettingsGear(sheet.pageProgress, actions.settings)
        } // under the status bar with 10 of air over the map, the full sheets' rule (Sheet.kt): flush against Android's thin bar it read too high (Hidde, 2026-11-17); the air goes as the sheet becomes the page, where Find people stands right under the gear
    }
}

@Composable
private fun SettingsGear(progress: Float, onClick: () -> Unit, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    val label = stringResource(R.string.mt_settings)
    Box(
        modifier
            // HeaderDisc's 44, edge and shadow (Hidde, 2026-11-26: the gear and the
            // bell beside it one disc, as on the Feed and on the iPhone).
            .size(44.dp)
            .shadow(2.dp, CircleShape, ambientColor = androidx.compose.ui.graphics.Color.Black.copy(alpha = 0.06f), spotColor = androidx.compose.ui.graphics.Color.Black.copy(alpha = 0.06f))
            .clip(CircleShape)
            .clickable(role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.surface, CircleShape)
            .border(1.dp, brand.hairline, CircleShape)
            .semantics { contentDescription = label }
            .testTag("mytrees-settings"),
        contentAlignment = Alignment.Center,
    ) {
        Icon(Sym.SettingsMedium, null, tint = brand.ink, modifier = Modifier.size(24.dp).graphicsLayer { alpha = 1f - progress })
        Icon(Sym.SettingsFillMedium, null, tint = brand.ink, modifier = Modifier.size(24.dp).graphicsLayer { alpha = progress })
    }
}

// MARK: - the header (whoYouAre, whoRow)

/**
 * Your profile as the server holds it (account/Profiles.kt) and whether the
 * early-adopter tag shows, provided by MainActivity; the demo seed's MyProfile
 * stands in when nothing is provided.
 */
class MyHeader(
    val profiles: app.ancienttrees.account.Profiles,
    val earlyAdopter: Boolean,
    val openPlace: (slug: String, name: String) -> Unit,
)

val LocalMyHeader = androidx.compose.runtime.staticCompositionLocalOf<MyHeader?> { null }

@Composable
private fun WhoYouAre(signedIn: Boolean, email: String?, mine: MyTrees, actions: MyTreesActions) {
    val header = LocalMyHeader.current
    val p = header?.profiles
    // YOUR TAGS ON THEIR OWN ROW, under the whole header (Collect.swift whoYouAre, spacing 12).
    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
        WhoRow(signedIn, email, mine, actions, p)
        if (signedIn) actions.stats()
        val places = p?.myPlaces.orEmpty()
        val early = header?.earlyAdopter == true
        if (signedIn && (places.isNotEmpty() || early)) {
            TagLine(places, early) { a -> header?.openPlace?.invoke(a.placeSlug, a.placeName) }
        }
    }
}

@Composable
private fun WhoRow(signedIn: Boolean, email: String?, mine: MyTrees, actions: MyTreesActions, p: app.ancienttrees.account.Profiles?) {
    val brand = Brand.colors
    val demo = mine.profile
    val me = if (p != null) {
        MyProfileView(
            p.me?.displayName?.takeIf { it.isNotEmpty() } ?: demo?.displayName,
            p.me?.avatarUrl ?: demo?.avatarUrl,
            p.myCountry ?: demo?.country,
            if (p.me != null || demo == null) p.followers else demo.followers,
            if (p.me != null || demo == null) p.following else demo.following,
        )
    } else {
        demo?.let { MyProfileView(it.displayName, it.avatarUrl, it.country, it.followers, it.following) }
    }
    val tap = remember { MutableInteractionSource() }
    Row(verticalAlignment = Alignment.CenterVertically) {
        Row(Modifier.weight(1f), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            // THE PHOTO OPENS THE SAME EDITOR AS THE NAME (Hidde, 2026-09-27).
            val photoLabel = stringResource(if (signedIn) R.string.mt_change_photo else R.string.sign_in)
            Box(
                Modifier
                    .size(60.dp)
                    .clip(CircleShape)
                    .background(brand.moss.copy(alpha = 0.12f))
                    .clickable(interactionSource = tap, indication = androidx.compose.foundation.LocalIndication.current, role = Role.Button) {
                        if (signedIn) actions.editProfile() else actions.signIn()
                    }
                    .semantics { contentDescription = photoLabel },
                contentAlignment = Alignment.Center,
            ) {
                val avatar = if (signedIn) me?.avatarUrl else null
                val initial = if (signedIn) app.ancienttrees.account.Profiles.myInitial(me?.displayName, email) else null
                when {
                    avatar != null -> RemoteImage(avatar, null, Modifier.fillMaxSize(), placeholder = false)
                    initial != null -> Text(
                        initial,
                        fontFamily = BrandFace,
                        fontWeight = FontWeight.Black,
                        fontSize = 24.sp,
                        color = brand.moss,
                    )
                    else -> Icon(Sym.PersonFill, null, tint = brand.moss.copy(alpha = 0.6f), modifier = Modifier.size(28.dp))
                }
            }
            Column {
                // The name row stands above the counts: their 44 tap frame reaches 12
                // up into it, and Compose leaves a covered part out of a node's
                // accessibility box, which cut the flag in half for TalkBack and the
                // spacing check (iPhone: the whole 20 flag).
                Row(Modifier.zIndex(1f), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    val name = if (signedIn) {
                        me?.displayName ?: email?.substringBefore("@") ?: stringResource(R.string.mt_your_trees)
                    } else {
                        stringResource(R.string.mt_your_trees)
                    }
                    val nameLabel = stringResource(if (signedIn) R.string.mt_edit_profile else R.string.sign_in)
                    Text(
                        name,
                        fontFamily = BrandFace,
                        fontWeight = FontWeight.Bold,
                        fontSize = 22.sp,
                        lineHeight = 26.sp,
                        color = brand.ink,
                        maxLines = 2,
                        overflow = TextOverflow.Ellipsis,
                        // Collect.swift: a 44 frame to hit, .padding(.vertical, -8) to lay
                        // out, the name centred in it. Laid out at its own 26 the counts
                        // and badges below sat higher than on the iPhone.
                        modifier = Modifier
                            .weight(1f, fill = false)
                            .layout { m, c ->
                                val p = m.measure(c)
                                // Only the air round the words may go: two lines, or big
                                // letters, fill the 44 and ran into the counts below
                                // (a long name at 1.3 on a small phone, 2026-12-16).
                                val t = if (p.height > 44.dp.roundToPx()) 0
                                else minOf(8.dp.roundToPx(), ((44.dp.toPx() - 26.sp.toPx()) / 2).toInt()).coerceAtLeast(0)
                                layout(p.width, (p.height - 2 * t).coerceAtLeast(0)) { p.place(0, -t) }
                            }
                            .widthIn(min = 44.dp)
                            .heightIn(min = 44.dp)
                            .wrapContentHeight(Alignment.CenterVertically)
                            .clickable(interactionSource = tap, indication = androidx.compose.foundation.LocalIndication.current, role = Role.Button) {
                                if (signedIn) actions.editProfile() else actions.signIn()
                            }
                            .semantics { contentDescription = nameLabel },
                    )
                    // YOUR FLAG AFTER YOUR NAME, Polarsteps' round flag (Hidde, 2026-10-16).
                    // THE FLAG OPENS THE SAME EDITOR as the photo and the name
                    // (Hidde, 2026-11-22: "of de vlag"; Collect.swift): 44 to hit,
                    // its own 20 to lay out, as the name above.
                    if (signedIn) me?.country?.let { code ->
                        val flagLabel = stringResource(R.string.mt_edit_profile)
                        Box(
                            Modifier
                                .layout { m, c ->
                                    val p = m.measure(c)
                                    // Its 44 takes no room either way, so it stands as close to the
                                    // name as on anybody's profile (Hidde, 2026-12-23).
                                    val t = 12.dp.roundToPx()
                                    layout((p.width - 2 * t).coerceAtLeast(0), (p.height - 2 * t).coerceAtLeast(0)) { p.place(-t, -t) }
                                }
                                .widthIn(min = 44.dp)
                                .heightIn(min = 44.dp)
                                .clickable(role = Role.Button) { actions.editProfile() }
                                .semantics { contentDescription = flagLabel },
                            contentAlignment = Alignment.Center,
                        ) { CountryFlag(code) }
                    }
                }
                if (signedIn) {
                    Row(horizontalArrangement = Arrangement.spacedBy(14.dp)) {
                        Count(me?.followers ?: 0, androidx.compose.ui.res.pluralStringResource(R.plurals.mt_followers, me?.followers ?: 0)) { actions.followList(true) }
                        Count(me?.following ?: 0, stringResource(R.string.mt_following)) { actions.followList(false) }
                    }
                }
                // Signed out, no line here (Collect.swift, 2026-12-03): the lane below says it.
            }
        }
        // NO FIND PEOPLE DISC (Hidde, 2026-11-30; Collect.swift): it stood under the
        // gear once the sheet was the page. Find people is on the Feed, and your own
        // Followers and Following carry its field (People.kt `searchable`).
    }
}

private data class MyProfileView(val displayName: String?, val avatarUrl: String?, val country: String?, val followers: Int, val following: Int)

/** "12 followers": the number in ink and semibold, the word soft, 44 to hit. */
@Composable
private fun Count(n: Int, word: String, onClick: () -> Unit) {
    val brand = Brand.colors
    Text(
        buildAnnotatedString {
            withStyle(SpanStyle(fontWeight = FontWeight.SemiBold, color = brand.ink)) { append("$n") }
            append(" $word")
        },
        fontSize = 15.sp,
        color = brand.inkSoft,
        maxLines = 1,
        // Collect.swift: .frame(minHeight: 44) to hit, .padding(.vertical, -12) to
        // lay out, so the counts take 20 and the badges follow close under them.
        // At 30 everything below sat 10 lower than on the iPhone.
        modifier = Modifier
            .layout { m, c ->
                val p = m.measure(c)
                val t = minOf(12.dp.roundToPx(), ((44.dp.toPx() - 18.sp.toPx()) / 2).toInt()).coerceAtLeast(0)
                layout(p.width, (p.height - 2 * t).coerceAtLeast(0)) { p.place(0, -t) }
            }
            .heightIn(min = 44.dp)
            .wrapContentHeight(Alignment.CenterVertically)
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, role = Role.Button, onClick = onClick),
    )
}

// MARK: - the lanes

/** lanePicker: underlined tabs on the page's left edge, plain words, no counts. */
@Composable
private fun LanePicker(lane: TreesLane, filter: @Composable (Modifier) -> Unit, onPick: (TreesLane) -> Unit) {
    val brand = Brand.colors
    Box(Modifier.fillMaxWidth()) {
        Box(Modifier.align(Alignment.BottomStart).fillMaxWidth().height(1.dp).background(brand.hairline))
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(24.dp)) {
            LaneTab(stringResource(R.string.mt_collected), lane == TreesLane.SEEN) { onPick(TreesLane.SEEN) }
            LaneTab(stringResource(R.string.want_to_visit), lane == TreesLane.WANT) { onPick(TreesLane.WANT) }
            Box(Modifier.weight(1f), contentAlignment = Alignment.CenterEnd) { filter(Modifier) }
        }
    }
}

@Composable
private fun LaneTab(title: String, on: Boolean, onClick: () -> Unit) {
    val brand = Brand.colors
    val moss = brand.moss
    Text(
        title,
        fontSize = 16.sp,
        fontWeight = FontWeight.SemiBold,
        color = if (on) brand.ink else brand.inkSoft,
        maxLines = 1,
        modifier = Modifier
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, role = Role.Tab, onClick = onClick)
            .semantics { selected = on }
            // The 2 point moss line under the chosen word, on the hairline.
            .drawBehind { if (on) drawRect(moss, Offset(0f, size.height - 2.dp.toPx()), Size(size.width, 2.dp.toPx())) }
            .padding(vertical = 12.dp),
    )
}

@Composable
private fun LaneContent(
    lane: TreesLane,
    shows: Boolean,
    timeline: List<TimelineItem>,
    wishlist: List<Tree>,
    country: String?,
    countryOf: (TimelineItem) -> String?,
    cityOf: (TimelineItem) -> String?,
    mine: MyTrees,
    actions: MyTreesActions,
    mission: @Composable () -> Unit,
) {
    Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        if (!shows) {
            SignedOutLane(lane, actions)
            return@Column
        }
        val shots = mine.newestShotByTree
        if (lane == TreesLane.SEEN) {
            val shown = if (country == null) timeline else timeline.filter { countryOf(it) == country }
            if (timeline.isEmpty()) {
                mission()
            } else {
                // THREE ACROSS, Instagram's profile grid, Discover's rounded tiles.
                val add: List<@Composable () -> Unit> =
                    if (showsAddTile(timeline.size, country)) listOf { AddTile(actions.addTree) } else emptyList()
                Grid(Modifier.padding(top = 2.dp), shown.map<TimelineItem, @Composable () -> Unit> { item ->
                    @Composable {
                        when (item) {
                            is TimelineItem.Mine -> CollectedTile(cityOf(item)?.let(PlaceShown::name), Modifier.clickable { actions.openMine(item.s.id) }.testTag("mine-tile"), pending = item.s.awaitsLook) {
                                OwnPhoto(item.s, mine, Modifier.fillMaxSize(), maxSide = 480) { Named(item.s.name) }
                            }
                            // A tip sent through the website's form, not yet answered (Submission.Sent.status .sent on iOS).
                            is TimelineItem.Sent -> CollectedTile(PlaceShown.name(item.t.city), pending = item.t.outcome !in setOf("changed", "holds", "open_question")) { Named(item.t.title) }
                            is TimelineItem.Ours -> CollectedTile(item.t.shownCity, Modifier.clickable { actions.openTree(item.t) }.semantics { contentDescription = item.t.shownName }, approved = item.t.id in mine.approved) {
                                OursPicture(item.t, shots[item.t.id], mine)
                            }
                        }
                    }
                } + add)
            }
        } else {
            val list = wishlist.filter { country == null || it.country == country }
            if (list.isEmpty()) {
                mission()
            } else {
                // THE SAME GRID as Collected (Hidde, 2026-10-09).
                val tiles: List<@Composable () -> Unit> = list.map { t ->
                    @Composable {
                        Box {
                            CollectedTile(t.shownCity, Modifier.clickable { actions.openTree(t) }.semantics { contentDescription = t.shownName }) {
                                OursPicture(t, shots[t.id], mine)
                            }
                            // THE FILLED BOOKMARK, top right as on every card (Hidde, 2026-11-29:
                            // "Ja, bouw optie 1"; iOS Collect.swift): one tap takes the tree off
                            // the list, as AllTrails' filled save and Airbnb's heart do.
                            Box(Modifier.align(Alignment.TopEnd).padding(6.dp)) { SaveMark(t, onPhoto = true) }
                        }
                    }
                }
                // A SHORT LIST STILL INVITES MORE (Hidde, 2026-10-12): ghost tiles finish the row.
                val ghosts: List<@Composable () -> Unit> =
                    if (country == null && list.size < 3) List(3 - list.size) { @Composable { WantGhost(Modifier.clip(TILE)) } } else emptyList()
                Grid(Modifier, tiles + ghosts)
                if (country == null && list.size < 3) WantInvite(actions.showMap)
            }
        }
    }
}

private val TILE = RoundedCornerShape(12.dp)

/** LazyVGrid, three flexible columns 6 apart, in a list that already scrolls. */
@Composable
private fun Grid(modifier: Modifier, tiles: List<@Composable () -> Unit>) {
    Column(modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(6.dp)) {
        for (row in tiles.chunked(3)) {
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                for (tile in row) Box(Modifier.weight(1f)) { tile() }
                repeat(3 - row.size) { Spacer(Modifier.weight(1f)) }
            }
        }
    }
}

/** CollectedTile: a photograph in a 3:4 tile, its city on a tag, nothing else. */
@Composable
private fun CollectedTile(shownCity: String?, modifier: Modifier = Modifier, approved: Boolean = false, pending: Boolean = false, picture: @Composable () -> Unit) {
    Box(
        Modifier
            .fillMaxWidth()
            .aspectRatio(3f / 4f)
            .clip(TILE)
            .then(modifier),
    ) {
        picture()
        if (!shownCity.isNullOrEmpty()) TagPill(shownCity, Modifier.align(Alignment.BottomStart).padding(6.dp))
        // A tree you added that we took into the map (Hidde, 2026-11-12).
        if (approved) FirstFindPill(Modifier.align(Alignment.TopStart).padding(6.dp))
        else if (pending) PendingPill(Modifier.align(Alignment.TopStart).padding(6.dp))
    }
}

/** CollectedTile.swift's PendingPill: the city tag's size, white ground, quiet ink (Hidde, 2026-12-14). */
@Composable
private fun PendingPill(modifier: Modifier = Modifier) {
    val brand = Brand.colors
    Text(
        stringResource(R.string.ot_pending),
        fontSize = 10.sp,
        fontWeight = FontWeight.SemiBold,
        color = brand.inkSoft,
        maxLines = 1,
        modifier = modifier.background(brand.surface, RoundedCornerShape(50)).padding(horizontal = 7.dp, vertical = 3.dp),
    )
}

/** A tree of ours: your newest photograph of it, else ours, else its name. */
@Composable
private fun OursPicture(t: Tree, ownShot: OwnSighting?, mine: MyTrees) {
    val brand = Brand.colors
    when {
        ownShot != null -> OwnPhoto(ownShot, mine, Modifier.fillMaxSize(), maxSide = 480) { Box(Modifier.fillMaxSize().background(brand.surfaceMuted)) }
        t.photo != null -> RemoteImage(t.photo.card, null, Modifier.fillMaxSize(), fallback = { Box(Modifier.fillMaxSize().background(brand.surfaceMuted)) })
        else -> Named(t.shownName)
    }
}

/** A tree with no photograph still gets its square: its name on the muted ground. */
@Composable
private fun Named(name: String) {
    val brand = Brand.colors
    Box(Modifier.fillMaxSize().background(brand.surfaceMuted).padding(start = 8.dp, end = 8.dp, top = 44.dp, bottom = 34.dp), contentAlignment = Alignment.Center) {
        Text(
            name,
            fontFamily = BrandFace,
            fontWeight = FontWeight.Bold,
            fontSize = 12.sp,
            color = brand.inkSoft,
            textAlign = TextAlign.Center,
            maxLines = 4,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

/** wantGhost: one empty tile in the grid's shape, a wash of ink and a bookmark. */
@Composable
private fun WantGhost(modifier: Modifier = Modifier, mark: Boolean = true) {
    val brand = Brand.colors
    Box(modifier.fillMaxWidth().aspectRatio(3f / 4f).background(brand.ink.copy(alpha = 0.06f)), contentAlignment = Alignment.Center) {
        if (mark) Icon(Sym.Bookmark, null, tint = brand.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(26.dp))
    }
}

/** showsAddTile: one or two trees, every country shown; none has the page's two buttons, from three the row is full. */
internal fun showsAddTile(collected: Int, country: String?): Boolean = country == null && collected in 1..2

/**
 * addTile: a short Collected row ends in "Add a tree" (Hidde, 2026-12-17: "Ja, bouw
 * het"; Collect.swift). wantGhost's tile, opening what the camera disc opens.
 */
@Composable
private fun AddTile(add: () -> Unit) {
    val brand = Brand.colors
    Column(
        Modifier.fillMaxWidth().aspectRatio(3f / 4f).clip(TILE).background(brand.ink.copy(alpha = 0.06f))
            .clickable(role = Role.Button, onClick = add).testTag("mytrees-add-tile").padding(8.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterVertically),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Icon(Sym.Add, null, tint = brand.moss, modifier = Modifier.size(26.dp))
        Text(stringResource(R.string.cf_add_tree), fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, textAlign = TextAlign.Center)
    }
}

/** wantInvite: "Find trees near you", bordered, 50 high, to the map tab. */
@Composable
private fun WantInvite(showMap: () -> Unit) {
    val brand = Brand.colors
    Row(
        Modifier
            .fillMaxWidth()
            .height(50.dp)
            .clip(RoundedCornerShape(12.dp))
            .background(brand.surface)
            .border(1.dp, brand.ink.copy(alpha = 0.22f), RoundedCornerShape(12.dp))
            .clickable(role = Role.Button, onClick = showMap),
        horizontalArrangement = Arrangement.Center,
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Icon(Sym.Map, null, tint = brand.ink, modifier = Modifier.size(18.dp))
        Spacer(Modifier.width(8.dp))
        Text(stringResource(R.string.discover_find_near), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink)
    }
}

/** signedOutLane: what the lane is FOR, and the one green control that opens it. */
@Composable
private fun SignedOutLane(lane: TreesLane, actions: MyTreesActions) {
    val brand = Brand.colors
    Column(Modifier.padding(top = 4.dp).padding(bottom = TabBar.floatDepth), verticalArrangement = Arrangement.spacedBy(14.dp)) {
        Text(
            stringResource(if (lane == TreesLane.WANT) R.string.discover_want_signin else R.string.mt_no_trees_body),
            fontSize = 15.sp,
            color = brand.inkSoft,
        )
        // Collected: the two ways in, each asking for the account first
        // (Collect.swift addPair, 2026-12-03); Want to visit keeps Sign in.
        if (lane == TreesLane.WANT) Box(
            Modifier
                .fillMaxWidth()
                .height(48.dp)
                .clip(CircleShape)
                .clickable(role = Role.Button, onClick = actions.signIn)
                // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
                .background(brand.moss, CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            Text(stringResource(R.string.sign_in), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.surface)
        } else AddPair(actions)
    }
}

/** Collect.swift addPair: two small ways in, side by side (Hidde, 2026-12-22: "2 kleine knoppen"), each opening its picker straight away. */
@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
@Composable
private fun AddPair(actions: MyTreesActions, centred: Boolean = false) {
    androidx.compose.foundation.layout.FlowRow(
        horizontalArrangement = Arrangement.spacedBy(10.dp, if (centred) Alignment.CenterHorizontally else Alignment.Start),
        verticalArrangement = Arrangement.spacedBy(10.dp),
        modifier = Modifier.fillMaxWidth(),
    ) {
        AddButton(stringResource(R.string.mt_camera), Sym.PhotoCamera, "mytrees-add-camera") { actions.addPhoto(false) }
        AddButton(stringResource(R.string.mt_your_photos), Sym.PhotoLibrary, "mytrees-add-library") { actions.addPhoto(true) }
    }
}

@Composable
private fun AddButton(title: String, icon: androidx.compose.ui.graphics.vector.ImageVector, tag: String, tap: () -> Unit) {
    val brand = Brand.colors
    Row(
        Modifier
            .heightIn(min = 48.dp)
            .clip(CircleShape)
            .background(brand.creamDark)
            .clickable(role = Role.Button, onClick = tap)
            .padding(horizontal = 18.dp)
            .testTag(tag),
        horizontalArrangement = Arrangement.spacedBy(11.5.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Icon(icon, null, tint = brand.ink, modifier = Modifier.size(20.dp))
        Text(title, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 1)
    }
}

// MARK: - day zero: a mission, not a score

/** Your trees could not be read, which says nothing about how many there are. */
@Composable
private fun NotLoaded(retry: () -> Unit) {
    val brand = Brand.colors
    Column(Modifier.testTag("mytrees-not-loaded"), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text(stringResource(R.string.mt_not_loaded), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 24.sp, color = brand.ink)
        Text(stringResource(R.string.mt_not_loaded_body), fontSize = 15.sp, color = brand.inkSoft)
        Box(Modifier.padding(top = 6.dp)) { SheetButtonView(SheetButton(stringResource(R.string.mt_try_again), SheetKind.SECONDARY) { retry() }) }
    }
}

/** Three real trees near you, fanned: what a collection looks like (Collect.swift sampleCollection). */
@Composable
private fun SampleCollection(trees: List<Tree>, mine: MyTrees, want: Boolean) {
    if (trees.size < 3) return
    val brand = Brand.colors
    Box(Modifier.fillMaxWidth().height(224.dp).clearAndSetSemantics {}, contentAlignment = Alignment.TopCenter) {
        for (i in listOf(0, 2, 1)) {
            val side = i - 1
            Box(
                Modifier
                    .offset(x = (side * 92).dp, y = (8 + 16 + kotlin.math.abs(side) * 14).dp)
                    .width(118.dp)
                    .rotate(side * 9f)
                    .shadow(8.dp, TILE),
            ) {
                CollectedTile(if (i == 1) trees[i].shownCity else null) { OursPicture(trees[i], null, mine) }
                // The button they will meet on every photograph (SaveMark).
                if (i == 1 && want) Box(Modifier.align(Alignment.TopEnd).padding(8.dp)) { SaveDisc(true) }
                else if (i == 1) Icon(Sym.VerifiedFill, null, tint = brand.moss, modifier = Modifier.align(Alignment.TopEnd).padding(6.dp).size(30.dp)
                    .drawBehind { drawCircle(Color.White, radius = size.minDimension * 0.3f) })
            }
        }
    }
}

/** Day zero: what a collection is and the two ways to start it (Collect.swift mission, 2026-12-22). */
@Composable
private fun Mission(want: Boolean, catalogue: Catalogue, origin: Here, saves: Saves, mine: MyTrees, actions: MyTreesActions) {
    val brand = Brand.colors
    val sample = remember(catalogue, origin) {
        catalogue.trees.asSequence()
            .filter { it.id !in saves.hearts && it.id !in saves.collected && it.photo != null }
            .sortedBy { Geo.km(origin.lat, origin.lng, it.lat, it.lng) }.take(6).toList()
    }.let { if (want && it.size == 6) it.takeLast(3) else it.take(3) }
    Column(Modifier.fillMaxWidth().testTag(if (want) "want-mission" else "collect-mission"), horizontalAlignment = Alignment.CenterHorizontally) {
        SampleCollection(sample, mine, want)
        Text(stringResource(if (want) R.string.mt_want_title else R.string.mt_no_trees), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 24.sp, lineHeight = 29.sp, color = brand.ink, textAlign = TextAlign.Center)
        Text(stringResource(if (want) R.string.mt_want_body else R.string.mt_collect_body), fontSize = 15.sp, color = brand.inkSoft, textAlign = TextAlign.Center,
            modifier = Modifier.padding(top = 8.dp).padding(horizontal = 24.dp))
        Box(Modifier.padding(top = 20.dp)) { if (want) WantInvite(actions.showMap) else AddPair(actions, centred = true) }
    }
}

// MARK: - your own photographs (OwnThumb)

// 64 MB, and every picture at its tile's size (below): at 24 MB with pictures up to
// 1800 px two fitted, so every chip on My trees fetched the grid again (2026-11-17).
private val ownPhotos = object : LruCache<String, Bitmap>(64 * 1024 * 1024) {
    override fun sizeOf(key: String, value: Bitmap) = value.byteCount
}

/** Android asks for memory back (MainActivity.onTrimMemory, 2026-12-08): your own
 *  photographs go as the rest of the pictures do (keepAfterTrim); they come back
 *  from the account when looked at again. */
object OwnPhotoMemory {
    fun trim(level: Int) = ownPhotos.trimToSize(keepAfterTrim(level, ownPhotos.size()))
    /** A new photograph took this file's name: the old picture must not show for it. */
    fun forget(path: String) { for (side in OWN_SIDES) ownPhotos.remove("$path@$side") }
}

/**
 * OwnThumb: one of your own photographs, fetched with your token and decoded off
 * the main thread; the tile is drawn at once on the muted ground and the picture
 * arrives a moment later. Memory only (hard rule 11).
 */
@Composable
fun OwnPhoto(s: OwnSighting, mine: MyTrees, modifier: Modifier = Modifier, maxSide: Int = 900, onShape: (Float) -> Unit = {}, none: @Composable () -> Unit) {
    val brand = Brand.colors
    s.demo?.let {
        StandIn(it, modifier)
        return
    }
    val path = s.photo
    if (path == null) {
        Box(modifier) { none() }
        return
    }
    // A TILE TAKES THE SHARED SMALL COPY FIRST (Hidde, 2026-11-17: My trees "duurt erg
    // lang bij een open, bij iOS nooit"): every sighting is shared from the start, so
    // its 600 px copy is public, and RemoteImage keeps it in the photo cache on the
    // phone; the full private photograph, fetched with your token, only when the
    // small copy is not made yet. The iPhone reads its own files off the phone.
    if (maxSide <= 600) {
        val shared = app.ancienttrees.account.Supa.URL_BASE + "/storage/v1/object/public/shared-sightings/" +
            path.split("/").joinToString("/") { java.net.URLEncoder.encode(it, "UTF-8").replace("+", "%20") }
        val thumb = shared.replace("/object/public/shared-sightings/", "/object/public/shared-thumbs/")
        val key = "$path@$maxSide"
        val picture by produceState(ownPhotos.get(key), key) {
            value = ownPhotos.get(key)
            if (value == null) {
                value = (ImageStore.image(thumb, urgent = true) ?: ImageStore.image(shared, urgent = true))
                    ?.also { ownPhotos.put(key, it) }
            }
        }
        var shared404 by remember(key) { mutableStateOf(false) }
        LaunchedEffect(key) {
            // Neither public copy answered within a few seconds: the private photograph.
            kotlinx.coroutines.delay(4000)
            if (picture == null) shared404 = true
        }
        val b = picture
        when {
            b != null -> Image(b.asImageBitmap(), null, contentScale = ContentScale.Crop, modifier = modifier)
            shared404 -> PrivatePhoto(path, mine, modifier, maxSide)
            else -> Box(modifier.background(brand.surfaceMuted))
        }
        return
    }
    PrivatePhoto(path, mine, modifier, maxSide, onShape)
}

/**
 * The photograph you just saved, kept for its own page: it was fetched back from the
 * network after Save, so the page you land on opened grey (2026-12-24). The iPhone
 * reads its own file.
 */
/** What a photograph of yours is as wide as it is high, from any size already in memory. */
internal fun ownPhotoShape(path: String?): Float? =
    path?.let { p -> OWN_SIDES.firstNotNullOfOrNull { ownPhotos.get("$p@$it") } }?.let { it.width.toFloat() / it.height }

private val OWN_SIDES = listOf(1600, 1200, 900, 600, 480, 300)

/**
 * The hero of your own photograph (TreeDetail.swift heroFrame): 3:2 for a wide one, its own
 * shape below that, never narrower than 4:5. Width over height; null until it is known.
 */
fun ownHeroShape(shape: Float?): Float? = shape?.let { if (it >= 1.4f) 1.5f else maxOf(it, 0.8f) }

internal fun keepOwnPhoto(path: String, bitmap: Bitmap) {
    ownPhotos.put("$path@1600", bitmap)
}

/** Your photograph from the private bucket, with your token, decoded to [maxSide]. */
@Composable
private fun PrivatePhoto(path: String, mine: MyTrees, modifier: Modifier, maxSide: Int, onShape: (Float) -> Unit = {}) {
    val brand = Brand.colors
    val key = "$path@$maxSide"
    val bitmap by produceState(ownPhotos.get(key), key) {
        // A REUSED TILE NEVER KEEPS THE PREVIOUS TREE'S PICTURE (RemoteImage's rule):
        // produceState keeps its value across a new key, so a country chip or a removed
        // tree left every slot showing the photograph that stood there before (Hidde
        // on his Samsung, 2026-11-17: "het ververst niet op de landfilters").
        value = ownPhotos.get(key)
        if (value == null) {
            val bytes = mine.photoBytes(path)
            value = bytes?.let { b ->
                withContext(Dispatchers.Default) {
                    val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
                    BitmapFactory.decodeByteArray(b, 0, b.size, bounds)
                    var sample = 1
                    while (maxOf(bounds.outWidth, bounds.outHeight) / (sample * 2) >= maxSide) sample *= 2
                    val decoded = BitmapFactory.decodeByteArray(b, 0, b.size, BitmapFactory.Options().apply { inSampleSize = sample })
                        ?: return@withContext null
                    // Then exactly to maxSide on its long side, so the cache holds tiles,
                    // not photographs.
                    val side = maxOf(decoded.width, decoded.height)
                    if (side <= maxSide) decoded else {
                        val k = maxSide.toFloat() / side
                        Bitmap.createScaledBitmap(decoded, (decoded.width * k).toInt().coerceAtLeast(1), (decoded.height * k).toInt().coerceAtLeast(1), true)
                            .also { if (it !== decoded) decoded.recycle() }
                    }
                }
            }?.also { ownPhotos.put(key, it) }
        }
    }
    val b = bitmap
    LaunchedEffect(b) { if (b != null) onShape(b.width.toFloat() / b.height) }
    if (b != null) {
        Image(b.asImageBitmap(), null, contentScale = ContentScale.Crop, modifier = modifier)
    } else {
        Box(modifier.background(brand.surfaceMuted))
    }
}

/** Sightings.stand_in: the drawn photograph -mine-demo uses, sky, crown and trunk. */
@Composable
private fun StandIn(i: Int, modifier: Modifier) {
    Canvas(modifier) {
        // The 600 by 800 drawing, filled into the frame as a photograph would be.
        val scale = maxOf(size.width / 600f, size.height / 800f)
        val dx = (size.width - 600f * scale) / 2
        val dy = (size.height - 800f * scale) / 2
        fun x(v: Float) = dx + v * scale
        fun y(v: Float) = dy + v * scale
        drawRect(if (i == 0) Color(0.72f, 0.83f, 0.90f) else Color(0.86f, 0.87f, 0.80f))
        drawOval(Color(0.29f, 0.42f, 0.20f), Offset(x(-60f), y(60f)), Size(720f * scale, 520f * scale))
        drawRect(Color(0.36f, 0.27f, 0.19f), Offset(x(265f), y(460f)), Size(70f * scale, 340f * scale))
    }
}

/**
 * Collect.swift laneRegion: the box that holds every tree of a lane with a margin,
 * at least a few streets wide for a single tree; null for an empty lane, which
 * keeps the map where it is. Pure, for the test.
 */
internal fun laneBox(points: List<Pair<Double, Double>>): app.ancienttrees.feed.ViewBox? {
    if (points.isEmpty()) return null
    val loLat = points.minOf { it.first }; val hiLat = points.maxOf { it.first }
    val loLng = points.minOf { it.second }; val hiLng = points.maxOf { it.second }
    val dLat = maxOf((hiLat - loLat) * 1.4, 0.02) / 2
    val dLng = maxOf((hiLng - loLng) * 1.4, 0.02) / 2
    val cLat = (loLat + hiLat) / 2; val cLng = (loLng + hiLng) / 2
    return app.ancienttrees.feed.ViewBox(cLat - dLat, cLng - dLng, cLat + dLat, cLng + dLng)
}
