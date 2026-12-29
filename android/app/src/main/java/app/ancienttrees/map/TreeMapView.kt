// The map, on MapLibre, the same engine, style file and tiles as the iPhone and
// the website. Every tree is one feature in a plain source and MapLibre places the
// pins: a symbol layer that may not overlap drops a pin whose box meets one already
// placed, and the dot layer underneath shows where it stood, so no tree is ever gone
// and a tap always opens the tree. Never MapLibre's own clustering.

package app.ancienttrees.map

import app.ancienttrees.ui.Sym

import android.annotation.SuppressLint
import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.PointF
import android.graphics.RectF
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.viewinterop.AndroidView
import androidx.compose.ui.graphics.asAndroidPath
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.ViewBox
import org.maplibre.android.MapLibre
import org.maplibre.android.location.LocationComponentActivationOptions
import org.maplibre.android.location.modes.CameraMode
import org.maplibre.android.location.modes.RenderMode
import org.maplibre.android.camera.CameraUpdateFactory
import org.maplibre.android.geometry.LatLng
import org.maplibre.android.geometry.LatLngBounds
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.ln
import org.maplibre.android.maps.MapLibreMap
import org.maplibre.android.maps.MapLibreMapOptions
import androidx.compose.ui.graphics.toArgb
import org.maplibre.android.maps.MapView
import org.maplibre.android.maps.Style
import org.maplibre.android.style.expressions.Expression
import org.maplibre.android.style.layers.Property
import org.maplibre.android.style.layers.PropertyFactory
import org.maplibre.android.style.layers.SymbolLayer
import org.maplibre.android.style.sources.GeoJsonSource
import org.maplibre.geojson.Feature
import org.maplibre.geojson.FeatureCollection
import org.maplibre.geojson.Point

internal const val STYLE_LIGHT = "https://ancienttrees.app/assets/map-style.json"
internal const val STYLE_DARK = "https://ancienttrees.app/assets/map-style-dark.json"
private const val SOURCE = "at-trees"
private const val LAYER_MINI = "at-mini"
private const val LAYER_DOTS = "at-dots"
private const val DOT_ICON = "at-dot"
private const val MINI_ICON = "at-dot-mini"
private const val LAYER_PINS = "at-pins"
private const val LAYER_FAR = "at-pins-far"
private const val LAYER_CHOSEN = "at-chosen"
private const val KEY_ID = "at_id"
private const val LAYER_STACK = "at-stack"
private const val LAYER_SPREAD = "at-spread"
private val TAPPABLE = arrayOf(LAYER_SPREAD, LAYER_STACK, LAYER_PINS, LAYER_FAR, LAYER_DOTS, LAYER_MINI)

/** The pile spread out right now, if any: its spot and where each tree stands. */
private class Spread(val spot: String, val at: Map<String, LatLng>)

/** What the map's listeners read, so they always see the newest trees and spread. */
private class MapHolder(private val context: Context) {
    /** The pin images already in the style, by name; a new style starts empty. */
    val worn = HashSet<String>()
    /** The dropped pin's marker, while there is one. */
    var dropped: org.maplibre.android.annotations.Marker? = null
    var trees: List<Tree> = emptyList()
    var spots: Map<String, List<Tree>> = emptyMap()
    /** Your collected and saved trees, so their pins wear the tick and the bookmark. */
    var collected: Set<String> = emptySet()
    var favourites: Set<String> = emptySet()
    var spread: Spread? = null
    var style: Style? = null
    var userMoved = false
    var aimed = false
    var aimedCoverage = 0f
    var aimedWithFix = false
    var padTop = 0.0
    var padBottom = 0.0
    /** The last deliberate move and when, so a sheet that rises after it does not undo it. */
    var lastMove: Pair<(MapLibreMap) -> Unit, Long>? = null
    /** A searched place is being flown to, and which flight it is: the stops on the way are not reported. */
    var flying = false
    var flight = 0
    /** The tree the camera last went to. */
    var centred: String? = null
    /** The tree a finger chose on this map, until the camera has answered it. */
    var tapped: String? = null
    /** The look at you and one tree that is on its way (Together), and the tree it held. */
    var together: Together? = null
    var heldTree: String? = null
    var aimedAtHome = false
    /** Which style is on the map: dark or light, so a theme change swaps it once. */
    var styleDark: Boolean? = null
    /** The style's own place-name filters as it came, per layer (hideOwnName). */
    val nameFilters = HashMap<String, Expression>()
    /** When a chosen tree was let go: its card falls, and the map holds still meanwhile. */
    var releasedAt = 0L

    private var swaps = 0
    private var firstPinsLogged = false

    /**
     * NO FADE DURING THE SWAP (TreeMap.swift performsPlacementTransitions; Hidde,
     * 2026-11-08: "knipperende pins ... de eerste 10 seconde na download"):
     * MapLibre cross-fades symbols over 0.3 s, so the same pins on the same spots
     * dipped once per data swap. Placement transitions are off for the swap and
     * back on once it is drawn, so a pan or zoom still fades pins as before.
     */
    fun redraw(made: FeatureCollection? = null, images: Map<String, Bitmap> = emptyMap()) {
        val st = style ?: return
        val swap = ++swaps
        // Only on a style still in charge: MapLibre throws when a transition is set
        // while a newer style loads (caught by the flow walk, 2026-11-11).
        if (st.isFullyLoaded) st.transition = org.maplibre.android.style.layers.TransitionOptions(300, 0, false)
        val data = made ?: collection(trees, spots, spread, collected, favourites)
        // ONLY THE PINS ON THIS MAP, before the data that names them (2026-12-23). Every
        // mix of shape and corner and all 98 pile counts went in one by one at the start,
        // over 200 images inside one frame: the longest hold of the screen in a cold start.
        val fresh = pinNames(data).filterTo(HashSet()) { it !in worn }
        if (fresh.isNotEmpty()) {
            st.addImages(fresh.associateWithTo(HashMap()) { images[it] ?: PIN_IMAGES.getValue(it)(context) })
            worn.addAll(fresh)
        }
        st.getSourceAs<GeoJsonSource>(SOURCE)?.setGeoJson(data)
        // THE FIRST PINS, timed from the process start: what a cold start costs a person.
        if (!firstPinsLogged && trees.isNotEmpty()) {
            firstPinsLogged = true
            val since = android.os.SystemClock.elapsedRealtime() - android.os.Process.getStartElapsedRealtime()
            android.util.Log.i("AncientTrees", "first pins ${trees.size} trees at $since ms from process start")
        }
        android.os.Handler(android.os.Looper.getMainLooper()).postDelayed({
            if (swap == swaps && style === st && st.isFullyLoaded) {
                st.transition = org.maplibre.android.style.layers.TransitionOptions(300, 0, true)
            }
        }, 350)
    }
}
private val MOSS = Color.rgb(51, 89, 51)

/** Somewhere to GO, with its own token so the same request is applied once (TreeMap moveTo). */
data class MoveRequest(val token: Long, val box: ViewBox)

/**
 * YOU AND ONE TREE IN ONE LOOK (TreeMap.swift Together, feed/FirstTree.kt): out as
 * far as it takes, with room for the card that rises after it, and [landed] once it
 * is there: whether the tree was then chosen. That choosing leaves the camera alone.
 */
class Together(
    val treeId: String,
    /** Null when we do not know where you are: the tree alone. */
    val you: Here?,
    val tree: Here,
    /** Px of the map's foot the card will cover, the system bar included. */
    val card: Float,
    val landed: () -> Boolean,
)

/**
 * The map tab's map, the twin of ios Screens/TreeMap.swift.
 *
 * [origin] is where the person is, else Dam square (ContentView.origin), and
 * [located] says whether it is a real fix: the opening shot is retaken once when
 * a guess turns into a fix, and never after a finger moved the map
 * (TreeMap.shouldAim). [dot]: the person has said yes, so the blue dot shows.
 * [recentre] counts presses of the locate control: follow the person, north up.
 * [topCover] and [bottomCover] are px of the map hidden under the search field
 * and under the sheet's stop (capped at half): the camera aims into what is left.
 */
