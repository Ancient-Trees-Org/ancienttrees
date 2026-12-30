// Collecting a tree: one action, and we work out which kind it was. Ported line
// by line from ios Screens/CollectSheet.swift and Screens/CollectIntro.swift; the
// reasons live in the Swift comments and are repeated here only where the
// Android code has to make the same choice.
//
// ADD and COLLECT are the same physical act (Hidde, 2026-08-23): one button and
// one camera, and the app resolves the outcome from where the shutter fell.
// The photograph is compulsory: it is proof of presence. Sign in before the
// camera, never after the photograph (2026-10-12).
//
// Steps: intro (take or choose), place (the photograph does not say where),
// identify (which one is it), ticked (you found it), unsure (we will work it
// out), compare (is this the one). A tree only you have goes straight to its own
// page as a draft with Save at the foot (DraftTree.kt).

package app.ancienttrees.ui

import androidx.activity.result.PickVisualMediaRequest
import androidx.compose.foundation.background
import app.ancienttrees.account.PhotoSends
import androidx.compose.ui.draw.shadow
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.offset
import androidx.compose.ui.layout.layout
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.InlineTextContent
import androidx.compose.foundation.text.appendInlineContent
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.ModalBottomSheetProperties
import androidx.compose.material3.SheetValue
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.animation.animateContentSize
import androidx.compose.animation.togetherWith
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.focus.onFocusChanged
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringArrayResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.Placeholder
import androidx.compose.ui.text.PlaceholderVerticalAlign
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.feed.shownName
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.feed.shownCommonName
import app.ancienttrees.account.Account
import app.ancienttrees.account.Collector
import app.ancienttrees.account.MyTrees
import app.ancienttrees.account.MyVotes
import app.ancienttrees.account.OwnSighting
import app.ancienttrees.account.Submission
import app.ancienttrees.account.TreeNotes
import app.ancienttrees.account.VoteCounts
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.CollectRules
import app.ancienttrees.feed.CollectRules.Fix
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.Precision
import app.ancienttrees.feed.Tree
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import java.util.Date
import java.util.Locale

/** How the sheet was opened: the tree somebody came from, when there is one. */
data class CollectStart(
    /** The tree's name, when the camera was tapped on a tree (CollectIntro.about). */
    val about: String? = null,
    /** Came in from the tree's missing photograph: the sheet is about adding a photo. */
    val addsPhoto: Boolean = false,
    /** The tree whose own page this started from: no "which one is it" list. */
    val knownTree: String? = null,
    /** A photograph that arrives already taken or chosen, from the tree page's own sheet. */
    val shotIn: ByteArray? = null,
    val pickedIn: Collector.Picked? = null,
    /** Further photographs chosen with [pickedIn], already downsized. */
    val pickedMore: List<ByteArray> = emptyList(),
    /** The month each of [pickedMore] was taken, same order, null where unknown. */
    val pickedMoreMonths: List<Int?> = emptyList(),
    /** A dropped pin's spot ("Add a tree here", CollectSheet.swift droppedAt): the place map opens there when the photograph has no location of its own. */
    val droppedAt: Here? = null,
)

/** The sweep's launch arguments for the flow (ios Kit/Launch.swift). */
data class CollectLaunch(
    val place: Boolean = false,
    val identify: Boolean = false,
    val ticked: Boolean = false,
    val voted: Boolean = false,
    val compare: Boolean = false,
    val describe: Boolean = false,
    /** The payoff with its photographs in one send state. */
    val send: PhotoSends.State? = null,
)

private sealed class Stage {
    data object Intro : Stage()
    data object Place : Stage()
    data object Identify : Stage()
    data class Ticked(val id: String) : Stage()
    data object Unsure : Stage()
    data class Compare(val id: String) : Stage()
}

/** Everything the flow asks of the app around it. */
class CollectHost(
    val account: Account,
    val signedIn: Boolean,
    val collected: Set<String>,
    val votes: MyVotes,
    val counts: VoteCounts,
    /** Sign in first, then carry on with what was being done. */
    val needsSignIn: (() -> Unit) -> Unit,
    /** Location is asked at the first photograph, as iNaturalist and Seek do. */
    val askLocation: () -> Unit,
    /** Runs past the sheet's own life; false means it did not reach the account. */
    val send: (suspend () -> Boolean) -> Unit,
    /** What is on its way, what arrived and what waits for a connection. */
    val sends: PhotoSends,
    /** The first time one has to wait, for when the payoff is gone already. */
    val waits: () -> Unit,
    val ticked: (String) -> Unit,
    val openDraft: (Collector.Draft) -> Unit,
    val share: (Tree) -> Unit,
    /** Your own trees (My trees), so a second photograph of one is offered to it. */
    val mine: MyTrees? = null,
    /** Opens your own tree's page (navigator.push = .mine), after a photo joins it. */
    val openMine: (String) -> Unit = {},
    /**
     * The gallery, through the root's one launcher (PendingPick.kt): the photos come
     * back to [onPicked] while this sheet is open, or open the flow again for the
     * same tree when Android ended the app while the person was choosing.
     */
    val pickPhotos: ((PendingPick, (List<android.net.Uri>) -> Unit) -> Unit)? = null,
)

/**
 * CollectSheet.yoursNear: a tree of yours within [SAME_TREE_METRES] of the
 * photograph, nearest first, at most two. Within 30 metres two photographs are
 * nearly always of the same trunk, the distance the server matches a sighting at
 * (scripts/sightings_inbox.py, MATCH_M). YOUR OWN TREE, PHOTOGRAPHED AGAIN
 * (Hidde, 2026-10-18: "twee losse pins voor twee foto's van 1 boom"): offered
 * first, and picking it adds the photograph to that tree, as Google Maps adds a
 * photo to a place you already put on the map instead of a new place.
 */
fun yoursNear(lat: Double, lng: Double, yours: List<OwnSighting>): List<OwnSighting> =
    yours.map { it to Geo.km(lat, lng, it.lat, it.lng) * 1000 }
        .filter { it.second <= SAME_TREE_METRES }
        .sortedBy { it.second }
        .take(2)
        .map { it.first }