@Composable
fun TreeMapView(
    trees: List<Tree>,
    selected: Tree?,
    onSelect: (Tree?) -> Unit,
    origin: Here,
    located: Boolean,
    dot: Boolean,
    recentre: Int,
    onView: (ViewBox) -> Unit,
    modifier: Modifier = Modifier,
    topCover: Float = 0f,
    bottomCover: Float = 0f,
    moveTo: MoveRequest? = null,
    onUserMove: () -> Unit = {},
    /** A selection that should not move the camera (the launch argument). */
    quietSelect: String? = null,
    /** YOUR OWN TREES (TreeMap.setMine): drawn last, on top of ours, each in your photograph. */
    mine: List<app.ancienttrees.account.OwnSighting> = emptyList(),
    /** Your collected and saved trees (TreeMap.collected, .favourites): the tick and the bookmark on their pins. */
    collected: Set<String> = emptySet(),
    favourites: Set<String> = emptySet(),
    minePhoto: suspend (String) -> ByteArray? = { null },
    onMine: (String) -> Unit = {},
    /**
     * TOUCH AND HOLD DROPS A PIN (TreeMap.swift onLongPress; Apple Maps "Touch and
     * hold the map until a pin marker appears", Google Maps "touch and hold an area
     * of the map that isn't labeled"). A hold on a tree does nothing. Null: off.
     */
    onLongPress: ((Double, Double) -> Unit)? = null,
    /** A tap that met no tree: the dropped pin goes away. */
    onTapEmpty: () -> Unit = {},
    /** The one dropped pin, MapLibre's own red marker, above every layer. */
    dropped: Here? = null,
    /**
     * THE PLACE'S NAME ON THE MAP (TreeMap.swift placeLabel; Hidde, 2026-12-17, "Ja,
     * bouw het", after tapping Ede on build 16): the searched place, written above
     * every pin until the search ends. Null draws nothing.
     */
    placeLabel: PlaceLabel? = null,
    /** False where the pins are only there to find your way (PinPicker): a tap on one is no question. */
    pinsAnswer: Boolean = true,
    /** A tapped pin is answered by the sheet's card, and TapWatch says so when it is not. */
    cardAnswers: Boolean = false,
    /** Metres across at the opening (FirstTree.span), and whether [origin] is the clock's country (FirstTree.home). */
    openingSpan: Double = 4000.0,
    atHome: Boolean = false,
    together: Together? = null,
) {
    val latestView by rememberUpdatedState(onView)
    val latestUserMove by rememberUpdatedState(onUserMove)
    val context = LocalContext.current
    val lifecycle = LocalLifecycleOwner.current.lifecycle
    // THE APP'S DARK, not the phone's (walk 1 on build 8): Settings > Dark mode > Dark
    // left this map light under a dark app, white status icons on a light map.
    val dark = app.ancienttrees.ui.Brand.dark
    val latestSelect by rememberUpdatedState(onSelect)
    val byId = remember(trees) { trees.associateBy { it.id } }
    val latestById by rememberUpdatedState(byId)
    val holder = remember { MapHolder(context.applicationContext) }
    var ready by remember { mutableStateOf<Pair<MapLibreMap, Style>?>(null) }
    val latestSelected by rememberUpdatedState(selected)
    val latestOnMine by rememberUpdatedState(onMine)
    val latestLongPress by rememberUpdatedState(onLongPress)
    val latestTapEmpty by rememberUpdatedState(onTapEmpty)

    // Everything a style needs before the map counts as ready, for the first style and
    // for the one a theme change brings (the layers live in the style, so they go with it).
    fun applyStyle(map: MapLibreMap, darkStyle: Boolean) {
        holder.styleDark = darkStyle
        holder.nameFilters.clear()
        map.setStyle(styleFromDisk(context, if (darkStyle) STYLE_DARK else STYLE_LIGHT)) { style ->
            // The pins' own images come with the trees that wear them (MapHolder.redraw).
            style.addImage(DOT_ICON, dotBitmap(context, PinRules.DOT_RADIUS, PinRules.DOT_RING))
            style.addImage(MINI_ICON, dotBitmap(context, PinRules.MINI_RADIUS, 1f))
            installLayers(style)
            style.addImage(MINE_ICON, minePinBitmap(context))
            installMine(style)
            installPlaceLabel(style)
            holder.style = style
            holder.worn.clear()
            ready = map to style
        }
    }

    val load = app.ancienttrees.ui.Brand.colors.ground.toArgb()
    val mapView = remember {
        MapLibre.getInstance(context)
        // NO WHITE FLASH (tester, build 13: opening the bigger map turned the
        // screen white for a moment). Until the style's first frame MapLibre
        // paints its load colour, a light grey; ours is the page's own ground.
        MapView(context, MapLibreMapOptions.createFromAttributes(context).foregroundLoadColor(load)).also { view ->
            view.onCreate(null)
            LiveMaps.add(view)
            view.getMapAsync { map ->
                map.setMinZoomPreference(PinRules.WORLD_MIN_ZOOM)
                // A first paint on the origin, so the map never shows the Atlantic.
                map.moveCamera(CameraUpdateFactory.newLatLngZoom(LatLng(origin.lat, origin.lng), openingZoom(openingSpan)))
                // No logo and no floating credit button, as on the iPhone (TreeMap.swift:255):
                // it sat behind the sheet or the card on every screen that has one
                // (review 2026-11-11: under the pin picker's card). The credit is not
                // optional, OpenFreeMap and the ODbL ask to be named, so it is named
                // once, under Settings, Sources (sources_map_body), where Apple Maps'
                // Legal Notices and every Mapbox app's info keep it.
                map.uiSettings.isLogoEnabled = false
                map.uiSettings.isAttributionEnabled = false
                // NO ROTATION (Hidde, 2026-08-25): every label is a name to read.
                map.uiSettings.isRotateGesturesEnabled = false
                map.uiSettings.isCompassEnabled = false
                applyStyle(map, dark)
                // NOT while a tree is selected: the sheet rising would report a
                // region every frame and rebuild the list under a card (2026-10-20).
                map.addOnCameraIdleListener { if (latestSelected == null && !holder.flying) latestView(viewBox(map)) }
                map.addOnCameraMoveStartedListener { reason ->
                    if (reason == MapLibreMap.OnCameraMoveStartedListener.REASON_API_GESTURE) {
                        holder.userMoved = true
                        // A finger ends any flight of ours still waiting to be redone:
                        // an inset change in the next four seconds must not fly the
                        // map back to where it opened (Réno-Valdieu reader, 2026-12-11).
                        holder.lastMove = null
                        holder.together = null
                        // And the flight itself: from here the list follows the finger.
                        holder.flying = false
                        latestUserMove()
                        // A spread stands a fixed number of points from its spot,
                        // so a pinch or a drag folds it back.
                        if (holder.spread != null) {
                            holder.spread = null
                            holder.redraw()
                        }
                    }
                }
                map.addOnMapClickListener { point ->
                    val at = map.projection.toScreenLocation(point)
                    if (!pinsAnswer) return@addOnMapClickListener false
                    mineAt(map, at, context)?.let { id ->
                        if (cardAnswers && latestSelected?.id != "mine-$id") app.ancienttrees.account.TapWatch.tapped("own")
                        app.ancienttrees.account.Measure.event("pin_tapped", mapOf("tree" to "own"))
                        holder.tapped = id
                        latestOnMine(id)
                        return@addOnMapClickListener true
                    }
                    val stack = stackAt(map, at, context)
                    if (stack != null) {
                        holder.spread = spreadOut(map, stack, holder.spots[stack].orEmpty(), context)
                        holder.redraw()
                        return@addOnMapClickListener true
                    }
                    val tree = treeAt(map, at, context, latestById)
                    if (tree == null && holder.spread != null) {
                        holder.spread = null
                        holder.redraw()
                    }
                    // A pin SELECTS; a tap on the map itself lets the tree go.
                    // A pin tap is a tree seen (TreeMap.swift, 2026-11-15).
                    if (tree != null && cardAnswers && latestSelected?.id != tree.id) app.ancienttrees.account.TapWatch.tapped(tree.id)
                    if (tree != null) app.ancienttrees.account.Measure.event("pin_tapped", mapOf("tree" to tree.id))
                    holder.tapped = tree?.id
                    latestSelect(tree)
                    if (tree == null) latestTapEmpty()
                    true
                }
                map.addOnMapLongClickListener { point ->
                    val drop = latestLongPress ?: return@addOnMapLongClickListener false
                    val at = map.projection.toScreenLocation(point)
                    if (mineAt(map, at, context) != null || stackAt(map, at, context) != null ||
                        treeAt(map, at, context, latestById) != null) return@addOnMapLongClickListener true
                    view.performHapticFeedback(android.view.HapticFeedbackConstants.LONG_PRESS)
                    drop(point.latitude, point.longitude)
                    true
                }
            }
        }
    }

    // THE DROPPED PIN: one marker, moved or taken away with `dropped`.
    LaunchedEffect(ready, dropped) {
        val map = ready?.first ?: return@LaunchedEffect
        holder.dropped?.let { map.removeMarker(it) }
        holder.dropped = dropped?.let {
            map.addMarker(org.maplibre.android.annotations.MarkerOptions().position(LatLng(it.lat, it.lng)))
        }
    }

    // THE PLACE'S NAME: one feature in its own source, its layer on top of every
    // pin layer, never moved aside by them or by the style's own labels.
    LaunchedEffect(ready, placeLabel) {
        val style = ready?.second ?: return@LaunchedEffect
        hideOwnName(style, holder, placeLabel)
        placeLabel?.let { style.addImage(PLACE_ICON, placeNameBitmap(context, it.shown, holder.styleDark == true)) }
        (style.getLayer(LAYER_PLACE) as? SymbolLayer)?.setProperties(
            PropertyFactory.iconOffset(arrayOf(0f, if (placeLabel?.overOneTree == true) -32f else 0f)))
        style.getSourceAs<GeoJsonSource>(SOURCE_PLACE)?.setGeoJson(
            FeatureCollection.fromFeatures(
                placeLabel?.let { listOf(Feature.fromGeometry(Point.fromLngLat(it.at.lng, it.at.lat))) }.orEmpty(),
            ),
        )
    }

    // Your trees, and each one's own photograph as its pin once it has loaded.
    LaunchedEffect(ready, mine) {
        val style = ready?.second ?: return@LaunchedEffect
        style.getSourceAs<GeoJsonSource>(SOURCE_MINE)?.setGeoJson(mineCollection(mine, emptySet()))
        val drawn = HashSet<String>()
        for (m in mine) {
            val path = m.photo ?: continue
            val bytes = runCatching { minePhoto(path) }.getOrNull() ?: continue
            val bmp = android.graphics.BitmapFactory.decodeByteArray(bytes, 0, bytes.size) ?: continue
            val pin = photoPinBitmap(context, bmp)
            // THE MAP ONLY ON THE MAIN THREAD (MapLibre throws CalledFromWorkerThread
            // otherwise): after the download this coroutine may come back on another
            // thread (the signed-in round trip did, 2026-11-26, once the test account
            // had trees of its own with photographs). A style gone meanwhile is skipped.
            kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Main.immediate) {
                if (!style.isFullyLoaded) return@withContext
                style.addImage(mineIconFor(m.id), pin)
                drawn.add(m.id)
                style.getSourceAs<GeoJsonSource>(SOURCE_MINE)?.setGeoJson(mineCollection(mine, drawn))
            }
        }
    }

    DisposableEffect(lifecycle, mapView) {
        val observer = LifecycleEventObserver { _, event ->
            when (event) {
                Lifecycle.Event.ON_START -> mapView.onStart()
                Lifecycle.Event.ON_RESUME -> mapView.onResume()
                Lifecycle.Event.ON_PAUSE -> mapView.onPause()
                Lifecycle.Event.ON_STOP -> mapView.onStop()
                else -> Unit
            }
        }
        lifecycle.addObserver(observer)
        onDispose {
            lifecycle.removeObserver(observer)
            // Stopped before destroyed, as MapLibre's own lifecycle order asks: a map
            // left on screen and destroyed while it was still drawing held the main
            // thread for minutes on a slow phone offline (the small-phone walk, 2026-11-17).
            runCatching { mapView.onPause(); mapView.onStop() }
            LiveMaps.remove(mapView)
            mapView.onDestroy()
        }
    }

    LaunchedEffect(ready, trees) {
        if (ready == null) return@LaunchedEffect
        // Every tree's spot and pin, worked out beside the main thread: on it, a new
        // catalogue held every tap and every frame (the freeze of 2026-12-15).
        // The main thread by name AROUND the work, so this effect comes back on it and
        // the test rule's clock is never carried onto a worker (see `mine` above).
        kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Main.immediate) {
            val ticked = holder.collected
            val saved = holder.favourites
            val worn = holder.worn.toSet()
            val (spots, made, images) = kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Default) {
                val s = Stacks.spots(trees)
                val c = collection(trees, s, null, ticked, saved)
                Triple(s, c, (pinNames(c) - worn).associateWith { PIN_IMAGES.getValue(it)(context) })
            }
            holder.trees = trees
            holder.spots = spots
            holder.spread = null
            // A save or a tick made meanwhile: those pins are made again.
            holder.redraw(made.takeIf { holder.collected == ticked && holder.favourites == saved }, images)
        }
    }
    // A save or a tick changes the pin at once, without touching a spread pile.
    LaunchedEffect(ready, collected, favourites) {
        if (ready == null) return@LaunchedEffect
        if (holder.collected == collected && holder.favourites == favourites) return@LaunchedEffect
        // On the main thread by name, as above: the test rule's clock ran this on a
        // worker (SignedInRoundTrip, 2026-12-15); a phone never does.
        kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Main.immediate) {
            holder.collected = collected
            holder.favourites = favourites
            holder.redraw()
        }
    }

    // THE THEME CHANGED WHILE THE MAP WAS UP: the other style, its layers with it; every
    // effect keyed on `ready` then fills the new style as it filled the first.
    LaunchedEffect(ready?.first, dark) {
        val map = ready?.first ?: return@LaunchedEffect
        if (holder.styleDark != null && holder.styleDark != dark) applyStyle(map, dark)
    }

    LaunchedEffect(ready, selected?.id) {
        val (map, style) = ready ?: return@LaunchedEffect
        (style.getLayer(LAYER_CHOSEN) as? SymbolLayer)?.setFilter(
            Expression.eq(Expression.get(KEY_ID), Expression.literal(selected?.id ?: "")),
        )
        (style.getLayer(LAYER_PINS) as? SymbolLayer)?.setFilter(singlePins(selected?.id))
        (style.getLayer(LAYER_FAR) as? SymbolLayer)?.setFilter(singlePins(selected?.id))
        // Its dot too: a tree chosen at launch while it was a dot showed a
        // second dot half under the big pin (map-parity.json, 2026-11-20).
        (style.getLayer(LAYER_DOTS) as? SymbolLayer)?.setFilter(
            Expression.neq(Expression.get(KEY_ID), Expression.literal(selected?.id ?: "")),
        )
        val sel = selected
        if (sel == null) {
            // A tree was just let go: say once what is in view now.
            if (holder.centred != null) {
                if (!holder.flying) latestView(viewBox(map))
                holder.releasedAt = System.currentTimeMillis()
            }
            holder.centred = null
            holder.heldTree = null
            return@LaunchedEffect
        }
        if (holder.heldTree != sel.id) holder.heldTree = null
        if (holder.centred == sel.id || sel.id == quietSelect) {
            holder.centred = sel.id
            return@LaunchedEffect
        }
        holder.centred = sel.id
        // A chosen tree holds the map: the locate button left it following the phone, and
        // the next fix slid it home (Hidde's iPhone, 2026-12-23, from Nashville; TreeMap.swift).
        runCatching { map.locationComponent.cameraMode = CameraMode.NONE }
        // A tap on a pin ends an earlier flight (iOS TreeMap, build 45 walk 1): the opening
        // move or a search stayed "deliberate" for four seconds and the card's padding re-flew it.
        holder.lastMove = null
        // A TAPPED PIN NEVER ZOOMS, however far out (Hidde, 2026-12-24, over the UK:
        // "dan wil je eigenlijk niet dat hij inzoomt"; Apple Maps leaves the neighbours
        // on screen). A tree chosen another way (search) comes in to about a city.
        val byFinger = holder.tapped?.let { sel.id.endsWith(it) } ?: false
        holder.tapped = null
        val zoom = PinTap.zoomForChosen(byFinger, map.cameraPosition.zoom, zoomFor(20_000.0))
        // ONLY WHEN THE PIN WOULD BE HIDDEN (Hidde, 2026-11-27: "dan verspringt
        // de hele kaart"; iOS TreeMap does the same): a pin you tapped is where
        // your finger is, so the map stays; one off screen or where the card
        // will rise, or paged to in the sheet, is brought in.
        val at = map.projection.toScreenLocation(LatLng(sel.lat, sel.lng))
        val air = 40f * mapView.resources.displayMetrics.density
        val zoomsIn = zoom > map.cameraPosition.zoom + 0.01
        val w = mapView.width.toFloat()
        val h = mapView.height.toFloat()
        val cover = PinTap.cardCover(h, mapView.resources.displayMetrics.density)
        if (!zoomsIn && !PinTap.needsMove(at.x, at.y, w, h, holder.padTop.toFloat(), air, cover)) return@LaunchedEffect
        // ON SCREEN BUT WHERE THE CARD WILL RISE OR UNDER THE FIELD: slid just far
        // enough to stand clear, not to the middle (iOS TreeMap.nudge, build 45 pass 3).
        val onScreen = at.x in 0f..w && at.y in 0f..h
        if (!zoomsIn && onScreen) {
            nudge(map, PinTap.shift(at.x, at.y, w, h, holder.padTop.toFloat(), cover, air))
            return@LaunchedEffect
        }
        val redo: (MapLibreMap) -> Unit = {
            it.animateCamera(CameraUpdateFactory.newLatLngZoom(LatLng(sel.lat, sel.lng), zoom), 300)
        }
        holder.lastMove = redo to System.currentTimeMillis()
        redo(map)
    }

    // THE CONTENT INSET: the camera aims into the strip a person can see,
    // between the field and chips over the top and the sheet under it.
    LaunchedEffect(ready, topCover, bottomCover) {
        val map = ready?.first ?: return@LaunchedEffect
        val h = mapView.height.toFloat()
        val topPx = minOf(topCover, h / 3).toDouble()
        // A TREE'S CARD RISING OR FALLING LEAVES THE MAP WHERE IT IS (Hidde,
        // 2026-11-27; iOS TreeMap.settle): the camera keeps its target in the
        // middle of the padding, so a new padding slid every pin by half the
        // card. The coordinate under the new middle is read first and kept there.
        val now = System.currentTimeMillis()
        val sel = latestSelected
        val holdStill = holder.aimed &&
            (sel != null || holder.centred != null || now - holder.releasedAt < 2_000) &&
            (holder.lastMove?.let { now - it.second >= 4_000 } ?: true)
        val middleY = (topPx + (h - topPx - bottomCover) / 2).toFloat()
        val keep = map.projection.fromScreenLocation(android.graphics.PointF(mapView.width / 2f, middleY))
        map.moveCamera(CameraUpdateFactory.paddingTo(0.0, topPx, 0.0, bottomCover.toDouble()))
        if (holdStill) {
            map.moveCamera(CameraUpdateFactory.newLatLng(keep))
            // The tree that opened by itself was given its place before its card rose.
            if (sel != null && holder.heldTree != sel.id) {
                val at = map.projection.toScreenLocation(LatLng(sel.lat, sel.lng))
                val air = 40f * mapView.resources.displayMetrics.density
                if (PinTap.hidden(at.x, at.y, mapView.width.toFloat(), h, topPx.toFloat(), bottomCover, air)) {
                    val w = mapView.width.toFloat()
                    if (at.x in 0f..w && at.y in 0f..h) {
                        nudge(map, PinTap.shift(at.x, at.y, w, h, topPx.toFloat(), bottomCover, air))
                    } else {
                        map.animateCamera(CameraUpdateFactory.newLatLng(LatLng(sel.lat, sel.lng)), 300)
                    }
                }
            }
        }
        holder.padTop = topPx
        holder.padBottom = bottomCover.toDouble()
        // The inset change cancels a flight in progress: finish a deliberate one
        // into the new viewport (TreeMap lastMove, four seconds).
        holder.lastMove?.let { (redo, at) ->
            if (System.currentTimeMillis() - at < 4_000) redo(map)
        }
        // AND NOW AIM, with an inset that is finally real (TreeMap.settle).
        if (shouldAim(holder, bottomCover, located)) {
            holder.aimed = true
            holder.aimedCoverage = bottomCover
            holder.aimedWithFix = located
            holder.aimedAtHome = atHome
            map.moveCamera(CameraUpdateFactory.newLatLngZoom(LatLng(origin.lat, origin.lng), openingZoom(openingSpan)))
        }
    }
    // A guess turned into a fix: one more shot, unless a finger moved the map.
    LaunchedEffect(ready, located, origin) {
        val map = ready?.first ?: return@LaunchedEffect
        // The guess became a better guess: the clock's country instead of Dam square.
        val homeArrived = atHome && !holder.aimedAtHome && !holder.userMoved && selected == null
        if (homeArrived || shouldAim(holder, bottomCover, located)) {
            holder.aimed = true
            holder.aimedCoverage = bottomCover
            holder.aimedWithFix = located
            holder.aimedAtHome = atHome
            map.moveCamera(CameraUpdateFactory.newLatLngZoom(LatLng(origin.lat, origin.lng), openingZoom(openingSpan)))
            latestView(viewBox(map))
        }
    }

    LaunchedEffect(ready, moveTo?.token) {
        val map = ready?.first ?: return@LaunchedEffect
        val m = moveTo ?: return@LaunchedEffect
        // A DELIBERATE MOVE OWNS THE CAMERA, as a finger does.
        holder.userMoved = true
        holder.together = null
        // THE LIST STAYS ON THE PLACE ASKED FOR UNTIL THE MAP IS THERE (TreeMap.swift travel):
        // the rising sheet cuts the flight short and starts it again, and the stop in between
        // was reported as where the map stood, "No trees mapped here yet" on the way (Hidde,
        // 2026-12-29). Only the last flight may land; the clock is for a flight MapLibre
        // answers with nothing, which it does when the camera already stands there.
        val redo: (MapLibreMap) -> Unit = { on ->
            val mine = ++holder.flight
            holder.flying = true
            val land = {
                if (holder.flight == mine && holder.flying) {
                    holder.flying = false
                    if (latestSelected == null) latestView(viewBox(on))
                }
            }
            val millis = fit(on, m.box, holder, object : MapLibreMap.CancelableCallback {
                override fun onFinish() { land() }
                // Next turn: a flight that starts again has said so by then.
                override fun onCancel() { mapView.post { land() } }
            })
            mapView.postDelayed({ land() }, millis + 300L)
        }
        holder.lastMove = redo to System.currentTimeMillis()
        redo(map)
    }

    LaunchedEffect(ready, together) {
        val map = ready?.first ?: return@LaunchedEffect
        val both = together ?: return@LaunchedEffect
        holder.userMoved = true
        holder.lastMove = null
        holder.together = both
        val px = mapView.resources.displayMetrics.density
        val shot = app.ancienttrees.feed.TogetherShot.of(
            both.you, both.tree, (mapView.width / px).toDouble(), (mapView.height / px).toDouble(),
            top = holder.padTop / px, bottom = holder.padBottom / px, card = (both.card / px).toDouble(),
            widest = PinRules.WORLD_MIN_ZOOM,
        )
        val camera = CameraUpdateFactory.newCameraPosition(
            // The padding named again: a position without it puts the target in the middle of the whole map.
            org.maplibre.android.camera.CameraPosition.Builder().target(LatLng(shot.lat, shot.lng)).zoom(shot.zoom).bearing(0.0).tilt(0.0)
                .padding(0.0, holder.padTop, 0.0, holder.padBottom).build(),
        )
        fun land() {
            if (holder.together !== both) return
            holder.together = null
            // Chosen by us at this very view, so nothing moves the map again.
            holder.centred = both.treeId
            holder.heldTree = both.treeId
            // Somebody was quicker: the tree never opened, the list goes on.
            if (!both.landed()) { holder.centred = null; holder.heldTree = null }
            latestView(viewBox(map))
        }
        map.animateCamera(camera, shot.millis, object : MapLibreMap.CancelableCallback {
            override fun onFinish() { land() }
            // A new inset cut the flight short (a finger clears holder.together first).
            override fun onCancel() { mapView.post { if (holder.together === both) { map.moveCamera(camera); land() } } }
        })
    }

    // THE BLUE DOT, only once the person has said yes: switching it on is what
    // would otherwise make the system ask.
    LaunchedEffect(ready, dot) {
        val (map, style) = ready ?: return@LaunchedEffect
        if (dot) startLocation(map, style, context)
    }
    // Back to you, AND north to the top: following, so the map keeps up with
    // every new fix until a finger moves it (Apple Maps' follow mode).
    LaunchedEffect(recentre) {
        val (map, style) = ready ?: return@LaunchedEffect
        if (recentre == 0) return@LaunchedEffect
        // The arrow owns the camera from here: a sheet changing height must not redo
        // the last deliberate move (lastMove) and fly away from you again.
        holder.lastMove = null
        holder.userMoved = true
        holder.together = null
        if (startLocation(map, style, context)) follow(map)
    }

    AndroidView(factory = { mapView }, modifier = modifier)
}

/** The box into the strip between the field and the sheet; answers how long the camera takes. */
private fun fit(map: MapLibreMap, box: ViewBox, h: MapHolder, done: MapLibreMap.CancelableCallback): Int {
    val b = safeBox(box)
    val bounds = LatLngBounds.from(b.north, b.east, b.south, b.west)
    val pos = map.getCameraForLatLngBounds(bounds, intArrayOf(0, h.padTop.toInt(), 0, h.padBottom.toInt())) ?: return 0
    val update = CameraUpdateFactory.newCameraPosition(pos)
    // NEAR EASES, FAR FLIES (TreeMap.go on the iPhone; Hidde, 2026-12-09, city to city
    // "niet heel soepel"). MapLibre's animateCamera is already a fly (out, across, in),
    // but at 0.6 s for every move a continent rushed past and a hop next door zoomed
    // out and in. Within one and a half screens it eases; further it flies, 1.1 to
    // 2 s by distance. The list waits for the camera to come to rest (idle) as before.
    val here = map.cameraPosition.target
    val there = pos.target
    if (here == null || there == null) { map.animateCamera(update, 600, done); return 600 }
    val metres = here.distanceTo(there)
    val seen = map.projection.visibleRegion.let { it.farLeft?.distanceTo(it.nearRight ?: it.farLeft!!) } ?: 0.0
    if (metres < maxOf(seen, 1.0) * 1.5) {
        map.easeCamera(update, 500, done)
        return 500
    } else {
        val secs = (0.8 + kotlin.math.log10(maxOf(metres / 1000.0, 1.0)) * 0.4).coerceIn(1.1, 2.0)
        val millis = (secs * 1000).toInt()
        map.animateCamera(update, millis, done)
        return millis
    }
}