const val SAME_TREE_METRES = 30.0

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CollectSheet(
    catalogue: Catalogue,
    origin: Here,
    located: Boolean,
    /** [origin] is precise and of this moment, so a camera shot may be filed there. */
    exact: Boolean,
    host: CollectHost,
    start: CollectStart,
    launch: CollectLaunch,
    onDismiss: () -> Unit,
) {
    val brand = Brand.colors
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    val trees = catalogue.trees
    var stage by remember { mutableStateOf<Stage>(Stage.Intro) }
    var fix by remember { mutableStateOf(Fix.DEVICE) }
    var taken by remember { mutableStateOf<Date?>(null) }
    var placing by remember { mutableStateOf<Here?>(null) }
    // THE PIN WAITS FOR THE FIX (report 2026-11-28: "the pin went to Amsterdam"
    // with location on). A camera shot can come back before the phone has a fix,
    // above all when Android ended the app behind the camera, and then the place
    // step opened on Dam square. Opened blind, it moves to you the moment the
    // fix arrives (CollectRules.followFix), as Google Maps' "Add a missing
    // place" opens on the blue dot.
    var placedBlind by remember { mutableStateOf(false) }
    var follow by remember { mutableIntStateOf(0) }
    // A finger moved the place step's map: the fix no longer moves it (followFix).
    var placeMoved by remember { mutableStateOf(false) }
    var shot by remember { mutableStateOf<ByteArray?>(null) }
    var extras by remember { mutableStateOf<List<ByteArray>>(emptyList()) }
    // The month of each of extras, and whether the photo came off the library: a
    // library photo without a date is filed at the moment it was picked, marked as
    // such (Collector.dated, 2026-11-20).
    var extraMonths by remember { mutableStateOf<List<Int?>>(emptyList()) }
    var fromLibrary by remember { mutableStateOf(false) }
    fun dated() = Collector.dated(taken, fromCamera = !fromLibrary)
    // The same fact as one word for "sighting_recorded" (CollectSheet.swift photoFrom, 2026-12-03).
    fun photoFrom() = if (fromLibrary) "library" else "camera"
    var newFind by remember { mutableStateOf(true) }
    var at by remember { mutableStateOf<Here?>(null) }
    var confirmingDiscard by remember { mutableStateOf(false) }
    var query by remember { mutableStateOf("") }
    var pinReported by remember { mutableStateOf(false) }
    var reading by remember { mutableStateOf(false) }
    // The photographs just saved and the sighting they went as, for the payoff.
    var sentPhotos by remember { mutableStateOf<List<ByteArray>>(emptyList()) }
    var claimedId by remember { mutableStateOf<String?>(null) }
    val known = start.knownTree?.let { catalogue.byId[it] }

    LaunchedEffect(located, stage, origin) {
        if (CollectRules.followFix(stage is Stage.Place, placedBlind, located, placeMoved)) {
            placing = origin
            placedBlind = false
            follow++
        }
    }

    val here = at ?: origin
    val nothingNear = CollectRules.nearby(here.lat, here.lng, trees).isEmpty()
    // THE SEARCH IS ALWAYS THERE (Hidde, 2026-12-01): a name typed wins over the list.
    val candidates = when {
        query.isNotBlank() -> CollectRules.search(query, here.lat, here.lng, trees)
        nothingNear -> CollectRules.closest(here.lat, here.lng, trees)
        else -> CollectRules.nearby(here.lat, here.lng, trees)
    }
    // The trees near you, whatever is typed: what "I'm not sure which" sends.
    val shortlist = if (nothingNear) CollectRules.closest(here.lat, here.lng, trees) else CollectRules.nearby(here.lat, here.lng, trees)
    val ownNear = host.mine?.let { yoursNear(here.lat, here.lng, it.yoursOnly) }.orEmpty()

    val hasWork = when (stage) {
        Stage.Intro, Stage.Unsure, is Stage.Ticked -> false
        else -> shot != null
    }
    val fits = stage is Stage.Ticked || stage == Stage.Unsure || stage is Stage.Compare

    // THE PHOTOGRAPHS AFTER A TICK OF OURS: filed where the phone stood.
    fun claim(t: Tree, image: ByteArray, h: Here) {
        val isNew = t.id !in host.collected
        newFind = isNew
        val more = extras
        val months = extraMonths
        val d = dated()
        extras = emptyList()
        extraMonths = emptyList()
        host.ticked(t.id)
        val from = photoFrom()
        val note = fix.note
        val id = Collector.newId()
        claimedId = host.sends.start(id, PhotoSends.key(t.id, image), host.waits,
            Collector.collecting({ PhotoSends.account }, id, t.id, t.name, image, h.lat, h.lng, more, d.date, d.basis, months, from, note))
        sentPhotos = listOf(image) + more
        stage = Stage.Ticked(t.id)
    }

    fun placePhrase(h: Here): String? {
        val near = CollectRules.nearestTree(h.lat, h.lng, trees) ?: return null
        return when (CollectRules.placeKind(near.first.city, near.second)) {
            CollectRules.Near.IN -> context.getString(R.string.cf_in_city, near.first.city)
            null -> null
        }
    }

    // A TREE WE DO NOT HAVE: straight to its own page, as a draft with Save.
    fun startDraft(force: Boolean = false) {
        if (!force && !host.signedIn) {
            host.needsSignIn { }
            return
        }
        val h = at ?: origin
        val place = placePhrase(h)
        val name = if (place != null) context.getString(R.string.cf_a_tree_at, place) else context.getString(R.string.cf_unnamed)
        host.openDraft(
            Collector.Draft(
                id = Collector.newId(), name = name, lat = h.lat, lng = h.lng, jpeg = shot, extras = extras,
                taken = dated().date, fixNote = fix.note, place = place,
                takenBasis = dated().basis, extraMonths = extraMonths, photoFrom = photoFrom(),
            ),
        )
        extras = emptyList()
        extraMonths = emptyList()
        shot = null
        onDismiss()
    }

    fun settle(image: ByteArray, h: Here, source: Fix) {
        shot = image
        at = h
        fix = source
        pinReported = false
        query = ""
        when {
            known != null -> claim(known, image, h)
            CollectRules.nearby(h.lat, h.lng, trees).isEmpty() && CollectRules.closest(h.lat, h.lng, trees).isEmpty() &&
                host.mine?.let { yoursNear(h.lat, h.lng, it.yoursOnly) }.isNullOrEmpty() -> startDraft()
            else -> stage = Stage.Identify
        }
    }

    // The photograph joins the tree you already added, and its page opens.
    fun addToYours(s: OwnSighting) {
        val store = host.mine ?: return
        // Each with its month: the shot's when its date is the photo's, then the extras'.
        val d = dated()
        val shotMonth = if (d.basis == Collector.PHOTO_DATE) Collector.month(d.date) else null
        val images = listOfNotNull(shot?.let { it to shotMonth }) +
            extras.mapIndexed { i, e -> e to extraMonths.getOrNull(i) }
        if (images.isNotEmpty() && s.extras.size + images.size <= MyTrees.MAX_EXTRAS) {
            // One that cannot go now waits for the connection, as at a tree of ours.
            val left = images.toMutableList()
            host.sends.start(Collector.newId(), PhotoSends.key(s.id, images.first().first), host.waits) {
                while (left.isNotEmpty() && store.addExtra(s.id, left.first().first, left.first().second)) left.removeAt(0)
                left.isEmpty()
            }
        } else host.send {
            var ok = true
            for ((img, month) in images) ok = store.addExtra(s.id, img, month) && ok
            ok
        }
        extras = emptyList()
        extraMonths = emptyList()
        shot = null
        onDismiss()
        host.openMine(s.id)
    }

    val exactNow by androidx.compose.runtime.rememberUpdatedState(exact)
    val originNow by androidx.compose.runtime.rememberUpdatedState(origin)

    // A SHOT WAITS A MOMENT FOR A REAL FIX: the app opens on the last known position,
    // which can be hours old. Up to eight seconds, only when the phone may give a
    // precise one; after that the tree's own pin, or the map, answers (resolve).
    suspend fun awaitExact() {
        if (exactNow || !preciseAllowed(context)) return
        kotlinx.coroutines.withTimeoutOrNull(8_000) {
            androidx.compose.runtime.snapshotFlow { exactNow }.first { it }
        }
    }

    // THE CAMERA PATH: standing there is the fix, unless the phone has none.
    fun resolve(image: ByteArray) {
        taken = null
        fromLibrary = false
        when (val r = CollectRules.route(cameraShot = true, locationKnown = exactNow, photoHasCoordinate = false)) {
            is CollectRules.Route.Settle -> settle(image, originNow, r.fix)
            CollectRules.Route.AskForThePin -> {
                if (known != null) {
                    settle(image, Here(known.lat, known.lng), Fix.PLACED)
                } else {
                    shot = image
                    placing = start.droppedAt ?: originNow
                    placedBlind = start.droppedAt == null && !located
                    placeMoved = false
                    stage = Stage.Place
                }
            }
        }
    }

    // THE CAMERA ROLL PATH: the photograph's own coordinate, or we ask.
    fun picked(first: ByteArray, p: Collector.Picked, more: List<ByteArray>, moreMonths: List<Int?> = emptyList()) {
        shot = first
        extras = more
        extraMonths = moreMonths
        taken = p.taken
        fromLibrary = true
        val lat = p.lat
        val lng = p.lng
        if ((lat == null || lng == null) && known != null) {
            settle(first, Here(known.lat, known.lng), Fix.PLACED)
            return
        }
        val r = CollectRules.route(cameraShot = false, locationKnown = located, photoHasCoordinate = lat != null && lng != null)
        if (r is CollectRules.Route.Settle && lat != null && lng != null) {
            settle(first, Here(lat, lng), r.fix)
        } else {
            placing = start.droppedAt ?: origin
            placedBlind = start.droppedAt == null && !located
            placeMoved = false
            stage = Stage.Place
        }
    }

    // The camera inside the app (InAppCamera.kt) writes into our cache; read,
    // downsized, deleted. The app stays on screen, so Android does not end it
    // behind the camera; Collector.rescueShot still hands back a shot left over.
    val file = remember { Collector.shotFile(context.cacheDir) }
    var libraryInstead by remember { mutableStateOf(false) }
    val camera = rememberInAppCamera(onChooseInstead = { libraryInstead = true }) { ok ->
        if (!ok) return@rememberInAppCamera
        reading = true
        scope.launch {
            val raw = runCatching { file.readBytes() }.getOrNull()
            file.delete()
            // A copy in the phone's gallery, as the iPhone keeps one in Photos (CameraRoll).
            raw?.let { app.ancienttrees.account.CameraRoll.keep(context, it) }
            val jpeg = raw?.let { Collector.downsized(it) }
            if (jpeg != null) awaitExact()
            reading = false
            if (jpeg != null) resolve(jpeg)
        }
    }
    fun takeIn(uris: List<android.net.Uri>) {
        if (uris.isEmpty()) return
        reading = true
        scope.launch {
            val all = uris.mapNotNull { Collector.read(context, it) }
            val first = all.firstOrNull()
            val firstJpeg = first?.let { Collector.downsized(it.raw) }
            // Each further one with the month its own file says (2026-11-20).
            val rest = all.drop(1).mapNotNull { p -> Collector.downsized(p.raw)?.let { it to Collector.month(p.taken) } }
            reading = false
            if (first != null && firstJpeg != null) picked(firstJpeg, Collector.placed(first, all.drop(1)), rest.map { it.first }, rest.map { it.second })
        }
    }
    // The sheet's own launcher only where no root takes the pick (previews, tests).
    val ownLibrary = rememberGalleryPick(1 + Collector.MAX_EXTRAS) { takeIn(it) }
    val library: () -> Unit = {
        val viaRoot = host.pickPhotos
        if (viaRoot != null) viaRoot(PendingPick.of(start)) { takeIn(it) } else ownLibrary()
    }

    val locationStep = rememberLocationStep()
    fun openCamera() {
        if (!host.signedIn) {
            host.needsSignIn { }
            return
        }
        locationStep.before(located || known != null || start.droppedAt != null) {
            runCatching { camera.launch(file) }
        }
    }

    fun openLibrary() {
        if (!host.signedIn) {
            host.needsSignIn { }
            return
        }
        library()
    }
    // "Choose a photo instead" from a refused camera, or a phone without one.
    LaunchedEffect(libraryInstead) {
        if (libraryInstead) {
            libraryInstead = false
            openLibrary()
        }
    }

    // THE "I AM NOT SURE" ANSWER: no tick, the photograph and the shortlist go to us.
    fun notSure() {
        if (!host.signedIn) {
            host.needsSignIn { }
            return
        }
        // GOES ON (Hidde, 2026-12-01: "dan moet je gewoon doorgaan met de flow, net
        // zoals bij de rest"): to the page a new tree opens on, the shortlist on top
        // and Send at the foot (DraftTree's unsure page, Collector.saveUnsure). Still
        // no tick and no new tree; the shortlist is the trees near you, whatever was
        // typed into the search.
        val h = at ?: origin
        val picks = shortlist
        val d = dated()
        host.openDraft(
            Collector.Draft(
                id = Collector.newId(), name = picks.firstOrNull()?.name ?: context.getString(R.string.cf_unplaced),
                lat = h.lat, lng = h.lng, jpeg = shot, extras = extras, taken = d.date, fixNote = fix.note,
                place = placePhrase(h), takenBasis = d.basis, extraMonths = extraMonths,
                unsureOf = picks.map { it.id }, photoFrom = photoFrom(),
            ),
        )
        extras = emptyList()
        extraMonths = emptyList()
        shot = null
        onDismiss()
    }

    // A FAR PICK IS A PIN CORRECTION as well as a find (PlacePin's channel).
    fun reportPin(t: Tree, h: Here) {
        pinReported = true
        val metres = (Geo.km(h.lat, h.lng, t.lat, t.lng) * 1000).toInt()
        val note = fix.note
        scope.launch {
            Submission.correction(
                t.city, t.name, String.format(Locale.ROOT, "%.6f, %.6f (%s)", h.lat, h.lng, note),
                "Collected with a photograph $metres m from the published position, " +
                    "picked from the closest trees because none of ours was pinned within 400 m. " +
                    "Our pin was ${if (t.precision == Precision.CONFIRMED) "marked confirmed" else "marked approximate"}.",
                t.url, host.account.fresh()?.accessToken,
            )
        }
    }

    // The sweep's states, each with a stand-in photograph (a simulator has no camera).
    LaunchedEffect(Unit) {
        val stand = ByteArray(1)
        val first = CollectRules.nearby(origin.lat, origin.lng, trees).firstOrNull()
            ?: CollectRules.closest(origin.lat, origin.lng, trees).firstOrNull()
        when {
            launch.compare && first != null -> { at = origin; shot = stand; stage = Stage.Compare(first.id) }
            launch.ticked && first != null -> {
                at = origin; pinReported = CollectRules.isFar(origin.lat, origin.lng, first); shot = stand
                if (launch.send != null) {
                    newFind = false
                    sentPhotos = listOf(R.drawable.hero_1, R.drawable.hero_2).mapNotNull { r ->
                        runCatching { context.resources.openRawResource(r).use { it.readBytes() } }.getOrNull()
                    }
                }
                stage = Stage.Ticked(first.id)
            }
            launch.describe -> { at = origin; shot = null; startDraft(force = true) }
            // A real picture for "Your photo" (hero_1), so the strip shows in the frames.
            launch.identify -> {
                at = origin
                shot = runCatching { context.resources.openRawResource(R.drawable.hero_1).use { it.readBytes() } }.getOrNull() ?: stand
                stage = Stage.Identify
            }
            launch.place -> { fromLibrary = true; placing = origin; placedBlind = !located; placeMoved = false; stage = Stage.Place }
            start.shotIn != null -> resolve(start.shotIn)
            start.pickedIn != null -> Collector.downsized(start.pickedIn.raw)?.let { picked(it, start.pickedIn, start.pickedMore, start.pickedMoreMonths) }
        }
    }

    fun closeTapped() {
        if (hasWork) confirmingDiscard = true else onDismiss()
    }

    // A SWIPE CANNOT THROW IT AWAY EITHER (Hidde, 2026-08-29): with a photograph
    // in hand, every way out goes through the one control that asks.
    val workNow by rememberUpdatedState(hasWork)
    val sheet = rememberModalBottomSheetState(
        skipPartiallyExpanded = true,
        confirmValueChange = { v -> if (v == SheetValue.Hidden && workNow) { confirmingDiscard = true; false } else true },
    )
    AppSheet(
        onDismissRequest = {
            if (workNow) {
                confirmingDiscard = true
                scope.launch { sheet.show() }
            } else {
                onDismiss()
            }
        },
        sheetState = sheet,
        containerColor = brand.ground,
        properties = ModalBottomSheetProperties(shouldDismissOnBackPress = true),
        // At its tallest it stops at the safe area's top, as the iPhone's .large
        // detent: the map stays in a strip above it (collect-place, collect-identify).
        modifier = Modifier.statusBarsPadding().testTag("spot-sheet"),
        // The map and list steps take the whole height, edge to edge (.large).
        floating = !(stage == Stage.Place || stage == Stage.Identify),
    ) {
        val tall = stage == Stage.Place || stage == Stage.Identify
        // A STEP CHANGES WITH SWIFTUI'S .snappy (CollectSheet.swift withAnimation(.snappy)):
        // the old step fades out, the new one in, and the sheet grows or shrinks to it.
        // The intro stands 36 up in AppSheet's handle room (see CollectIntro). The
        // lift is on this box, outside animateContentSize, which clips: lifted
        // inside it, the tile was cut at a hard line under the grabber and the X
        // clipped away (2026-11-12, out/parity/android/collect-intro.png).
        // The tall steps likewise come 44 up for their close row 4 under the top
        // (CollectSheet.swift closeRow); lifted inside the clip, their X was cut
        // away and Android showed none (2026-11-12, collect-place, collect-identify).
        val lift by androidx.compose.animation.core.animateDpAsState(
            when {
                // The fitted steps (ticked, unsure, compare) too: on the iPhone they
                // are BrandSheet's layout, content 36 under the top and the X on
                // the sheet's (CollectSheet.swift, `fits`). Left in the handle's
                // 48, their X stood level with the title, 70 down against 31, and
                // everything 23 low (2026-11-12, the GPU frames).
                stage == Stage.Intro || fits -> 36.dp
                tall -> 44.dp
                else -> 0.dp
            },
            label = "collect-step-lift",
        )
        Box(
            (if (tall) Modifier.fillMaxHeight() else Modifier)
                .layout { m, c ->
                    val t = lift.roundToPx()
                    // A tall step fills the sheet: it is measured 44 taller, so it
                    // keeps its foot when it moves up into the handle's room.
                    val p = m.measure(if (tall && c.hasBoundedHeight) c.copy(maxHeight = c.maxHeight + t, minHeight = minOf(c.minHeight + t, c.maxHeight + t)) else c)
                    layout(p.width, (p.height - t).coerceAtLeast(0)) { p.place(0, -t) }
                }
                .animateContentSize(Motion.snappy()),
        ) {
            androidx.compose.animation.AnimatedContent(
                targetState = stage,
                transitionSpec = {
                    (androidx.compose.animation.fadeIn(Motion.snappy()) togetherWith
                        androidx.compose.animation.fadeOut(Motion.snappy()))
                        .using(androidx.compose.animation.SizeTransform(clip = false) { _, _ -> Motion.snappy() })
                },
                label = "collect-step",
            ) { s ->
            when (s) {
                Stage.Intro -> CollectIntro(
                    about = start.about,
                    addsPhoto = start.addsPhoto,
                    onStart = { openCamera() },
                    onLibrary = { openLibrary() },
                )
                // A late fix for a library photo reopens the map on the region around you
                // (its start and width follow from `placing`), never on your street.
                Stage.Place -> androidx.compose.runtime.key(if (fromLibrary) follow else 0) { PlaceStep(
                    start = (placing ?: origin).let { p ->
                        val o = PinStart.opening(p.lat, p.lng, located || start.droppedAt != null,
                            PinStart.codes(), catalogue,
                            elsewhere = fromLibrary && start.droppedAt == null)
                        Here(o.lat, o.lng)
                    },
                    follow = if (fromLibrary) 0 else follow,
                    trees = trees,
                    onMove = { placing = it },
                    onUserMove = { placeMoved = true },
                    mayPlace = PinStart.mayPlace(dropped = start.droppedAt != null, moved = placeMoved),
                    // Never asked is not refused: the first tap asks (RecentreButton.recentre).
                    // ALLOWED BUT NO FIX YET (ESC-2026-11-28, a reader in Ferrara with
                    // location on): the arrow asked again for a permission already given,
                    // so nothing moved; with permission the map's own locator goes to you.
                    onLocate = { 
                        // The arrow says "here", as on the iPhone; without a fix it said nothing yet.
                        if (located) placeMoved = true
                        if (located || locationAllowed(context)) true else { host.askLocation(); false }
                    },
                    // No fix and nowhere dropped: the start is the Dam-square guess, so the
                    // map opens on a country (Google Maps' unknown-place scale), not a street
                    // in Amsterdam a reader in Italy cannot pan away from.
                    spanMetres = (placing ?: origin).let { p ->
                        PinStart.opening(p.lat, p.lng, located || start.droppedAt != null,
                            PinStart.codes(), catalogue,
                            elsewhere = fromLibrary && start.droppedAt == null).metres
                    },
                    onConfirm = {
                        val c = placing
                        val image = shot
                        if (c != null && image != null) settle(image, c, Fix.PLACED)
                    },
                    onClose = { closeTapped() },
                ) }
                Stage.Identify -> IdentifyStep(
                    here = here,
                    located = at != null || located,
                    candidates = candidates,
                    ownNear = ownNear,
                    mine = host.mine,
                    onYours = { addToYours(it) },
                    nothingNear = nothingNear,
                    shortlist = shortlist,
                    shot = shot,
                    query = query,
                    onQuery = { query = it },
                    // A tap compares, it never picks (CollectSheet.swift; Hidde, 2026-12-23).
                    onCompare = { stage = Stage.Compare(it.id) },
                    onNew = { startDraft() },
                    onNotSure = { notSure() },
                    onClose = { closeTapped() },
                )
                else -> FitStep(onClose = { closeTapped() }) {
                    when (s) {
                        is Stage.Ticked -> catalogue.byId[s.id]?.let { t ->
                            TickedStep(t, newFind, sentPhotos, launch.send ?: claimedId?.let { host.sends.state(it) },
                                pinReported, host, launch.voted, onDone = onDismiss)
                        }
                        Stage.Unsure -> UnsureStep(onDone = onDismiss)
                        is Stage.Compare -> catalogue.byId[s.id]?.let { t ->
                            CompareStep(
                                t = t,
                                here = here,
                                located = at != null || located,
                                onThis = {
                                    val image = shot
                                    val h = at
                                    if (image != null && h != null) {
                                        if (CollectRules.isFar(h.lat, h.lng, t)) reportPin(t, h)
                                        claim(t, image, h)
                                    }
                                },
                                onBack = { stage = Stage.Identify },
                            )
                        }
                        else -> Unit
                    }
                }
            }
            }
        }
    }

    if (confirmingDiscard) {
        BrandSheet(
            title = stringResource(R.string.cf_discard_title),
            message = stringResource(R.string.cf_discard_body),
            onDismiss = { confirmingDiscard = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.cf_discard), SheetKind.DESTRUCTIVE) {
                    confirmingDiscard = false
                    onDismiss()
                },
                SheetButton(stringResource(R.string.cf_keep_editing), SheetKind.SECONDARY) { confirmingDiscard = false },
            ),
        )
    }
}