/** Slide the map by a screen shift, keeping its zoom (iOS TreeMap.nudge). */
private fun nudge(map: MapLibreMap, d: Pair<Float, Float>) {
    if (d.first == 0f && d.second == 0f) return
    val target = map.cameraPosition.target ?: return
    val p = map.projection.toScreenLocation(target)
    val next = map.projection.fromScreenLocation(android.graphics.PointF(p.x + d.first, p.y + d.second))
    map.animateCamera(CameraUpdateFactory.newLatLng(next), 300)
}

/** Three shots at most, never after a finger (TreeMap.shouldAim). */
private fun shouldAim(h: MapHolder, coverage: Float, hasFix: Boolean): Boolean {
    if (h.userMoved) return false
    if (!h.aimed) return true
    if (h.centred != null) return false
    if (hasFix && !h.aimedWithFix) return true
    return kotlin.math.abs(coverage - h.aimedCoverage) > 1 && h.aimedCoverage <= 0
}

/**
 * MapKit's metres across into MapLibre's zoom (TreeMap.zoom(forMeters:)), on
 * 512-point tiles, at the iPhone's defaults (latitude 52, a 375 point width), so
 * both phones open at the same zoom.
 */
fun zoomFor(metres: Double, latitude: Double = 52.0, width: Double = 375.0): Double {
    val perPoint = (40_075_017.0 / 512.0) * cos(latitude * PI / 180)
    return (ln(perPoint * width / maxOf(metres, 1.0)) / ln(2.0)).coerceIn(1.0, 20.0)
}

/** The map tab's first look: four kilometres across, wider where the trees are further (FirstTree.span). */
private fun openingZoom(metres: Double) = zoomFor(metres)

@SuppressLint("MissingPermission")
private fun startLocation(map: MapLibreMap, style: Style, context: Context): Boolean = runCatching {
    val component = map.locationComponent
    if (!component.isLocationComponentActivated) {
        component.activateLocationComponent(
            LocationComponentActivationOptions.builder(context, style).build(),
        )
    }
    component.isLocationComponentEnabled = true
    component.renderMode = RenderMode.NORMAL
    // Draw the last fix at once: a second map (My trees) showed no dot until the next
    // GPS reading arrived, which a phone standing still may not send for a while.
    component.lastKnownLocation?.let { component.forceLocationUpdate(it) }
    true
}.getOrDefault(false)

private fun follow(map: MapLibreMap) {
    runCatching {
        val component = map.locationComponent
        val here = component.lastKnownLocation
        if (here == null) {
            component.cameraMode = CameraMode.TRACKING
            component.zoomWhileTracking(maxOf(map.cameraPosition.zoom, NEAR_ZOOM))
            if (map.cameraPosition.bearing != 0.0) map.animateCamera(CameraUpdateFactory.bearingTo(0.0))
            return@runCatching
        }
        // FLY TO YOU FIRST, then follow (Hidde's Samsung, 2026-11-17: from his trees
        // in Japan the tracking transition stopped over Denmark and never reached
        // Baarn). One plain flight to the last fix at street level, north up; the
        // tracking mode takes over when it lands.
        val target = org.maplibre.android.camera.CameraPosition.Builder()
            .target(LatLng(here.latitude, here.longitude))
            .zoom(maxOf(map.cameraPosition.zoom, NEAR_ZOOM))
            .bearing(0.0)
            .tilt(0.0)
            .build()
        map.animateCamera(CameraUpdateFactory.newCameraPosition(target), 900, object : MapLibreMap.CancelableCallback {
            override fun onFinish() { runCatching { component.cameraMode = CameraMode.TRACKING } }
            override fun onCancel() {}
        })
    }
}

private const val NEAR_ZOOM = 14.0

private fun viewBox(map: MapLibreMap): ViewBox {
    val b = map.projection.visibleRegion.latLngBounds
    return ViewBox(b.latitudeSouth, b.longitudeWest, b.latitudeNorth, b.longitudeEast)
}

/**
 * The same keys on every feature, always: a source with uneven properties has
 * emptied the iPhone's map. One feature per spot; the first tree on a shared spot
 * carries the count, unless that pile is the one spread out.
 */
private fun collection(trees: List<Tree>, spots: Map<String, List<Tree>>, spread: Spread?,
                       collected: Set<String>, favourites: Set<String>): FeatureCollection {
    val features = ArrayList<Feature>(trees.size)
    for ((spot, group) in spots) {
        if (spread != null && spread.spot == spot) {
            for (t in group) {
                val p = spread.at[t.id] ?: continue
                features.add(feature(t, p.latitude, p.longitude, n = 1, spot = spot, spread = true, collected, favourites))
            }
        } else {
            val head = group.first()
            features.add(feature(head, head.lat, head.lng, n = group.size, spot = spot, spread = false, collected, favourites))
        }
    }
    return FeatureCollection.fromFeatures(features)
}

private fun feature(t: Tree, lat: Double, lng: Double, n: Int, spot: String, spread: Boolean,
                    collected: Set<String>, favourites: Set<String>): Feature {
    val loved = t.id in favourites
    return Feature.fromGeometry(Point.fromLngLat(lng, lat)).apply {
        addStringProperty(KEY_ID, t.id)
        addStringProperty("icon", iconName(SpeciesIcons.archetype(t.commonName), t.paidEntry, loved, t.id in collected))
        addStringProperty("stack", if (n > 1) stackName(minOf(n, STACK_ICONS)) else "")
        addStringProperty("spot", spot)
        addNumberProperty("n", n)
        // A TREE YOU SAVED takes its full pin before any other and is never thinned
        // out far away, so it is never the dot under a neighbour (TreeMap.swift,
        // Hidde 2026-11-12: four saved in Frankfurt and two showed).
        addNumberProperty("pr", if (loved) -200_000 else PinRules.priority(t.photo != null, t.saves))
        addBooleanProperty("mini", t.mini && !loved)
        addBooleanProperty("spread", spread)
    }
}

/**
 * The ordinary pins: a pile's first tree is an ordinary pin until STACK_ZOOM, then
 * its bubble. WITHOUT THE CHOSEN TREE (TreeMap.swift pinPredicate(without:)): its
 * small pin steps aside while the big one is drawn, or the two read as a target.
 */
private fun singlePins(without: String?): Expression = Expression.all(
    Expression.eq(Expression.get("spread"), Expression.literal(false)),
    Expression.any(
        Expression.eq(Expression.get("n"), Expression.literal(1)),
        Expression.lt(Expression.zoom(), Expression.literal(Stacks.STACK_ZOOM)),
    ),
    Expression.neq(Expression.get(KEY_ID), Expression.literal(without ?: "")),
)

/**
 * The searched place's name on the map (TreeMapView placeLabel). [own] are the
 * style's layers that would write the same name a second time.
 */
data class PlaceLabel(
    /** Our English name, the one the style's own label carries (hideOwnName). */
    val name: String,
    /** The same in the phone's language, as it is drawn (PlaceShown). */
    val shown: String,
    val at: Here,
    val own: List<String>,
    /** The place holds one tree, so its middle is that tree: the name stands above the pin (world-js.ts). */
    val overOneTree: Boolean = false,
) {
    companion object {
        val COUNTRY = listOf("label_country_1", "label_country_2", "label_country_3")
        val STATE = listOf("label_state")
        // A city-state's name is its country's too (Singapore).
        val CITY = listOf("label_other", "label_village", "label_town", "label_city", "label_city_capital") + COUNTRY
    }
}