// MARK: - The intro (CollectIntro.swift)

@Composable
private fun CollectIntro(
    about: String?,
    addsPhoto: Boolean,
    onStart: () -> Unit,
    onLibrary: () -> Unit,
) {
    val brand = Brand.colors
    // CollectSheet.swift: the intro 24 below the sheet's top (.padding(.top, 24),
    // the handle drawn inside), its X at 16 (close.offset(y: -8)). AppSheet's
    // handle keeps 48 here, so the intro comes 36 up (the caller lifts it, outside
    // its clipping box); its tile sat 37 lower.
    Box {
        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 20.dp)
                .padding(top = 12.dp, bottom = 8.dp)
                .navigationBarsPadding(),
        ) {
            SheetIconTile(Sym.PhotoCamera)
            Spacer(Modifier.height(16.dp))
            SheetTitleText(
                stringResource(
                    when {
                        addsPhoto -> R.string.cf_add_photo
                        about == null -> R.string.cf_add_tree
                        else -> R.string.cf_add_this_tree
                    },
                ),
            )
            Text(
                stringResource(if (addsPhoto) R.string.cf_intro_photo else R.string.cf_intro),
                fontSize = 15.sp,
                color = brand.inkSoft,
                textAlign = TextAlign.Center,
                modifier = Modifier.padding(horizontal = 18.dp).padding(top = 8.dp, bottom = 22.dp),
            )
            Column(verticalArrangement = Arrangement.spacedBy(12.dp), modifier = Modifier.fillMaxWidth()) {
                // A long press is the library, the shortcut iNaturalist puts on its camera
                // button (CollectIntro.swift:136); a second way in, never the only one.
                SheetButtonView(SheetButton(stringResource(R.string.cf_take), SheetKind.PRIMARY, Sym.PhotoCamera, action = onStart), Modifier.testTag("add-start"), onLongPress = onLibrary)
                SheetButtonView(SheetButton(stringResource(R.string.cf_choose), SheetKind.SECONDARY, Sym.PhotoLibrary, action = onLibrary), Modifier.testTag("add-library"))
            }
        }
        // No X on Android (the iPhone's centres 38 under the sheet's top): the
        // docked sheet closes by a swipe down, the system back or the scrim, and
        // the intro holds nothing to lose (Sheet.kt, 2026-11-17).
    }
}

@Composable
private fun SheetTitleText(text: String) {
    Text(
        text,
        fontFamily = BrandFace,
        fontWeight = FontWeight.Bold,
        fontSize = 26.sp,
        lineHeight = 31.sp,
        color = Brand.colors.ink,
        textAlign = TextAlign.Center,
        style = headlineStyle(),
        modifier = Modifier.padding(horizontal = 18.dp).semantics { heading() },
    )
}

@Composable
private fun SheetMessageText(text: String) {
    Text(text, fontSize = 15.sp, color = Brand.colors.inkSoft, textAlign = TextAlign.Center, modifier = Modifier.padding(top = 8.dp))
}

@Composable
private fun SheetFootnoteText(text: String) {
    Text(text, fontSize = 13.sp, color = Brand.colors.inkSoft, textAlign = TextAlign.Center, modifier = Modifier.padding(top = 14.dp))
}

/** The one sheet's layout for the steps that answer or ask one thing. */
@Composable
private fun FitStep(onClose: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    Box {
        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            modifier = Modifier
                .fillMaxWidth()
                // 36 under the sheet's top, as the iPhone's .padding(.top, 36): the
                // caller lifts this 36 into the handle's 48, leaving 12; 12 outside
                // the scroll and 12 in it. Outside, so the scroll starts under the
                // grabber: lifted over it, Compose left the covered grabber out of
                // the tree (the measurer found none, as on sign-in).
                .padding(top = 12.dp)
                .verticalScroll(rememberScrollState())
                .padding(horizontal = 24.dp)
                .padding(top = 12.dp, bottom = 16.dp)
                .navigationBarsPadding(),
            content = content,
        )
        // SheetCloseButton.swift: 8 under the sheet's top in a 44 box, its middle at
        // 30; this 48 box, 12 under the top once lifted, centres there 6 up (its 30
        // circle stays inside the steps' clip; only the box's empty edge is cut).
        SheetCloseButton(onClose, Modifier.align(Alignment.TopEnd).offset(y = (-6).dp))
    }
}