/**
 * THE NAME STANDS ONCE (2026-12-18, the first look on Android: Germany read
 * "Germany" twice, the style's own label under ours): while ours shows, the style
 * leaves that one name out, and gets it back when ours goes.
 */
private fun hideOwnName(style: Style, holder: MapHolder, label: PlaceLabel?) {
    for (id in PlaceLabel.CITY + PlaceLabel.STATE) {
        val layer = style.getLayer(id) as? SymbolLayer ?: continue
        val base = holder.nameFilters.getOrPut(id) { layer.filter ?: Expression.literal(true) }
        layer.setFilter(
            if (label == null || id !in label.own) base
            else Expression.all(
                base,
                Expression.neq(Expression.get("name_en"), Expression.literal(label.name)),
                Expression.neq(Expression.get("name"), Expression.literal(label.name)),
            ),
        )
    }
}

/**
 * The place's name above everything this map draws, never moved aside: it neither
 * yields to a pin nor pushes one away. Drawn as a picture because the map's own
 * text only has the basemap's Noto letters, and the iPhone and the website write
 * this name in Gabarito (TreeMap.swift placeLabelView, style.css .place-label).
 */
private fun installPlaceLabel(style: Style) {
    style.addSource(GeoJsonSource(SOURCE_PLACE, FeatureCollection.fromFeatures(emptyList<Feature>())))
    style.addLayer(
        SymbolLayer(LAYER_PLACE, SOURCE_PLACE).withProperties(
            PropertyFactory.iconImage(PLACE_ICON),
            PropertyFactory.iconAllowOverlap(true),
            PropertyFactory.iconIgnorePlacement(true),
            PropertyFactory.iconAnchor(Property.ICON_ANCHOR_CENTER),
        ),
    )
}

/** The name in Gabarito Bold 16, in the map style's city label colours with a halo of the map's ground. */
private fun placeNameBitmap(context: Context, name: String, dark: Boolean): Bitmap {
    val metrics = context.resources.displayMetrics
    val density = metrics.density
    val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        typeface = androidx.core.content.res.ResourcesCompat.getFont(context, app.ancienttrees.R.font.gabarito_bold)
        textSize = 16 * density
        strokeJoin = Paint.Join.ROUND
    }
    val air = 4 * density
    val line = paint.fontMetrics
    val bitmap = Bitmap.createBitmap(
        kotlin.math.ceil(paint.measureText(name) + 2 * air).toInt(),
        kotlin.math.ceil(line.descent - line.ascent + 2 * air).toInt(),
        Bitmap.Config.ARGB_8888,
    )
    bitmap.density = metrics.densityDpi
    val canvas = Canvas(bitmap)
    paint.style = Paint.Style.STROKE
    paint.strokeWidth = 3 * density
    paint.color = if (dark) 0xFF222528.toInt() else 0xFFF7F6F1.toInt()
    canvas.drawText(name, air, air - line.ascent, paint)
    paint.style = Paint.Style.FILL
    paint.color = if (dark) 0xFFE6EADD.toInt() else 0xFF26301E.toInt()
    canvas.drawText(name, air, air - line.ascent, paint)
    return bitmap
}

/**
 * PLACE NAMES WIN OVER THE SMALL DOTS (TreeMap.swift addFreshUnderPlaceNames; Hidde,
 * 2026-12-17). MapLibre places the top layer's symbols first, so dots above the
 * style's place labels took their room and Baarn's name went. Under the lowest place
 * label a dot gives way to a town's name; the full pins stay above and still win.
 */
private val PLACE_NAME_LAYERS = listOf("label_other", "label_village", "label_town", "label_state",
    "label_city", "label_city_capital")

private fun addUnderPlaceNames(style: Style, layer: SymbolLayer) {
    val lowest = PLACE_NAME_LAYERS.firstOrNull { style.getLayer(it) != null }
    if (lowest == null) style.addLayer(layer) else style.addLayerBelow(layer, lowest)
}

private fun installLayers(style: Style) {
    style.addSource(GeoJsonSource(SOURCE, FeatureCollection.fromFeatures(emptyList<Feature>())))

    // EVERY TREE THAT FITS AS A DOT, under the pins: Airbnb's mini-pins, as
    // TreeMap.swift draws them (2026-11-20). A SYMBOL layer that may not
    // overlap, under the pin layers, so MapLibre places the pins first and
    // drops every dot that would touch a pin or another dot; a tree whose dot
    // did not fit is drawn once a zoom makes room. It was a circle layer,
    // which never collides, and a dot could sit half under a pin (Hidde, on
    // Baarn). data/map-parity.json.
    fun dots(id: String, icon: String) = SymbolLayer(id, SOURCE).withProperties(
        PropertyFactory.iconImage(icon),
        PropertyFactory.iconAllowOverlap(false),
        PropertyFactory.iconIgnorePlacement(false),
        PropertyFactory.iconPadding(PinRules.DOT_CLEARANCE),
        PropertyFactory.iconAnchor(Property.ICON_ANCHOR_CENTER),
        PropertyFactory.symbolSortKey(Expression.get("pr")),
    )
    addUnderPlaceNames(
        style,
        dots(LAYER_MINI, MINI_ICON).apply {
            setFilter(Expression.eq(Expression.get("mini"), Expression.literal(true)))
            maxZoom = PinRules.FAR_ZOOM
        },
    )
    addUnderPlaceNames(style, dots(LAYER_DOTS, DOT_ICON).apply { minZoom = PinRules.FAR_ZOOM })

    fun pins(id: String, distance: Float) = SymbolLayer(id, SOURCE).withProperties(
        PropertyFactory.iconImage(Expression.get("icon")),
        PropertyFactory.iconAllowOverlap(false),
        PropertyFactory.iconIgnorePlacement(false),
        PropertyFactory.iconPadding(PinRules.padding(distance)),
        PropertyFactory.iconAnchor(Property.ICON_ANCHOR_CENTER),
        PropertyFactory.symbolSortKey(Expression.get("pr")),
    )
    val single = singlePins(null)
    style.addLayer(pins(LAYER_PINS, PinRules.PIN_DISTANCE).apply { minZoom = PinRules.FAR_ZOOM; setFilter(single) })
    style.addLayer(pins(LAYER_FAR, PinRules.FAR_PIN_DISTANCE).apply { maxZoom = PinRules.FAR_ZOOM; setFilter(single) })

    style.addLayer(
        SymbolLayer(LAYER_STACK, SOURCE).withProperties(
            PropertyFactory.iconImage(Expression.get("stack")),
            PropertyFactory.iconAllowOverlap(true),
            PropertyFactory.iconAnchor(Property.ICON_ANCHOR_CENTER),
        ).apply {
            setFilter(
                Expression.all(
                    Expression.gt(Expression.get("n"), Expression.literal(1)),
                    Expression.gte(Expression.zoom(), Expression.literal(Stacks.STACK_ZOOM)),
                ),
            )
        },
    )
    style.addLayer(
        SymbolLayer(LAYER_SPREAD, SOURCE).withProperties(
            PropertyFactory.iconImage(Expression.get("icon")),
            PropertyFactory.iconAllowOverlap(true),
            PropertyFactory.iconAnchor(Property.ICON_ANCHOR_CENTER),
        ).apply { setFilter(Expression.eq(Expression.get("spread"), Expression.literal(true))) },
    )

    style.addLayer(
        SymbolLayer(LAYER_CHOSEN, SOURCE).withProperties(
            PropertyFactory.iconImage(Expression.get("icon")),
            PropertyFactory.iconAllowOverlap(true),
            PropertyFactory.iconAnchor(Property.ICON_ANCHOR_CENTER),
            PropertyFactory.iconSize(1.5f),
        ).apply { setFilter(Expression.eq(Expression.get(KEY_ID), Expression.literal(""))) },
    )
}

/** The nearest tree under a finger, on a full pin or a dot. Null is a tap on the map itself. */
private fun treeAt(map: MapLibreMap, at: PointF, context: Context, byId: Map<String, Tree>): Tree? {
    val reach = 22 * context.resources.displayMetrics.density
    val box = RectF(at.x - reach, at.y - reach, at.x + reach, at.y + reach)
    return map.queryRenderedFeatures(box, *TAPPABLE)
        .filter { f -> f.hasProperty(KEY_ID) && !(f.hasProperty("n") && f.getNumberProperty("n").toInt() > 1 && map.cameraPosition.zoom >= Stacks.STACK_ZOOM) }
        .mapNotNull { f ->
            val tree = byId[f.getStringProperty(KEY_ID)] ?: return@mapNotNull null
            val g = f.geometry() as? Point ?: return@mapNotNull null
            val p = map.projection.toScreenLocation(LatLng(g.latitude(), g.longitude()))
            tree to (p.x - at.x) * (p.x - at.x) + (p.y - at.y) * (p.y - at.y)
        }
        .minByOrNull { it.second }
        ?.first
}

/** The spot of a pile's bubble under a finger, or null. */
private fun stackAt(map: MapLibreMap, at: PointF, context: Context): String? {
    if (map.cameraPosition.zoom < Stacks.STACK_ZOOM) return null
    val reach = 22 * context.resources.displayMetrics.density
    val box = RectF(at.x - reach, at.y - reach, at.x + reach, at.y + reach)
    return map.queryRenderedFeatures(box, LAYER_STACK)
        .firstOrNull { it.hasProperty("spot") }
        ?.getStringProperty("spot")
}

/** Spread a pile round its spot at the zoom it is tapped at. */
private fun spreadOut(map: MapLibreMap, spot: String, trees: List<Tree>, context: Context): Spread? {
    val head = trees.firstOrNull() ?: return null
    val density = context.resources.displayMetrics.density
    val centre = map.projection.toScreenLocation(LatLng(head.lat, head.lng))
    val at = trees.zip(Stacks.spreadOffsets(trees.size)).associate { (t, o) ->
        t.id to map.projection.fromScreenLocation(PointF(centre.x + o.first * density, centre.y + o.second * density))
    }
    return Spread(spot, at)
}

private const val STACK_ICONS = 99

private fun stackName(n: Int) = "at-stack-$n"

/** A dot as an image, for the dot layers: a moss disc in a white ring (TreeMap.swift dotImage). */
private fun dotBitmap(context: Context, radius: Float, ring: Float): Bitmap {
    val metrics = context.resources.displayMetrics
    val density = metrics.density
    val size = Math.ceil(((radius + ring) * 2 * density).toDouble()).toInt()
    val bitmap = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
    bitmap.density = metrics.densityDpi
    val canvas = Canvas(bitmap)
    val centre = size / 2f
    val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    paint.color = Color.WHITE
    canvas.drawCircle(centre, centre, (radius + ring) * density, paint)
    paint.color = MOSS
    canvas.drawCircle(centre, centre, radius * density, paint)
    return bitmap
}

/** A pile's bubble: moss, white ring, the count in white, one size whatever the count. */
private fun stackBitmap(context: Context, n: Int): Bitmap {
    val metrics = context.resources.displayMetrics
    val density = metrics.density
    val size = (PinRules.PIN_SIZE * density).toInt()
    val bitmap = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
    bitmap.density = metrics.densityDpi
    val canvas = Canvas(bitmap)
    val centre = size / 2f
    val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    paint.color = MOSS
    canvas.drawCircle(centre, centre, centre - 2 * density, paint)
    paint.color = Color.WHITE
    paint.style = Paint.Style.STROKE
    paint.strokeWidth = 3 * density
    canvas.drawCircle(centre, centre, centre - 2.5f * density, paint)
    paint.style = Paint.Style.FILL
    paint.textAlign = Paint.Align.CENTER
    paint.textSize = 15 * density
    // Inter Bold, the text face (ui/Theme.kt), never the system's Roboto.
    paint.typeface = androidx.core.content.res.ResourcesCompat.getFont(context, app.ancienttrees.R.font.inter_bold)
    canvas.drawText(n.toString(), centre, centre - (paint.descent() + paint.ascent()) / 2, paint)
    return bitmap
}

/** Every image a pin or a pile can wear, by name, each drawn only when it is asked for. */
private val PIN_IMAGES: Map<String, (Context) -> Bitmap> by lazy {
    buildMap {
        for (shape in SpeciesIcons.icons.keys) for (t in listOf(false, true))
            for (f in listOf(false, true)) for (c in listOf(false, true))
                put(iconName(shape, t, f, c)) { pinBitmap(it, shape, ticket = t, fav = f, seen = c) }
        for (n in 2..STACK_ICONS) put(stackName(n)) { stackBitmap(it, n) }
    }
}

/** The names of the images these features wear. */
private fun pinNames(data: FeatureCollection): Set<String> {
    val names = HashSet<String>()
    for (f in data.features().orEmpty()) {
        f.getStringProperty("icon")?.let { names.add(it) }
        f.getStringProperty("stack")?.takeIf { it.isNotEmpty() }?.let { names.add(it) }
    }
    return names
}

private fun iconName(shape: String) = "at-pin-$shape"

/** The image for a shape and its corners: -t ticket, -f saved, -c collected (TreeMap.imageName). */
private fun iconName(shape: String, ticket: Boolean, fav: Boolean, seen: Boolean) =
    iconName(shape) + (if (ticket) "-t" else "") + (if (fav) "-f" else "") + (if (seen) "-c" else "")

/**
 * The iPhone's pin: a moss disc, a white ring, and the species silhouette in
 * white, 20 points tall, so a ginkgo looks like a ginkgo before anyone taps it.
 */
private fun pinBitmap(context: Context, shape: String, ticket: Boolean = false,
                      fav: Boolean = false, seen: Boolean = false): Bitmap {
    val metrics = context.resources.displayMetrics
    val density = metrics.density
    val size = (PinRules.PIN_SIZE * density).toInt()
    val bitmap = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
    // MapLibre reads the bitmap's density, so the pin keeps its size in points.
    bitmap.density = metrics.densityDpi
    val canvas = Canvas(bitmap)
    val centre = size / 2f
    val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    paint.color = MOSS
    canvas.drawCircle(centre, centre, centre - 2 * density, paint)
    paint.color = Color.WHITE
    paint.style = Paint.Style.STROKE
    paint.strokeWidth = 3 * density
    canvas.drawCircle(centre, centre, centre - 2.5f * density, paint)

    // The silhouette flat and white, 20 points, centred on its own bounds
    // (TreeMap.pin + SpeciesGlyph: SpeciesMark in 22, drawn into 20).
    val glyph = 20 * density
    paint.style = Paint.Style.FILL
    paint.color = Color.WHITE
    canvas.save()
    canvas.translate((size - glyph) / 2, (size - glyph) / 2)
    canvas.drawPath(SpeciesPath.fitted(shape, glyph, glyph), paint)
    canvas.restore()
    // THE THREE CORNERS (TreeMap.pin, 2026-11-12, Hidde: "trek ze allemaal eens
    // naar de ticket stijl"): each a 15 white disc with the website's small
    // shadow and a FILLED glyph in colour. Moss is what you did (top right the
    // bookmark of a saved tree, bottom right the tick of a collected one), blue
    // is about the place (bottom left the ticket, never the Plus gold).
    // Material's bookmark, check_circle and confirmation_number are Android's
    // bookmark.fill, checkmark.circle.fill and ticket.fill.
    if (ticket) corner(canvas, paint, density, 1 * density, size - 16 * density, Sym.ConfirmationNumberFill, TICKET_BLUE, 10.5f)
    if (fav) corner(canvas, paint, density, size - 16 * density, 1 * density, Sym.BookmarkFill, MOSS, 10f)
    if (seen) corner(canvas, paint, density, size - 16 * density, size - 16 * density, Sym.CheckCircleFill, MOSS, 13f)
    return bitmap
}

private val TICKET_BLUE = Color.rgb(46, 107, 168)

/** One corner: a 15 white disc at [left], [top] with a soft shadow, the glyph in [colour] [glyphDp] across. */
private fun corner(canvas: Canvas, paint: Paint, density: Float, left: Float, top: Float,
                   symbol: androidx.compose.ui.graphics.vector.ImageVector, colour: Int, glyphDp: Float) {
    val b = 15 * density
    paint.style = Paint.Style.FILL
    paint.alpha = 255
    paint.color = Color.WHITE
    paint.setShadowLayer(2 * density, 0f, 0.75f * density, Color.argb(90, 26, 26, 20))
    canvas.drawCircle(left + b / 2, top + b / 2, b / 2, paint)
    paint.clearShadowLayer()
    val g = glyphDp * density
    canvas.save()
    canvas.translate(left + (b - g) / 2, top + (b - g) / 2)
    // The set draws on 0 -960 960 960 (Symbols.kt), and a path taken out of
    // its vector leaves the group's move behind: scale the grid, then move it
    // into view. Scaled as a 24 grid it fell outside the disc, which drew empty
    // (visual review 2026-11-11).
    canvas.scale(g / 960f, g / 960f)
    canvas.translate(0f, 960f)
    paint.color = colour
    symbolPath(symbol)?.let { canvas.drawPath(it, paint) }
    canvas.restore()
}