/**
 * The title and the X on one line, the same on every full-height step (CollectSheet.swift
 * stepTitle). The X's middle 40 under the sheet's top, as the iPhone's: 18 above its 44 box;
 * this box is 48, so 11 here (android_spacing, night QA 2026-12-08).
 */
@Composable
private fun StepTitle(text: String, onClose: () -> Unit) {
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier.fillMaxWidth().padding(start = 20.dp, end = 10.dp, top = 11.dp),
    ) {
        Text(
            text, fontFamily = BrandFace, fontWeight = FontWeight.ExtraBold, fontSize = 26.sp, lineHeight = 30.sp,
            color = Brand.colors.ink, modifier = Modifier.weight(1f),
        )
        SheetCloseButton(onClose)
    }
}

// MARK: - Where does it stand

/** "Precise" is on for this app: with only "approximate" no exact fix ever comes. */
internal fun preciseAllowed(context: android.content.Context) =
    androidx.core.content.ContextCompat.checkSelfPermission(context, android.Manifest.permission.ACCESS_FINE_LOCATION) ==
        android.content.pm.PackageManager.PERMISSION_GRANTED

/** Location allowed on this phone, a fix or not. */
internal fun locationAllowed(context: android.content.Context): Boolean =
    context.checkSelfPermission(android.Manifest.permission.ACCESS_FINE_LOCATION) == android.content.pm.PackageManager.PERMISSION_GRANTED ||
        context.checkSelfPermission(android.Manifest.permission.ACCESS_COARSE_LOCATION) == android.content.pm.PackageManager.PERMISSION_GRANTED

@Composable
private fun PlaceStep(
    start: Here,
    /** Raised when the map should go to [start] by itself (the fix arrived). */
    follow: Int,
    trees: List<Tree>,
    onMove: (Here) -> Unit,
    /** A finger moved the map (TreeMapView's onUserMove). */
    onUserMove: () -> Unit,
    /** True when the map may go to the person; false when it asked instead. */
    onLocate: () -> Boolean,
    onConfirm: () -> Unit,
    onClose: () -> Unit,
    /** The person has put the pin somewhere (PinStart.mayPlace). */
    mayPlace: Boolean,
    /** A street around a spot we know; a country when the start is only the Dam-square guess. */
    spanMetres: Double = 400.0,
) {
    val brand = Brand.colors
    var recentre by remember { mutableIntStateOf(0) }
    // ZOOMED OUT, THE BUTTON ZOOMS IN (OpenStreetMap's editor, "Zoom in to edit";
    // CONVENTIONS.md): a pin set on a whole region is kilometres off.
    var wide by remember { mutableStateOf(PinStart.tooWide(spanMetres)) }
    var zoomIn by remember { mutableIntStateOf(0) }
    var typing by remember { mutableStateOf(false) }
    val ready = wide || mayPlace
    Column(Modifier.fillMaxSize()) {
        StepTitle(stringResource(R.string.cf_where), onClose)
        Column(Modifier.padding(horizontal = 20.dp).padding(bottom = 12.dp)) {
            Text(stringResource(R.string.cf_place_reason), fontSize = 15.sp, color = brand.inkSoft)
        }
        Box(Modifier.fillMaxWidth().weight(1f)) {
            PinPicker(
                start = start,
                trees = CollectRules.nearby(start.lat, start.lng, trees),
                spanMetres = spanMetres,
                onMove = onMove,
                onUserMove = onUserMove,
                modifier = Modifier.fillMaxSize(),
                recentre = recentre + follow,
                onWide = { wide = it },
                zoomIn = zoomIn,
                onTyping = { typing = it },
            )
            // THE LOCATE ARROW, as every TreeMap on the iPhone carries it
            // (TreeMap.showsRecentre): trailing 12, and above the confirm button
            // with the iPhone's 18 points of air (its 120 from the bottom edge
            // less the 102 the button and the home indicator take there).
            if (!typing) RecentreButton(
                onClick = { if (onLocate()) recentre++ },
                modifier = Modifier
                    .align(Alignment.BottomEnd)
                    .navigationBarsPadding()
                    .padding(end = 12.dp, bottom = 86.dp)
                    .testTag("map-recentre"),
            )
            if (!typing) Box(
                contentAlignment = Alignment.Center,
                modifier = Modifier
                    .align(Alignment.BottomCenter)
                    .padding(horizontal = 20.dp)
                    .padding(bottom = 20.dp)
                    .navigationBarsPadding()
                    .fillMaxWidth()
                    .height(48.dp)
                    .clip(RoundedCornerShape(50))
                    .clickable(enabled = ready, role = Role.Button) { if (wide) zoomIn++ else onConfirm() }
                    // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
                    .background(if (ready) brand.moss else brand.surfaceMuted, RoundedCornerShape(50))
                    .testTag("collect-place-confirm"),
            ) {
                Text(
                    stringResource(if (wide) R.string.cf_zoom_to_tree else if (ready) R.string.cf_tree_is_here else R.string.cf_move_to_tree),
                    fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = if (ready) brand.onMoss else brand.inkSoft,
                )
            }
        }
    }
}

// MARK: - Which one is it

/**
 * WHICH ONE IS IT, REDESIGNED (Hidde, 2026-12-01; drafts/design-2026-12-01-which-tree,
 * CONVENTIONS.md "Which one is it: the distance decides what leads"). The title and
 * the close button on one line, as Apple's and Google's map sheets carry them; your
 * own photograph as a wide strip with its own label, never a tile like the trees,
 * so it is something to compare with and not a fourth choice (it matters most for a
 * photo from your library, taken days before); the search always; and the foot
 * always in reach: the green answer to the title (a new one), and while one of ours stands within 80 m
 * the quiet "I'm not sure which", which goes on to the tree page instead of ending.
 * Within 80 m the list leads ("Is it one of these?"); further, "A new tree?" under your
 * own photograph, and ours wait behind one grey line (CollectSheet.swift showOurs; Hidde,
 * 2026-12-23: three of ours under a photograph drew the tap, and one tap picked one).
 */
@Composable
private fun IdentifyStep(
    here: Here,
    located: Boolean,
    candidates: List<Tree>,
    ownNear: List<OwnSighting>,
    mine: MyTrees?,
    onYours: (OwnSighting) -> Unit,
    nothingNear: Boolean,
    /** The trees near you whatever is typed: what the screen's line talks about. */
    shortlist: List<Tree>,
    shot: ByteArray?,
    query: String,
    onQuery: (String) -> Unit,
    onCompare: (Tree) -> Unit,
    onNew: () -> Unit,
    onNotSure: () -> Unit,
    onClose: () -> Unit,
) {
    val brand = Brand.colors
    val searchKeyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
    // The list the screen talks about is the one near you, never search results.
    val near = if (nothingNear) emptyList() else shortlist
    val leads = CollectRules.listLeads(here.lat, here.lng, near)
    var showOurs by remember { mutableStateOf(false) }
    // The search is open: Back where the magnifying glass was, as in the map's own
    // bar, to where you came from (CollectSheet.swift `searching`; Hidde, 2026-12-30).
    val searchFocus = androidx.compose.ui.platform.LocalFocusManager.current
    var searchFocused by remember { mutableStateOf(false) }
    val searching = searchFocused || query.isNotEmpty() || (!leads && showOurs)
    fun leaveSearch() { searchFocus.clearFocus(); searchKeyboard?.hide(); onQuery(""); showOurs = false }
    androidx.activity.compose.BackHandler(enabled = searching) { leaveSearch() }
    // A tree of yours right here is the question, also when one of ours stands further on
    // (CollectSheet.swift yoursLead, 2026-12-30).
    val yoursLead = !leads && ownNear.isNotEmpty()
    val nearCount = (if (leads) near.size else 0) + ownNear.size
    val intro = when {
        yoursLead -> stringResource(R.string.cf_blurb_yours)
        leads && near.size == 1 -> stringResource(R.string.cf_near_one,
            CollectRules.distance(CollectRules.withinMetres(here.lat, here.lng, near), Units.now))
        leads -> stringResource(R.string.cf_near_many,
            stringArrayResource(R.array.cf_count)[(near.size - 2).coerceIn(0, 3)],
            CollectRules.distance(CollectRules.withinMetres(here.lat, here.lng, near), Units.now))
        else -> CollectRules.nearestTree(here.lat, here.lng, shortlist, withinKm = 3.0)?.let { (_, km) ->
            stringResource(R.string.cf_far_intro, CollectRules.distance((km * 1000).toInt(), Units.now))
        }
    }
    Column(Modifier.fillMaxSize()) {
        StepTitle(stringResource(if (!leads && !yoursLead) R.string.cf_new_tree_q else if (nearCount == 1) R.string.cf_is_it_one else R.string.cf_is_it_these), onClose)
        Column(
            verticalArrangement = Arrangement.spacedBy(14.dp),
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
                .verticalScroll(rememberScrollState())
                .padding(horizontal = 20.dp)
                .padding(top = 12.dp, bottom = 16.dp),
        ) {
            val photo = remember(shot) { shot?.takeIf { it.size > 1 }?.let { android.graphics.BitmapFactory.decodeByteArray(it, 0, it.size) } }
            if (photo != null) {
                Box(Modifier.fillMaxWidth().height(if (leads || searching) 128.dp else 300.dp).clip(RoundedCornerShape(16.dp)).testTag("collect-your-photo")) {
                    androidx.compose.foundation.Image(
                        photo.asImageBitmap(), null,
                        contentScale = androidx.compose.ui.layout.ContentScale.Crop, modifier = Modifier.fillMaxSize(),
                    )
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(4.dp),
                        modifier = Modifier
                            .align(Alignment.BottomStart)
                            .padding(10.dp)
                            .background(brand.surface, RoundedCornerShape(50))
                            .padding(horizontal = 9.dp, vertical = 5.dp),
                    ) {
                        Icon(Sym.PhotoCamera, null, tint = brand.moss, modifier = Modifier.size(15.dp))
                        Text(stringResource(R.string.cf_your_photo), fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
                    }
                }
            }
            intro?.let { Text(it, fontSize = 15.sp, lineHeight = 21.sp, color = brand.inkSoft) }
            if (mine != null) {
                ownNear.forEachIndexed { i, s ->
                    OwnRow(s, here, mine, Modifier.clickable(role = Role.Button) { onYours(s) }.testTag("collect-yours-$i"))
                }
            }
            if (!leads && !showOurs) {
                Column(Modifier.fillMaxWidth().clickable(role = Role.Button) { showOurs = true }.testTag("collect-one-of-ours")) {
                    HorizontalDivider(color = brand.hairline)
                    Row(Modifier.fillMaxWidth().heightIn(min = 52.dp), verticalAlignment = Alignment.CenterVertically) {
                        Text(stringResource(R.string.cf_or_ours), fontSize = 16.sp, color = brand.inkSoft, modifier = Modifier.weight(1f))
                        Icon(Sym.KeyboardArrowDown, null, tint = brand.inkSoft, modifier = Modifier.size(22.dp))
                    }
                    HorizontalDivider(color = brand.hairline)
                }
            } else {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier
                        .fillMaxWidth()
                        .heightIn(min = 44.dp)
                        .background(brand.surfaceMuted, RoundedCornerShape(14.dp))
                        .padding(horizontal = 12.dp),
                ) {
                    if (searching) {
                        val backSaid = stringResource(R.string.back)
                        Box(
                            contentAlignment = Alignment.Center,
                            modifier = Modifier.size(width = 22.dp, height = 44.dp)
                                .clickable(interactionSource = remember { androidx.compose.foundation.interaction.MutableInteractionSource() }, indication = null, role = Role.Button) { leaveSearch() }
                                .semantics { contentDescription = backSaid }.testTag("collect-search-back"),
                        ) { Icon(Sym.ArrowBack, null, tint = brand.ink, modifier = Modifier.size(22.dp)) }
                    } else Icon(Sym.Search, null, tint = brand.inkSoft, modifier = Modifier.size(20.dp))
                    Spacer(Modifier.width(8.dp))
                    Box(Modifier.weight(1f)) {
                        BasicTextField(
                            value = query,
                            onValueChange = onQuery,
                            singleLine = true,
                            textStyle = sfStyle(fontSize = 16.sp, color = brand.ink),
                            cursorBrush = SolidColor(brand.moss),
                            // Autocorrect off and a Search key that puts the keyboard away
                            // (CollectSheet.swift: .autocorrectionDisabled, .submitLabel(.search)).
                            keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(autoCorrectEnabled = false, imeAction = androidx.compose.ui.text.input.ImeAction.Search),
                            keyboardActions = androidx.compose.foundation.text.KeyboardActions(onSearch = { searchKeyboard?.hide() }),
                            modifier = Modifier.fillMaxWidth().onFocusChanged { searchFocused = it.isFocused }.testTag("collect-search"),
                        )
                        if (query.isEmpty()) Text(stringResource(R.string.cf_search), fontSize = 16.sp, color = brand.inkSoft)
                    }
                }
                if (candidates.isEmpty() && query.trim().length >= 2) {
                    Text(stringResource(R.string.cf_none_called), fontSize = 13.sp, color = brand.inkSoft)
                }
            }
            val compass = stringArrayResource(R.array.cf_compass)
            if (!leads && showOurs && candidates.isNotEmpty() && query.isBlank()) {
                Text(stringResource(R.string.cf_or_ours), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.inkSoft,
                    modifier = Modifier.padding(top = 4.dp))
            }
            if (leads || showOurs) candidates.forEachIndexed { i, t ->
                // One row, one button: a tap compares (CollectSheet.swift, 2026-12-30).
                CandidateRow(t, here, located, compass, Modifier.clickable(role = Role.Button) { onCompare(t) }.testTag("collect-candidate-$i"))
            }
        }
        // THE FOOT, always in reach: one green button, and the quiet way out while
        // one of ours stands close enough to be unsure between.
        Column(Modifier.fillMaxWidth().background(brand.ground).navigationBarsPadding()) {
            HorizontalDivider(color = brand.hairline)
            SheetButtonView(
                SheetButton(
                    stringResource(if (!leads && !yoursLead) R.string.cf_yes_add else if (nearCount == 1) R.string.cf_no_new else R.string.cf_none_new),
                    SheetKind.PRIMARY, null, action = onNew,
                ),
                Modifier.padding(start = 20.dp, end = 20.dp, top = 14.dp, bottom = if (leads) 0.dp else 16.dp).testTag("collect-none-of-these"),
            )
            if (leads) {
                SheetButtonView(
                    SheetButton(stringResource(R.string.cf_not_sure), SheetKind.QUIET, null, action = onNotSure),
                    Modifier.padding(horizontal = 20.dp).padding(top = 4.dp, bottom = 8.dp).testTag("collect-not-sure"),
                )
            }
        }
    }
}