/** A symbol of the set as a path on its own grid (0 -960 960 960). */
private fun symbolPath(symbol: androidx.compose.ui.graphics.vector.ImageVector): android.graphics.Path? = runCatching {
    val out = android.graphics.Path()
    fun add(group: androidx.compose.ui.graphics.vector.VectorGroup) {
        for (child in group) {
            when (child) {
                is androidx.compose.ui.graphics.vector.VectorPath ->
                    out.addPath(androidx.compose.ui.graphics.vector.PathParser().addPathNodes(child.pathData).toPath().asAndroidPath())
                is androidx.compose.ui.graphics.vector.VectorGroup -> add(child)
            }
        }
    }
    add(symbol.root)
    out
}.getOrNull()


// MARK: your own trees (TreeMap.setMine, minePin, photoPin)

private const val SOURCE_MINE = "at-mine"
private const val SOURCE_PLACE = "at-place"
private const val LAYER_PLACE = "at-place-name"
private const val PLACE_ICON = "at-place-icon"
private const val LAYER_MINE = "at-mine-pins"
private const val MINE_ICON = "at-pin-mine"

private fun mineIconFor(id: String) = "at-pin-mine-$id"

/** The same keys on every feature, as on our own source. */
private fun mineCollection(mine: List<app.ancienttrees.account.OwnSighting>, withPhoto: Set<String>): FeatureCollection =
    FeatureCollection.fromFeatures(
        mine.map { m ->
            Feature.fromGeometry(Point.fromLngLat(m.lng, m.lat)).apply {
                addStringProperty("mine_id", m.id)
                addStringProperty("icon", if (m.id in withPhoto) mineIconFor(m.id) else MINE_ICON)
                addNumberProperty("pr", -1)
            }
        },
    )

/** Placed like every other pin, and first: your own photograph is the one pin that is a picture of the tree. */
private fun installMine(style: Style) {
    style.addSource(GeoJsonSource(SOURCE_MINE, FeatureCollection.fromFeatures(emptyList<Feature>())))
    style.addLayer(
        SymbolLayer(LAYER_MINE, SOURCE_MINE).withProperties(
            PropertyFactory.iconImage(Expression.get("icon")),
            PropertyFactory.iconAllowOverlap(false),
            PropertyFactory.iconIgnorePlacement(false),
            PropertyFactory.iconPadding(PinRules.padding(PinRules.PIN_DISTANCE)),
            PropertyFactory.iconAnchor(Property.ICON_ANCHOR_CENTER),
            PropertyFactory.symbolSortKey(Expression.get("pr")),
        ),
    )
}

private fun mineAt(map: MapLibreMap, at: PointF, context: Context): String? {
    val reach = 22 * context.resources.displayMetrics.density
    val box = RectF(at.x - reach, at.y - reach, at.x + reach, at.y + reach)
    // The nearest under the finger, not the first the map names (TreeMap.swift, 2026-12-23).
    return map.queryRenderedFeatures(box, LAYER_MINE).filter { it.hasProperty("mine_id") }.minByOrNull { f ->
        val g = f.geometry() as? Point ?: return@minByOrNull Float.MAX_VALUE
        val p = map.projection.toScreenLocation(LatLng(g.latitude(), g.longitude()))
        (p.x - at.x) * (p.x - at.x) + (p.y - at.y) * (p.y - at.y)
    }?.getStringProperty("mine_id")
}

/** A white disc with a moss ring and the broadleaf in moss: a tree of yours with no photograph yet. */
private fun minePinBitmap(context: Context): Bitmap {
    val metrics = context.resources.displayMetrics
    val density = metrics.density
    val size = (PinRules.PIN_SIZE * density).toInt()
    val bitmap = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
    bitmap.density = metrics.densityDpi
    val canvas = Canvas(bitmap)
    val c = size / 2f
    val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    paint.color = Color.WHITE
    canvas.drawCircle(c, c, c - 2 * density, paint)
    paint.color = MOSS
    paint.style = Paint.Style.STROKE
    paint.strokeWidth = 3 * density
    canvas.drawCircle(c, c, c - 2.5f * density, paint)
    paint.style = Paint.Style.FILL
    val glyph = 20 * density
    canvas.save()
    canvas.translate((size - glyph) / 2, (size - glyph) / 2)
    canvas.drawPath(SpeciesPath.fitted("broadleaf", glyph, glyph), paint)
    canvas.restore()
    return bitmap
}

/** Your photograph in the disc, filled to the edge, with an ink ring where ours is white. */
private fun photoPinBitmap(context: Context, photo: Bitmap): Bitmap {
    val metrics = context.resources.displayMetrics
    val density = metrics.density
    val size = (PinRules.PIN_SIZE * density).toInt()
    val bitmap = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
    bitmap.density = metrics.densityDpi
    val canvas = Canvas(bitmap)
    val c = size / 2f
    val r = c - 2 * density
    val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    paint.color = Color.WHITE
    canvas.drawCircle(c, c, r, paint)
    canvas.save()
    canvas.clipPath(android.graphics.Path().apply { addCircle(c, c, r, android.graphics.Path.Direction.CW) })
    val scale = maxOf(2 * r / photo.width, 2 * r / photo.height)
    val w = photo.width * scale
    val h = photo.height * scale
    canvas.drawBitmap(photo, null, RectF(c - w / 2, c - h / 2, c + w / 2, c + h / 2), paint)
    canvas.restore()
    paint.color = INK
    paint.style = Paint.Style.STROKE
    paint.strokeWidth = 3 * density
    canvas.drawCircle(c, c, c - 2.5f * density, paint)
    return bitmap
}

private val INK = Color.rgb(0x26, 0x30, 0x1E)

/**
 * THE MAP'S STYLE FROM THE COPY ON DISK, refreshed behind it (cold-start
 * measurement 2026-11-12): the style is served for ten minutes (max-age 600),
 * so most launches waited on the network before a single pin could be drawn,
 * 3.7 to 7.7 s from the process start on the emulator. Its sprite, glyph and
 * tile addresses are absolute, so the JSON opens from text as it does from its
 * address. The first launch, with no copy yet, still loads from the address.
 */
internal fun styleFromDisk(context: android.content.Context, url: String): Style.Builder {
    val file = java.io.File(context.filesDir, "map-style/" + url.substringAfterLast('/'))
    val onDisk = runCatching { file.readText() }.getOrNull()?.takeIf { it.trimStart().startsWith("{") }
    // A first launch has no copy yet: the one built into the app, as the site serves it.
    val kept = onDisk ?: runCatching {
        context.assets.open("map-style/" + url.substringAfterLast('/')).bufferedReader().use { it.readText() }
    }.getOrNull()?.takeIf { it.trimStart().startsWith("{") }
    Thread {
        runCatching {
            val c = java.net.URL(url).openConnection() as java.net.HttpURLConnection
            c.connectTimeout = 20_000
            c.readTimeout = 20_000
            try {
                if (c.responseCode in 200..299) {
                    val text = c.inputStream.bufferedReader().use { it.readText() }
                    if (text != onDisk && text.trimStart().startsWith("{")) {
                        file.parentFile?.mkdirs()
                        val tmp = java.io.File(file.path + ".tmp")
                        tmp.writeText(text)
                        tmp.renameTo(file)
                    }
                }
            } finally {
                c.disconnect()
            }
        }
    }.start()
    return if (kept != null) Style.Builder().fromJson(kept) else Style.Builder().fromUri(url)
}



/**
 * The maps on screen now, so the app can hand their tile memory back when Android
 * asks (MainActivity.onTrimMemory; MapLibre's MapView.onLowMemory, as its docs
 * ask from the activity's own callback). Main thread only.
 */
object LiveMaps {
    private val views = java.util.Collections.newSetFromMap(java.util.WeakHashMap<MapView, Boolean>())
    /** How many maps are alive now (SignInWallWalk: none under the wall). */
    val count: Int get() = views.size
    fun add(v: MapView) { views.add(v) }
    fun remove(v: MapView) { views.remove(v) }
    fun lowMemory() { views.toList().forEach { runCatching { it.onLowMemory() } } }
}

/**
 * THE MAP'S LIBRARY READ FROM DISK AHEAD OF THE MAP (2026-12-23): MapLibre loads its
 * native code inside the first MapView, on the main thread, and one reader's phone stood
 * still for seven seconds on that line (app_hang, build 16). Loaded here it is there, or
 * on its way, when the map asks. Once per process; a failure is left to the map itself.
 */
object MapPreload {
    private var started = false

    fun start() {
        if (started) return
        started = true
        kotlin.concurrent.thread(name = "map-library", isDaemon = true) {
            runCatching { org.maplibre.android.LibraryLoader.load() }
        }
    }
}