/** ownRow: a tree you added, in the same card as ours: your photograph, its name, how far. */
@Composable
private fun OwnRow(s: OwnSighting, here: Here, mine: MyTrees, modifier: Modifier) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.Top,
        modifier = Modifier
            .fillMaxWidth()
            .then(modifier)
            .padding(vertical = 4.dp),
    ) {
        OwnPhoto(s, mine, Modifier.size(56.dp).clip(RoundedCornerShape(11.dp)), maxSide = 168) {
            Box(Modifier.size(56.dp).clip(RoundedCornerShape(11.dp)).background(brand.surfaceMuted))
        }
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(3.dp)) {
            Text(OwnSighting.oneLine(s.name), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink)
            val metres = (Geo.km(here.lat, here.lng, s.lat, s.lng) * 1000).toInt()
            Text(stringResource(R.string.cf_your_tree_at, CollectRules.distance(metres, Units.now)), fontSize = 13.sp, color = brand.inkSoft)
        }
        Spacer(Modifier.width(8.dp))
        Box(Modifier.height(56.dp), contentAlignment = Alignment.Center) { Icon(Sym.ChevronRight, null, tint = brand.moss, modifier = Modifier.size(20.dp)) }
    }
}

/** "Lime · 325 m south": the direction turns a distance into an instruction. */
@Composable
private fun candidateLabel(t: Tree, here: Here, located: Boolean, compass: Array<String>): String {
    if (!located) return t.shownCommonName
    val metres = (Geo.km(here.lat, here.lng, t.lat, t.lng) * 1000).toInt()
    val d = CollectRules.compass(here.lat, here.lng, t.lat, t.lng)
    val dir = if (d >= 0) " " + compass[d] else ""
    return "${t.shownCommonName} · ${CollectRules.distance(metres, Units.now)}$dir"
}

@Composable
private fun CandidateRow(t: Tree, here: Here, located: Boolean, compass: Array<String>, modifier: Modifier) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.Top,
        modifier = Modifier
            .fillMaxWidth()
            .then(modifier)
            .padding(vertical = 4.dp),
    ) {
        val p = t.photo
        Box(Modifier.size(56.dp).clip(RoundedCornerShape(11.dp)).background(brand.surfaceMuted), contentAlignment = Alignment.Center) {
            if (p != null) {
                RemoteImage(p.card, null, Modifier.fillMaxSize())
            } else {
                SpeciesMark(t.commonName, brand.moss, Modifier.fillMaxSize())
            }
        }
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(3.dp)) {
            Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink)
            Text(candidateLabel(t, here, located, compass), fontSize = 13.sp, color = brand.inkSoft)
            // What tells it apart is on the compare screen, a tap away.
            if (t.precision == Precision.APPROXIMATE) {
                Text(stringResource(R.string.cf_rough_row), fontSize = 13.sp, color = brand.inkSoft)
            }
        }
        Spacer(Modifier.width(8.dp))
        Box(Modifier.height(56.dp), contentAlignment = Alignment.Center) { Icon(Sym.ChevronRight, null, tint = brand.moss, modifier = Modifier.size(20.dp)) }
    }
}

// MARK: - Is this the one

@Composable
private fun ColumnScope.CompareStep(t: Tree, here: Here, located: Boolean, onThis: () -> Unit, onBack: () -> Unit) {
    val brand = Brand.colors
    val compass = stringArrayResource(R.array.cf_compass)
    SheetTitleText(t.shownName)
    SheetMessageText(candidateLabel(t, here, located, compass))
    t.photo?.let { p ->
        RemoteImage(p.full, null, Modifier.padding(top = 18.dp).fillMaxWidth().height(220.dp).clip(RoundedCornerShape(14.dp)))
    }
    if (t.howToRecognise.isNotEmpty()) {
        Column(
            verticalArrangement = Arrangement.spacedBy(4.dp),
            modifier = Modifier
                .padding(top = 18.dp)
                .fillMaxWidth(),
        ) {
            Text(stringResource(R.string.cf_how_find), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 13.sp, color = brand.inkSoft)
            Text(t.howToRecognise, fontSize = 15.sp, color = brand.ink)
        }
    }
    if (CollectRules.isFar(here.lat, here.lng, t)) {
        val metres = (Geo.km(here.lat, here.lng, t.lat, t.lng) * 1000).toInt()
        SheetFootnoteText(stringResource(R.string.cf_pin_far, CollectRules.distance(metres, Units.now)))
    }
    SheetButtonView(SheetButton(stringResource(R.string.cf_this_one), SheetKind.PRIMARY, null, action = onThis), Modifier.padding(top = 22.dp).testTag("collect-this-is-the-one"))
    SheetButtonView(SheetButton(stringResource(R.string.cf_back_to_list), SheetKind.QUIET, null, action = onBack), Modifier.padding(top = 12.dp))
    if (t.precision == Precision.APPROXIMATE) {
        SheetFootnoteText(
            stringResource(if (t.photo == null && t.howToRecognise.isEmpty()) R.string.cf_foot_nothing else R.string.cf_foot_rough),
        )
    }
}

// MARK: - Thank you, that helps

@Composable
private fun ColumnScope.UnsureStep(onDone: () -> Unit) {
    SheetIconTile(Sym.SendFill)
    Spacer(Modifier.height(16.dp))
    SheetTitleText(stringResource(R.string.cf_thanks))
    SheetMessageText(stringResource(R.string.cf_unsure_message))
    SheetButtonView(SheetButton(stringResource(R.string.cf_done), SheetKind.PRIMARY, null, action = onDone), Modifier.padding(top = 22.dp).testTag("collect-unsure-done"))
    SheetFootnoteText(stringResource(R.string.cf_unsure_foot))
}

// MARK: - You found one of ours

@Composable
private fun ColumnScope.TickedStep(t: Tree, newFind: Boolean, photos: List<ByteArray>, sendState: PhotoSends.State?, pinReported: Boolean, host: CollectHost, voted: Boolean, onDone: () -> Unit) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    val notes = remember { TreeNotes() }
    var noteText by remember { mutableStateOf("") }
    var sending by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    LaunchedEffect(t.id) { notes.load(t.id, host.account.fresh()?.accessToken) }

    SheetIconTile(if (newFind) Sym.VerifiedFill else Sym.ImageFill)
    Spacer(Modifier.height(16.dp))
    // "You found the Wilhelminalinde", as English writes it mid-sentence (CollectSheet.midSentence).
    SheetTitleText(if (newFind) stringResource(R.string.cf_you_found, CollectRules.midSentence(t.shownName)) 
        else if (photos.size > 1) stringResource(R.string.cf_photos_added, photos.size, CollectRules.midSentence(t.shownName))
        else stringResource(R.string.cf_photo_added, CollectRules.midSentence(t.shownName)))
    val age = CollectRules.ageNeedsOld(t.age)?.let { needs -> if (needs) stringResource(R.string.cf_age_old, t.age!!.trim()) else t.age!!.trim() }
    SheetMessageText(listOfNotNull(t.shownCommonName.ifEmpty { null }, age).joinToString(", "))
    if (sendState != null && photos.isNotEmpty()) SendRow(photos, sendState)
    if (pinReported) SheetFootnoteText(stringResource(R.string.cf_pin_thanks))

    val vote = if (voted) "up" else host.votes.vote(t.id)
    WorthTheTripAsk(t, vote, host, Modifier.padding(top = 20.dp))
    if (vote.isNotEmpty() && (notes.mine == null || sending)) {
        Column(Modifier.padding(top = 16.dp).fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            // The field IS the grey box (TextEditor at minHeight 96), so a tap anywhere
            // in it focuses it; PlaceBox's NoteField does the same.
            BasicTextField(
                value = noteText,
                onValueChange = { noteText = it },
                textStyle = sfStyle(fontSize = 16.sp, color = brand.ink),
                cursorBrush = SolidColor(brand.moss),
                modifier = Modifier
                    .fillMaxWidth()
                    .heightIn(min = 96.dp)
                    .background(brand.surfaceMuted, RoundedCornerShape(14.dp))
                    .padding(horizontal = 15.dp, vertical = 16.dp)
                    .testTag("collect-note-field"),
                decorationBox = { inner ->
                    Box {
                        if (noteText.isEmpty()) {
                            Text(stringResource(R.string.cf_note_hint), fontSize = 16.sp, color = brand.inkSoft.copy(alpha = 0.7f))
                        }
                        inner()
                    }
                },
            )
            if (failed) Text(stringResource(R.string.cf_note_failed), fontSize = 13.sp, color = brand.inkSoft)
        }
    }
    val typed = noteText.trim()
    if (typed.isEmpty()) {
        SheetButtonView(SheetButton(stringResource(R.string.cf_done), SheetKind.PRIMARY, null, action = onDone), Modifier.padding(top = 22.dp).testTag("collect-done"))
    } else {
        SheetButtonView(
            SheetButton(stringResource(if (sending) R.string.cf_adding else R.string.cf_add_note), SheetKind.PRIMARY, null) {
                if (sending) return@SheetButton
                sending = true; failed = false
                scope.launch {
                    val token = host.account.fresh()?.accessToken
                    val ok = token != null && notes.save(t.id, typed.take(1000), token)
                    sending = false
                    if (ok) onDone() else failed = true
                }
            },
            Modifier.padding(top = 22.dp).testTag("collect-note-send"),
        )
    }
    if (t.url.isNotEmpty()) {
        SheetButtonView(
            SheetButton(stringResource(R.string.cf_share), SheetKind.SECONDARY, Sym.Share) { host.share(t) },
            Modifier.padding(top = 12.dp).testTag("collect-share"),
        )
    }
}

/**
 * EACH PHOTOGRAPH, AND WHETHER IT HAS GONE (CollectSheet.swift sendRow; Hidde, 2026-12-03,
 * after a reader tapped Save again because nothing said his photograph had left the phone).
 * Google Photos and WhatsApp show the state on the item itself: a spinner while it goes, a
 * tick once it is there, a clock while it waits.
 */
@Composable
private fun SendRow(photos: List<ByteArray>, state: PhotoSends.State) {
    val brand = Brand.colors
    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(10.dp),
        modifier = Modifier.padding(top = 16.dp),
    ) {
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            for (photo in photos.take(4)) {
                val picture by androidx.compose.runtime.produceState<android.graphics.Bitmap?>(null, photo) {
                    value = kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Default) { thumb(photo, 240) }
                }
                Box(Modifier.size(64.dp)) {
                    val shape = RoundedCornerShape(12.dp)
                    picture?.let {
                        androidx.compose.foundation.Image(
                            it.asImageBitmap(), null,
                            contentScale = androidx.compose.ui.layout.ContentScale.Crop,
                            modifier = Modifier.fillMaxSize().clip(shape),
                        )
                    } ?: Box(Modifier.fillMaxSize().background(brand.surfaceMuted, shape))
                    SendBadge(state, Modifier.align(Alignment.BottomEnd).padding(4.dp))
                }
            }
        }
        Text(
            stringResource(when (state) {
                PhotoSends.State.SENDING -> R.string.cf_sending
                PhotoSends.State.SENT -> R.string.cf_sent
                PhotoSends.State.WAITING -> if (photos.size > 1) R.string.cf_waiting_many else R.string.cf_waiting
            }),
            fontSize = 13.sp, lineHeight = 18.sp, color = brand.inkSoft, textAlign = androidx.compose.ui.text.style.TextAlign.Center,
            modifier = Modifier.testTag("collect-send-state"),
        )
    }
}

/** Fixed colours: the disc is white in light and dark alike. */
@Composable
private fun SendBadge(state: PhotoSends.State, modifier: Modifier) {
    val dark = Color(0xFF262626)
    Box(
        contentAlignment = Alignment.Center,
        modifier = modifier
            .size(22.dp)
            .shadow(2.dp, CircleShape)
            .background(if (state == PhotoSends.State.SENT) Brand.colors.moss else Color.White, CircleShape),
    ) {
        when (state) {
            PhotoSends.State.SENDING -> androidx.compose.material3.CircularProgressIndicator(color = dark, strokeWidth = 1.5.dp, modifier = Modifier.size(12.dp))
            PhotoSends.State.SENT -> Icon(Sym.CheckBold, null, tint = Color.White, modifier = Modifier.size(15.dp))
            PhotoSends.State.WAITING -> Icon(Sym.ScheduleSemibold, null, tint = dark, modifier = Modifier.size(16.dp))
        }
    }
}

/** [jpeg] decoded no smaller than [side] on its short side, for a tile. */
private fun thumb(jpeg: ByteArray, side: Int): android.graphics.Bitmap? = runCatching {
    val o = android.graphics.BitmapFactory.Options().apply { inJustDecodeBounds = true }
    android.graphics.BitmapFactory.decodeByteArray(jpeg, 0, jpeg.size, o)
    var sample = 1
    while (minOf(o.outWidth, o.outHeight) / (sample * 2) >= side) sample *= 2
    android.graphics.BitmapFactory.decodeByteArray(jpeg, 0, jpeg.size, android.graphics.BitmapFactory.Options().apply { inSampleSize = sample })
}.getOrNull()

/** WorthTheTripAsk (Kit/WorthIt.swift): the thumbs stay, the chosen one filled. */
@Composable
private fun WorthTheTripAsk(t: Tree, vote: String, host: CollectHost, modifier: Modifier) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(10.dp), modifier = modifier.testTag("worth-the-trip")) {
        Text(stringResource(R.string.cf_worth), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            for ((value, label) in listOf("up" to R.string.cf_worth_yes, "down" to R.string.cf_worth_no)) {
                val chosen = vote == value
                val text = stringResource(label)
                // hand.thumbsup / down at 20 semibold (WorthTheTripAsk).
                val icon = when {
                    value == "up" && chosen -> Sym.ThumbUpFillSemibold
                    value == "up" -> Sym.ThumbUpSemibold
                    chosen -> Sym.ThumbDownFillSemibold
                    else -> Sym.ThumbDownSemibold
                }
                Box(
                    contentAlignment = Alignment.Center,
                    modifier = Modifier
                        .width(64.dp)
                        .height(44.dp)
                        .background(if (chosen) brand.moss.copy(alpha = 0.12f) else brand.surfaceMuted, CircleShape)
                        .clip(CircleShape)
                        .clickable(role = Role.Button) {
                            if (!host.signedIn) { host.needsSignIn { }; return@clickable }
                            if (chosen) return@clickable
                            val before = host.votes.vote(t.id)
                            host.votes.setVote(t.id, value)
                            host.counts.record(t.id, before, if (value == "up") "up" else "")
                            scope.launch {
                                Submission.feedback(t.city, Submission.treeField(t.id, t.name),
                                    if (value == "up") "worth it" else "not worth it", host.account.fresh()?.accessToken)
                            }
                        }
                        .semantics { contentDescription = text }
                        .testTag("worth-the-trip-$value"),
                ) {
                    Icon(icon, null, tint = if (chosen) brand.moss else brand.ink, modifier = Modifier.size(27.dp))
                }
            }
        }
    }
}
