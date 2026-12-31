// One tree, and the two actions that matter under it: ported from ios
// Screens/TreeDetail.swift, line by line, for the trees of ours. Every ruling
// behind a size, an order or a word is written beside it in the Swift; this file
// names the Swift piece each part copies so the two can be read side by side.
//
// Not here yet, because the screens they lead to are other sessions' (listed in
// data/android-parity.json): a tree of your own (`mine`, My trees), the place
// pin picker, the city, country and species pages, the library route of Collect.

package app.ancienttrees.ui

import app.ancienttrees.feed.shownCity
import app.ancienttrees.feed.shownCountry
import android.content.ActivityNotFoundException
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.IntrinsicSize
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.requiredHeight
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.statusBarsIgnoringVisibility
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.focus.focusRequester
import androidx.compose.foundation.layout.wrapContentHeight
import androidx.compose.foundation.horizontalScroll
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.compositeOver
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.layout
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.zIndex
import app.ancienttrees.R
import app.ancienttrees.feed.hasShownTitle
import app.ancienttrees.feed.shownName
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.feed.shownCommonName
import app.ancienttrees.account.Account
import app.ancienttrees.account.Measure
import app.ancienttrees.account.MyVotes
import app.ancienttrees.account.Submission
import app.ancienttrees.account.TreeNotes
import app.ancienttrees.account.VoteCounts
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.Precision
import app.ancienttrees.feed.Seasons
import app.ancienttrees.feed.Tree
import kotlinx.coroutines.launch
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.time.format.FormatStyle
import kotlin.math.roundToInt

/** What the page needs from the screen that owns the account and the map. */
class TreePageActions(
    val onBack: () -> Unit,
    val onHeart: () -> Unit,
    /** Collect: sign in first, then the camera (the app's one collect route on Android). */
    val onCollect: () -> Unit,
    val onShare: () -> Unit,
    /** The same page, shared from the photo viewer (campaign "photo", PhotoViewer.swift shareURL). */
    val onSharePhoto: (() -> Unit)? = null,
    /** A place, a species or the tree itself on the map (until those pages are ported). */
    val onGo: (SearchHit) -> Unit,
    /** A nearby tree, pushed on the stack you are on. */
    val onOpenTree: ((Tree) -> Unit)? = null,
    /** Signed out: the sign-in sheet, then [then] once signed in. */
    val onNeedsSignIn: (then: () -> Unit) -> Unit,
    /** Collect from the photo library, then the flow at the photograph (CollectSheet.kt). */
    val onCollectFromLibrary: () -> Unit = {},
    /** The add-photo controls: the collect flow's intro about adding a photo. */
    val onAddPhoto: (() -> Unit)? = null,
    /** The species name: the species page (Species.swift), else the map's filter. */
    val onSpecies: ((String) -> Unit)? = null,
    /** The map of this one tree, pushed on the stack (TreeMapPage.kt, Route.treeMap). */
    val onFullMap: (() -> Unit)? = null,
    /** "Approximate location": the map to move the pin on (PlacePin.swift), else the report sheet. */
    val onPlacePin: (() -> Unit)? = null,
    /** Remove from collected, at once, with Undo in the snackbar (TreeDetail.uncollectWithUndo). */
    val onUncollect: (() -> Unit)? = null,
    /** When this tree was collected (ms), for the sheet's "On 4 October 2026." */
    val collectedAt: Long? = null,
    /** A reader's profile, from a note's name or a photograph's "Photo: name". */
    val onOpenPerson: ((String) -> Unit)? = null,
    /** Your own photographs of this tree, newest first, and where they are read from. */
    val ownShots: List<app.ancienttrees.account.OwnSighting> = emptyList(),
    val myTrees: app.ancienttrees.account.MyTrees? = null,
    /** "Share your photo", once it is on the page; the message is passed in. */
    val onShareOwn: ((app.ancienttrees.account.OwnSighting, String) -> Unit)? = null,
    /** Delete one of your photographs of this tree (the viewer's trash); the tick stays. */
    val onDeleteOwn: ((String) -> Unit)? = null,
    /** The catalogue, for Suggest an edit's species chooser (EditTree.kt SuggestEdit). */
    val catalogue: app.ancienttrees.feed.Catalogue? = null,
    /** A suggestion went: the snackbar's thanks. */
    val onSuggested: (() -> Unit)? = null,
    /** Your note was deleted: "Note deleted" with Undo, which runs [undo] (TreeDetail.deleteNote). */
    val onNoteDeleted: ((undo: () -> Unit) -> Unit)? = null,
)

/**
 * TreeDetail.swift ownRow: the sighting of yours a public tree came from, by the
 * sighting id the feed carries (`sid`), or null when the tree is not yours.
 */
internal fun ownRowOf(sid: String?, rows: List<app.ancienttrees.account.OwnSighting>): app.ancienttrees.account.OwnSighting? {
    val id = sid?.trim()?.takeIf { it.isNotEmpty() } ?: return null
    return rows.firstOrNull { it.id.equals(id, ignoreCase = true) }
}

/** Your photograph as a Photo for the full-screen viewer: the public shared copy. */
private fun ownAsPhoto(s: app.ancienttrees.account.OwnSighting): app.ancienttrees.feed.Photo? {
    val path = s.photo ?: return null
    val url = app.ancienttrees.account.Supa.URL_BASE + "/storage/v1/object/public/shared-sightings/" +
        path.split("/").joinToString("/") { java.net.URLEncoder.encode(it, "UTF-8").replace("+", "%20") }
    return app.ancienttrees.feed.Photo(url, null, null, null, null, null, false, null, null, null)
}

/**
 * TreeDetail.openPerson: a reader's name, tapped. Signed in with the id: their
 * profile. Signed in without one (the page loaded before the session): asked
 * again, never the sign-in sheet. Signed out: sign in first, then the profile
 * it was for (Hidde, 2026-11-17: "accounts worden klikbaar").
 */
private fun openPerson(
    scope: kotlinx.coroutines.CoroutineScope,
    signedIn: Boolean,
    id: String?,
    actions: TreePageActions,
    resolve: suspend () -> String?,
) {
    val open = actions.onOpenPerson ?: return
    if (id != null && signedIn) { open(id); return }
    if (signedIn) { scope.launch { resolve()?.let(open) }; return }
    actions.onNeedsSignIn { scope.launch { resolve()?.let(open) } }
}

/** The blue the pin's own ticket mark wears (TreeDetail.ticketBlue). */
private val TicketBlue = Color(0.18f, 0.42f, 0.66f)

/** How far the white page lies over the picture's foot (TreeDetail.swift lip). */
private val LIP = 20.dp

/** Sightings.metres: 2.4, 3.15, 6. */
fun metres(cm: Int): String {
    var s = String.format(java.util.Locale.ROOT, "%.2f", cm / 100.0)
    while (s.endsWith("0")) s = s.dropLast(1)
    if (s.endsWith(".")) s = s.dropLast(1)
    return s
}

/** TreeDetail.placeDistrict: the district for the line under the name, or null. */
fun placeDistrict(neighbourhood: String, city: String): String? {
    var n = neighbourhood.trim()
    val bracket = n.indexOf('(')
    if (bracket >= 0) n = n.substring(0, bracket).trim()
    if (n.isEmpty() || n.length > 28) return null
    if (n.equals(city, ignoreCase = true)) return null
    return n
}

/** TreeDetail.staysNear: Collect within 200 m, and it gives way again only past 250 m. */
fun staysNear(was: Boolean, km: Double?): Boolean {
    val d = km ?: return false
    return d <= 0.2 || (was && d <= 0.25)
}

/** The distance in the big button: 50 m steps, then one decimal, then whole km. */
fun farLabel(km: Double): String = Units.label(km)


/** Models.swift storyText: the scientific names in italics. */
fun storyText(tree: Tree): AnnotatedString = AnnotatedString.Builder(tree.story).apply {
    for (run in tree.storyLatin) {
        if (run.last < tree.story.length) addStyle(SpanStyle(fontStyle = FontStyle.Italic), run.first, run.last + 1)
    }
}.toAnnotatedString()

private fun openUrl(context: Context, url: String) {
    try {
        context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)))
    } catch (_: ActivityNotFoundException) {
        // Nothing on this phone opens a web address; the button then does nothing.
    }
}

/** Directions.walk: walking directions to the tree, asked once at the root (ui/Directions.kt). */
fun walkTo(context: Context, lat: Double, lng: Double) = Directions.walk(context, lat, lng)

/** Pulls a view up by [top] and lets the next one in by [bottom], as SwiftUI's negative padding does. */
private fun Modifier.pull(top: Dp, bottom: Dp): Modifier = layout { m, c ->
    val p = m.measure(c)
    val t = top.roundToPx()
    val b = bottom.roundToPx()
    layout(p.width, (p.height - t - b).coerceAtLeast(0)) { p.place(0, -t) }
}

@Composable
fun TreeDetail(
    tree: Tree,
    account: Account,
    signedIn: Boolean,
    /** Where the phone is, only from a real fix (kmAway in the Swift). */
    fix: Here?,
    hearted: Boolean,
    collected: Boolean,
    votes: MyVotes,
    counts: VoteCounts,
    actions: TreePageActions,
    openPhotoAtStart: Boolean = false,
    openCollectAtStart: Boolean = false,
) {
    // The story and the lines under Getting there in the app's language, on the
    // phone (ContentTranslation.kt; Hidde, 2026-12-04).
    val ctx = androidx.compose.ui.platform.LocalContext.current
    val translation = remember(tree.id) { ContentTranslation(ctx) }
    // The title and the age as the page shows it go with the story (Hidde, 2026-12-14: "bv de titels
    // vertalen niet"; TreeDetail.swift translatedTexts). The species is not machine-translated: it
    // prints our own name in the app's language (SpeciesShown).
    LaunchedEffect(tree.id) {
        val age = tree.age?.let { Tree.firstAgeClause(it).ifEmpty { it } }.orEmpty()
        // A title we translated ourselves (tree.titles) needs no machine pass.
        translation.prepare(listOf(if (tree.hasShownTitle) "" else tree.name, age, tree.story, tree.howToRecognise, tree.access, tree.transport))
    }
    androidx.compose.runtime.CompositionLocalProvider(LocalTranslation provides translation) {
    PlainText { TreeDetailInner(tree = tree, account = account, signedIn = signedIn, fix = fix, hearted = hearted, collected = collected, votes = votes, counts = counts, actions = actions, openPhotoAtStart = openPhotoAtStart, openCollectAtStart = openCollectAtStart) }
    }
}

private val LocalTranslation = androidx.compose.runtime.staticCompositionLocalOf<ContentTranslation?> { null }

/** The line Google Maps draws under a translated review: who translated it, and the way back. */
@Composable
private fun TranslationLine() {
    val tr = LocalTranslation.current ?: return
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    when (tr.state) {
        ContentTranslation.State.Done -> Row(
            Modifier.testTag("tree-translated"),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(Sym.Translate, null, tint = brand.inkSoft, modifier = Modifier.size(15.dp))
            Text(stringResource(R.string.translated_by_phone), fontSize = 13.sp, color = brand.inkSoft)
            Text("·", fontSize = 13.sp, color = brand.inkSoft)
            Text(
                stringResource(if (tr.showOriginal) R.string.translate_show_translation else R.string.translate_show_original),
                fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.moss,
                modifier = Modifier.testTag("translate-toggle").clickable { tr.showOriginal = !tr.showOriginal },
            )
        }
        ContentTranslation.State.Offer -> Row(
            Modifier.testTag("translate-offer").clickable { scope.launch { tr.requestDownload() } },
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(Sym.Translate, null, tint = brand.moss, modifier = Modifier.size(15.dp))
            Text(stringResource(R.string.translate_offer), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
        }
        ContentTranslation.State.Working -> Row(horizontalArrangement = Arrangement.spacedBy(6.dp), verticalAlignment = Alignment.CenterVertically) {
            Icon(Sym.Translate, null, tint = brand.inkSoft, modifier = Modifier.size(15.dp))
            Text(stringResource(R.string.translate_working), fontSize = 13.sp, color = brand.inkSoft)
        }
        ContentTranslation.State.Off -> Unit
    }
}

@Composable
private fun translated(text: String): String = LocalTranslation.current?.shown(text) ?: text

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun TreeDetailInner(
    tree: Tree,
    account: Account,
    signedIn: Boolean,
    /** Where the phone is, only from a real fix (kmAway in the Swift). */
    fix: Here?,
    hearted: Boolean,
    collected: Boolean,
    votes: MyVotes,
    counts: VoteCounts,
    actions: TreePageActions,
    openPhotoAtStart: Boolean,
    openCollectAtStart: Boolean,
) {
    val brand = Brand.colors
    val context = LocalContext.current
    val scroll = rememberScrollState()
    var showingMap by remember(tree.id) { mutableStateOf(false) }
    var viewerAt by remember(tree.id) { mutableStateOf(if (openPhotoAtStart && tree.photo != null) 0 else -1) }
    var ownViewerAt by remember(tree.id) { mutableStateOf(-1) }
    // The viewer was opened by a pinch on the hero, so it opens magnified (TreeDetail.swift photoZoomed).
    var viewerZoomed by remember(tree.id) { mutableStateOf(false) }
    var reportOpening by remember(tree.id) { mutableStateOf<String?>(null) }
    // Suggest an edit (EditTree.kt), and whether this reader has one open on this tree.
    var suggesting by remember(tree.id) { mutableStateOf(false) }
    var addingFacts by remember(tree.id) { mutableStateOf(false) }
    var suggestionPending by remember(tree.id) { mutableStateOf(false) }
    // YOUR TREE, ON OUR PAGE (TreeDetail.swift ownRow; Hidde, 2026-12-14, "punt 3 doe het"):
    // a tree that came from your own sighting keeps Edit tree in the menu, where
    // everybody else sees Suggest an edit. The website's rule (edit-tree-js.ts .et-owner).
    val ownRow = if (signedIn) ownRowOf(tree.sid, actions.myTrees?.all.orEmpty()) else null
    var editingOwn by remember(tree.id) { mutableStateOf(false) }
    LaunchedEffect(tree.id, signedIn) {
        val token = if (signedIn) account.fresh()?.accessToken else null
        suggestionPending = token != null && openSuggestion(tree.id, token)
    }
    // `-collectsheet` opens it at once, for the sweep (TreeDetail.swift).
    var choosingCollect by remember(tree.id) { mutableStateOf(openCollectAtStart) }
    val pager = rememberPagerState { tree.shots.size + 1 }
    val shotAt = pager.currentPage
    val kmAway = fix?.let { Geo.km(it.lat, it.lng, tree.lat, tree.lng) }
    var nearTree by remember(tree.id) { mutableStateOf(false) }
    LaunchedEffect(kmAway) { nearTree = staysNear(nearTree, kmAway) }
    LaunchedEffect(Unit) { counts.loadOnce() }
    LaunchedEffect(signedIn) { votes.load(if (signedIn) account.fresh()?.accessToken else null) }
    val scope = rememberCoroutineScope()
    // Who sent each reader's photograph here, asked once per page and account (loadPhotoAuthors).
    var photoAuthors by remember(tree.id) { mutableStateOf<Map<String, app.ancienttrees.account.PhotoAuthors.Row>>(emptyMap()) }
    var authorsAsked by remember(tree.id) { mutableStateOf(false) }
    LaunchedEffect(tree.id, signedIn) {
        val ids = tree.shots.mapNotNull { it.by }
        if (ids.isNotEmpty()) photoAuthors = app.ancienttrees.account.PhotoAuthors.load(ids, if (signedIn) account.fresh()?.accessToken else null)
        authorsAsked = true
    }
    // The line under the photograph exists only where a visitor took one of them (TreeDetail.swift hasPhotographer).
    val hasPhotographer = actions.ownShots.none { it.photo != null && tree.photo == null } &&
        tree.shots.mapNotNull { it.by }.let { ids -> if (authorsAsked) ids.any { photoAuthors[it]?.authorName != null } else ids.isNotEmpty() }

    fun startAddPhoto() = (actions.onAddPhoto ?: actions.onCollect)()
    fun openCollectChoice() {
        if (!signedIn) actions.onNeedsSignIn { choosingCollect = true } else choosingCollect = true
    }

    BoxWithConstraints(Modifier.fillMaxSize().background(brand.ground).testTag("tree-page")) {
        val pageW = maxWidth
        val pageH = maxHeight
        // heroHeight: the lead's shape across the page, stopped at 60 percent of the screen.
        val frame = tree.photo?.frame
        // Your own photograph where we have none keeps its own shape (TreeDetail.swift heroFrame).
        val ownPath = if (tree.photo == null) actions.ownShots.firstOrNull { it.photo != null }?.photo else null
        var ownShape by remember(ownPath) { mutableStateOf(ownPhotoShape(ownPath)) }
        val shape = frame?.toFloat()?.takeIf { it > 0 } ?: if (ownPath != null) ownHeroShape(ownShape) else null
        val heroHeight = if (shape != null) minOf(pageW / shape, pageH * 0.6f) else 300.dp

        // NO STRETCH OVER THE HERO (Airbnb's line, Hidde 2026-11-10): Android's
        // overscroll stays everywhere else, but it distorted the photograph here.
        // The photograph and the page over it, for the round buttons' glass (Glass.kt).
        val photoGlass = dev.chrisbanes.haze.rememberHazeState()
        Column(Modifier.fillMaxSize().glassSource(photoGlass).verticalScroll(scroll, overscrollEffect = null)) {
            // THE PAGE SLIDES OVER THE PHOTOGRAPH: the hero keeps half the scroll.
            Box(Modifier.zIndex(0f).graphicsLayer { translationY = scroll.value * 0.5f }) {
                Hero(
                    tree = tree,
                    heroHeight = heroHeight,
                    showingMap = showingMap,
                    pager = pager,
                    onToggleMap = { showingMap = !showingMap },
                    onOpenPhoto = { viewerZoomed = false; viewerAt = it },
                    onPinchPhoto = { viewerZoomed = true; viewerAt = it },
                    onFullMap = { actions.onFullMap?.invoke() ?: actions.onGo(SearchHit.OneTree(tree)) },
                    onAddPhoto = { startAddPhoto() },
                    // heroOwnShot: a tree of ours nobody else has photographed wears yours.
                    ownHero = if (tree.photo == null) actions.ownShots.firstOrNull { it.photo != null } else null,
                    myTrees = actions.myTrees,
                    onOwnShape = { ownShape = it },
                    onOpenOwn = { viewerZoomed = false; ownViewerAt = 0 },
                    onPinchOwn = { viewerZoomed = true; ownViewerAt = 0 },
                )
            }
            Column(
                verticalArrangement = Arrangement.spacedBy(28.dp),
                modifier = Modifier
                    .zIndex(1f)
                    .pull(LIP, 0.dp)
                    .fillMaxWidth()
                    .background(brand.ground, RoundedCornerShape(topStart = LIP, topEnd = LIP))
                    .padding(horizontal = 20.dp)
                    .padding(top = 20.dp),
            ) {
                // ONE GROUP: who took the photograph, then what this tree is.
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    if (hasPhotographer) PhotographerLine(tree, shotAt, photoAuthors, hidden = showingMap || shotAt >= tree.shots.count()) { author, by ->
                        openPerson(scope, signedIn, author.authorId, actions) {
                            app.ancienttrees.account.PhotoAuthors.load(listOf(by), account.fresh()?.accessToken)[by]?.authorId
                        }
                    }
                    Header(tree, votes, counts, signedIn, account, actions)
                    if (suggestionPending) SuggestionPending()
                    FactsBlock(tree, actions, onAdd = { if (signedIn) addingFacts = true else actions.onNeedsSignIn { addingFacts = true } })
                }
                // Seasons, then your photographs, above the story, as on the iPhone (Hidde, 2026-12-22).
                SeasonsRow(tree, onOpen = { viewerZoomed = false; viewerAt = it }, onAdd = { startAddPhoto() })
                YourPhotos(tree, actions) { ownViewerAt = it }
                Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    val tr = LocalTranslation.current
                    val story = if (tr?.showing == true) AnnotatedString(tr.shown(tree.story)) else storyText(tree)
                    ExpandableText(
                        story,
                        lines = remember(story.text) { StoryFold.limit(story.text) },
                        style = TextStyle(fontSize = 17.sp, lineHeight = 22.sp, color = brand.ink),
                    )
                    TranslationLine()
                }
                NotesSection(tree, account, signedIn, actions)
                GettingThere(tree, kmAway, onPlace = {
                    actions.onPlacePin?.invoke() ?: run { reportOpening = context.getString(R.string.opening_pin) }
                }) {
                    WorthItView(
                        tree, account, signedIn, votes, actions,
                        ownTree = ownRow != null,
                        onEdit = {
                            if (ownRow != null) editingOwn = true
                            else if (signedIn) suggesting = true else actions.onNeedsSignIn { suggesting = true }
                        },
                    )
                }
                WhereNext(tree, actions)
                if (!hasPhotographer) CreditLine(tree, shotAt)
                Spacer(Modifier.height(90.dp).navigationBarsPadding())
            }
        }

        // At rest too, iOS 26 softens what lies under the status bar and the buttons,
        // over the photograph and over the map of a tree without one (review rows 28, 37).
        TopEdge(photoGlass)
        // THE SOFT SCROLL EDGE (TreeDetail.swift:729-741; iOS 26 draws it, iOS 18 the
        // same fade by hand): as the page slides up under the status bar and the
        // buttons, the ground fades in behind them, near-solid at the top
        // (0.92, 0.8 at 60 percent, clear at 150), so the bar stays legible.
        // At rest over the photograph there is nothing.
        val density = androidx.compose.ui.platform.LocalDensity.current
        val edge = with(density) { (scroll.value / heroHeight.toPx().coerceAtLeast(1f)).coerceIn(0f, 1f) }
        Box(
            Modifier
                .fillMaxWidth()
                .height(150.dp)
                .graphicsLayer { alpha = edge }
                .background(
                    androidx.compose.ui.graphics.Brush.verticalGradient(
                        0f to brand.ground.copy(alpha = 0.92f),
                        0.6f to brand.ground.copy(alpha = 0.8f),
                        1f to brand.ground.copy(alpha = 0f),
                    ),
                ),
        )
        TopButtons(
            glassState = photoGlass,
            tree = tree,
            onBack = actions.onBack,
            onShare = actions.onShare,
            hearted = hearted,
            onHeart = actions.onHeart,
            onReport = { reportOpening = it },
            onSuggest = { if (signedIn) suggesting = true else actions.onNeedsSignIn { suggesting = true } },
            onEditOwn = if (ownRow != null) ({ editingOwn = true }) else null,
        )

        ActionBar(
            tree = tree,
            standingHere = nearTree,
            collected = collected,
            hearted = hearted,
            onDirections = { walkTo(context, tree.lat, tree.lng) },
            onCollect = { openCollectChoice() },
            onHeart = actions.onHeart,
            modifier = Modifier.align(Alignment.BottomCenter),
        )
    }

    // Back on the page at the picture you closed on (TreeDetail.swift onPage).
    val viewerScope = rememberCoroutineScope()
    if (viewerAt >= 0) PhotoViewer(tree.shots, viewerAt, authors = photoAuthors, onShare = actions.onSharePhoto,
        onPage = { i -> if (i in tree.shots.indices && i != pager.currentPage) viewerScope.launch { pager.scrollToPage(i) } },
        startZoomed = viewerZoomed,
    ) { viewerAt = -1 }
    if (ownViewerAt >= 0) {
        val shots = actions.ownShots.filter { it.photo != null }
        PhotoViewer(
            shots.mapNotNull(::ownAsPhoto),
            ownViewerAt,
            onDelete = actions.onDeleteOwn?.let { del -> { i: Int -> shots.getOrNull(i)?.let { del(it.id) } } },
            startZoomed = viewerZoomed,
        ) { ownViewerAt = -1 }
    }
    val editMine = actions.myTrees
    val editCatalogue = actions.catalogue
    if (editingOwn && ownRow != null && editMine != null && editCatalogue != null) {
        EditTree(
            sighting = ownRow,
            mine = editMine,
            catalogue = editCatalogue,
            onClose = { editingOwn = false },
            onRemove = {
                // Not the page's scope (ESC-2026-11-28): leaving must not cancel the removal.
                kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.Main).launch { editMine.remove(ownRow.id) }
                editingOwn = false
                actions.onBack()
            },
            published = tree,
            account = account,
            onSuggested = {
                suggestionPending = true
                actions.onSuggested?.invoke()
            },
        )
    }
    if (addingFacts) {
        AddFacts(tree, account, onClose = { addingFacts = false }) {
            suggestionPending = true
            actions.onSuggested?.invoke()
        }
    }
    if (suggesting) {
        SuggestEdit(
            tree = tree,
            account = account,
            catalogue = actions.catalogue,
            onClose = { suggesting = false },
            onSent = {
                suggestionPending = true
                actions.onSuggested?.invoke()
            },
        )
    }
    reportOpening?.let { opening ->
        ContributeSheet(
            account, signedIn,
            onNeedsSignIn = { actions.onNeedsSignIn { } },
            onDismiss = { reportOpening = null },
            about = tree, opening = opening,
        )
    }
    if (choosingCollect) {
        BrandSheet(
            icon = if (collected) Sym.VerifiedFill else Sym.PhotoCamera,
            title = if (collected) stringResource(R.string.collected_title, tree.shownName) else stringResource(R.string.collect_title, tree.shownName),
            message = if (collected) actions.collectedAt?.let {
                stringResource(R.string.collected_on, java.text.DateFormat.getDateInstance(java.text.DateFormat.LONG).format(java.util.Date(it)))
            } else stringResource(R.string.collect_lead),
            onDismiss = { choosingCollect = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.collect_camera), SheetKind.PRIMARY, Sym.PhotoCamera) {
                    choosingCollect = false
                    actions.onCollect()
                },
                SheetButton(stringResource(R.string.cf_choose), SheetKind.SECONDARY, Sym.PhotoLibrary) {
                    choosingCollect = false
                    actions.onCollectFromLibrary()
                },
            ) + (if (collected && actions.onUncollect != null) listOf(
                SheetButton(stringResource(R.string.uncollect), SheetKind.DESTRUCTIVE_QUIET) {
                    choosingCollect = false
                    actions.onUncollect.invoke()
                },
            ) else emptyList()),
        )
    }
}

// MARK: - The hero

@Composable
private fun Hero(
    tree: Tree,
    heroHeight: Dp,
    showingMap: Boolean,
    pager: androidx.compose.foundation.pager.PagerState,
    onToggleMap: () -> Unit,
    onOpenPhoto: (Int) -> Unit,
    onPinchPhoto: (Int) -> Unit,
    onFullMap: () -> Unit,
    onAddPhoto: () -> Unit,
    ownHero: app.ancienttrees.account.OwnSighting? = null,
    onOwnShape: (Float) -> Unit = {},
    myTrees: app.ancienttrees.account.MyTrees? = null,
    onOpenOwn: () -> Unit = {},
    onPinchOwn: () -> Unit = {},
) {
    val brand = Brand.colors
    val photo = tree.photo
    val noTap = remember { MutableInteractionSource() }
    // PHOTO AND MAP TRADE PLACES with a 0.22 s ease-in-out (TreeDetail.swift:788, 917, 977).
    androidx.compose.animation.Crossfade(
        targetState = showingMap,
        animationSpec = androidx.compose.animation.core.tween(220, easing = Motion.EaseInOut),
        label = "hero-swap",
    ) { showingMap ->
    when {
        showingMap -> Box(
            Modifier
                .fillMaxWidth()
                .height(heroHeight)
                .clickable(interactionSource = noTap, indication = androidx.compose.foundation.LocalIndication.current, onClick = onFullMap),
        ) {
            MapInset(tree.lat, tree.lng, side = null, height = heroHeight, modifier = Modifier.fillMaxSize())
            // THE SAME CONTROL, POINTING THE OTHER WAY: the photograph's thumbnail.
            val back = stringResource(R.string.show_photo_again)
            Box(
                Modifier
                    .align(Alignment.BottomEnd)
                    .padding(bottom = 2.dp + LIP, end = 10.dp)
                    .padding(10.dp)
                    .size(72.dp)
                    .shadow(4.dp, RoundedCornerShape(10.dp))
                    .clip(RoundedCornerShape(10.dp))
                    .background(brand.surfaceMuted)
                    .border(2.dp, Color.White.copy(alpha = 0.9f), RoundedCornerShape(10.dp))
                    .clickable(role = Role.Button, onClick = onToggleMap)
                    .semantics { contentDescription = back },
                contentAlignment = Alignment.Center,
            ) {
                if (photo != null) {
                    RemoteImage(photo.card, null, Modifier.fillMaxSize(), fallback = { Box(Modifier.fillMaxSize().background(brand.surfaceMuted)) })
                } else {
                    SpeciesMark(tree.species, brand.inkSoft.copy(alpha = 0.5f), Modifier.size(30.dp))
                }
            }
            val full = stringResource(R.string.open_full_map)
            Box(
                Modifier
                    .align(Alignment.BottomStart)
                    .padding(bottom = 2.dp + LIP, end = 10.dp)
                    .padding(10.dp)
                    .size(44.dp)
                    .clip(CircleShape)
                    .clickable(role = Role.Button, onClick = onFullMap)
                    // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
                    .background(brand.ground.copy(alpha = 0.92f), CircleShape)
                    .semantics { contentDescription = full },
                contentAlignment = Alignment.Center,
            ) {
                Icon(Sym.OpenInFull, null, tint = brand.ink, modifier = Modifier.size(16.dp))
            }
        }
        photo != null -> Box(Modifier.fillMaxWidth().height(heroHeight)) {
            val openLabel = stringResource(R.string.photo_open)
            HorizontalPager(pager, Modifier.fillMaxSize()) { i ->
                if (i < tree.shots.size) {
                    val shot = tree.shots[i]
                    // THE CARD'S PICTURE FIRST, the sharp one when it lands.
                    RemoteImage(
                        shot.full,
                        null,
                        Modifier
                            .fillMaxSize()
                            .clickable(interactionSource = noTap, indication = androidx.compose.foundation.LocalIndication.current, role = Role.Button) { onOpenPhoto(i) }
                            .opensOnPinch(i) { onPinchPhoto(i) }
                            // A name for TalkBack: the hero was an unnamed button (2026-11-18 audit).
                            .semantics { contentDescription = openLabel },
                        // The photograph this page is about skips the queue (TreePhoto urgent).
                        urgent = i == 0,
                        fallback = {
                            val have = cachedImage(shot.card)
                            if (have != null) {
                                androidx.compose.foundation.Image(
                                    have.asImageBitmap(),
                                    null,
                                    contentScale = androidx.compose.ui.layout.ContentScale.Crop,
                                    modifier = Modifier.fillMaxSize(),
                                )
                            } else if (i == 0) {
                                HeroFallback(tree)
                            } else {
                                Box(Modifier.fillMaxSize().background(brand.surfaceMuted))
                            }
                        },
                    )
                } else {
                    AddPhotoPage(onAddPhoto)
                }
            }
            // ADD A PHOTO ON THE PHOTOGRAPH (Hidde, 2026-12-16), the dots in the room
            // between it and the little map, as on the iPhone.
            val onAdd = pager.currentPage >= tree.shots.size
            Row(
                Modifier.align(Alignment.BottomStart).fillMaxWidth().padding(horizontal = 20.dp).padding(bottom = 12.dp + LIP),
                verticalAlignment = Alignment.Bottom,
            ) {
                Box(Modifier.graphicsLayer { alpha = if (onAdd) 0f else 1f }) { AddPhotoPill(enabled = !onAdd, onClick = onAddPhoto) }
                Box(Modifier.weight(1f), contentAlignment = Alignment.BottomCenter) { PageDots(count = tree.shots.size, at = pager.currentPage) }
                Spacer(Modifier.width(60.dp))
            }
            val label = stringResource(R.string.show_on_map)
            Box(
                Modifier
                    .align(Alignment.BottomEnd)
                    .padding(bottom = 2.dp + LIP, end = 10.dp)
                    .padding(10.dp)
                    .clickable(role = Role.Button, onClick = onToggleMap)
                    .semantics { contentDescription = label },
            ) {
                MapInset(tree.lat, tree.lng, side = 56.dp)
            }
        }
        ownHero != null && myTrees != null -> { val ownLabel = stringResource(R.string.photo_open); Box(
            Modifier
                .fillMaxWidth()
                .height(heroHeight)
                .clickable(interactionSource = noTap, indication = androidx.compose.foundation.LocalIndication.current, role = Role.Button, onClick = onOpenOwn)
                .opensOnPinch(tree.id) { onPinchOwn() }
                .semantics { contentDescription = ownLabel },
        ) {
            // Your own photograph, as the iPhone's heroOwnShot: opens like ours do.
            OwnPhoto(ownHero, myTrees, Modifier.fillMaxSize(), maxSide = 1600, onShape = onOwnShape) {
                Box(Modifier.fillMaxSize().background(brand.surfaceMuted))
            }
        } }
        else -> Box(
            // NO PHOTOGRAPH: THE MAP IS THE PICTURE.
            Modifier
                .fillMaxWidth()
                .height(300.dp)
                .clickable(interactionSource = noTap, indication = androidx.compose.foundation.LocalIndication.current, onClick = onFullMap),
        ) {
            MapInset(tree.lat, tree.lng, side = null, height = 300.dp, modifier = Modifier.fillMaxSize())
            // Big letters put the button under the words: beside them a long button
            // ("Foto toevoegen") left a column one word wide that ran behind the arrow.
            val stacked = androidx.compose.ui.platform.LocalDensity.current.fontScale > 1.15f
            val words: @Composable (Modifier) -> Unit = { m ->
                Column(m, verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Text(stringResource(R.string.no_photo_yet), fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
                    Text(stringResource(R.string.no_photo_first), fontSize = 13.sp, color = brand.inkSoft)
                }
            }
            val card: @Composable (@Composable () -> Unit) -> Unit = { inner -> Box(
                Modifier
                    .align(Alignment.BottomCenter)
                    .padding(horizontal = 20.dp)
                    .padding(bottom = 14.dp + LIP)
                    .shadow(8.dp, RoundedCornerShape(14.dp), ambientColor = Color.Black.copy(alpha = 0.12f), spotColor = Color.Black.copy(alpha = 0.12f))
                    .background(brand.surface.copy(alpha = 0.94f), RoundedCornerShape(14.dp))
                    .padding(horizontal = 14.dp, vertical = 12.dp),
            ) { inner() } }
            card {
                if (stacked) Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    words(Modifier.fillMaxWidth())
                    AddPhotoButton(onAddPhoto)
                } else Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    words(Modifier.weight(1f))
                    AddPhotoButton(onAddPhoto)
                }
            }
        }
    }
    }
}

/** A photograph on its way is not a tree without one: the mark alone, never "No photograph yet" (TreeDetail.swift heroFallback). */
@Composable
private fun HeroFallback(tree: Tree) {
    val brand = Brand.colors
    Box(Modifier.fillMaxSize().background(brand.surfaceMuted).testTag("hero-loading"), contentAlignment = Alignment.Center) {
        SpeciesMark(tree.species, brand.inkSoft.copy(alpha = 0.35f), Modifier.size(64.dp))
    }
}

/** pageDots: one per page, the add page included; white on a photograph, ink on the grey add page. */
@Composable
private fun PageDots(count: Int, at: Int, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    val onAdd = at >= count
    Row(modifier, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
        for (i in 0..count) {
            val c = if (onAdd) (if (i == at) brand.inkSoft else brand.ink.copy(alpha = 0.25f)) else Color.White.copy(alpha = if (i == at) 1f else 0.55f)
            Box(
                Modifier
                    .size(7.dp)
                    .then(if (onAdd) Modifier else Modifier.shadow(1.dp, CircleShape, ambientColor = Color.Black.copy(alpha = 0.35f), spotColor = Color.Black.copy(alpha = 0.35f)))
                    .background(c, CircleShape),
            )
        }
    }
}

/** addPhotoPage: the hero's last page, the ask where the photographs are. */
@Composable
private fun AddPhotoPage(onAdd: () -> Unit) {
    val brand = Brand.colors
    Column(
        Modifier.fillMaxSize().background(brand.surfaceMuted).padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center,
    ) {
        Icon(Sym.PhotoCamera, null, tint = brand.inkSoft.copy(alpha = 0.45f), modifier = Modifier.padding(bottom = 4.dp).size(32.dp))
        Spacer(Modifier.height(6.dp))
        Text(stringResource(R.string.your_photo_here), fontSize = 17.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
        Spacer(Modifier.height(6.dp))
        Text(
            stringResource(R.string.your_photo_here_sub),
            fontSize = 14.sp,
            color = brand.inkSoft,
            textAlign = TextAlign.Center,
            modifier = Modifier.widthIn(max = 250.dp),
        )
        Spacer(Modifier.height(16.dp))
        Box(
            Modifier
                .heightIn(min = 44.dp)
                .background(brand.surface, CircleShape)
                .border(1.dp, brand.hairline, CircleShape)
                .clickable(role = Role.Button, onClick = onAdd)
                .padding(horizontal = 18.dp),
            contentAlignment = Alignment.Center,
        ) {
            Text(stringResource(R.string.add_a_photo), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
        }
    }
}

/** addPhotoButton: on a tree with no photograph, the moss capsule in the map's card. */
@Composable
private fun AddPhotoButton(onClick: () -> Unit) {
    val brand = Brand.colors
    val label = stringResource(R.string.add_photo_label)
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp),
        modifier = Modifier
            .heightIn(min = 44.dp)
            .clip(CircleShape)
            .clickable(role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.mossTint, CircleShape)
            .semantics { contentDescription = label }
            .padding(horizontal = 14.dp),
    ) {
        // Label("Add a photo", systemImage: "camera.fill") at .subheadline.weight(.semibold): 15 pt.
        Icon(Sym.PhotoCameraFillSemibold, null, tint = brand.moss, modifier = Modifier.size(20.dp))
        Text(stringResource(R.string.add_a_photo), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
    }
}

/** addPhotoRow: Google Maps' tonal pill, 36 high, with a 44 point touch target. */
@Composable
private fun AddPhotoPill(enabled: Boolean, onClick: () -> Unit) {
    val brand = Brand.colors
    val label = stringResource(R.string.add_photo_label)
    Box(
        Modifier
            // 36 in the layout, 44 to the thumb: the Swift's .padding(.vertical, 4)
            // .contentShape(.rect).padding(.vertical, -4). Laid out at 44 it put
            // the tree's name 8 lower than on the iPhone (android_spacing.py).
            .pull(4.dp, 4.dp)
            .heightIn(min = 44.dp)
            .clickable(enabled = enabled, role = Role.Button, interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, onClick = onClick)
            .semantics { contentDescription = label },
        contentAlignment = Alignment.Center,
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            modifier = Modifier.height(36.dp).shadow(3.dp, CircleShape, ambientColor = Color.Black.copy(alpha = 0.2f), spotColor = Color.Black.copy(alpha = 0.2f)).background(brand.surface, CircleShape).padding(horizontal = 12.dp),
        ) {
            // camera at 14 semibold (addPhotoRow).
            Icon(Sym.PhotoCameraSemibold, null, tint = brand.moss, modifier = Modifier.size(19.dp))
            Text(stringResource(R.string.add_a_photo), fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 1)
        }
    }
}

// MARK: - The bar over the photograph

/**
 * Back on the left; share and report together on the right, one capsule, as
 * iOS 26 groups a trailing pair. The glass is the ground at 92 percent
 * (data/android-parity.json, forced).
 */
@Composable
@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
private fun TopButtons(glassState: dev.chrisbanes.haze.HazeState?, tree: Tree, onBack: () -> Unit, onShare: () -> Unit, hearted: Boolean, onHeart: () -> Unit, onReport: (String) -> Unit, onSuggest: () -> Unit, onEditOwn: (() -> Unit)? = null) {
    val brand = Brand.colors
    val glass = brand.ground.copy(alpha = 0.92f)
    var menu by remember { mutableStateOf(false) }
    Row(
        // At the top of the safe area, as the iPhone's toolbar (BackButton {16, 62}).
        Modifier.fillMaxWidth().windowInsetsPadding(androidx.compose.foundation.layout.WindowInsets.statusBarsIgnoringVisibility).padding(horizontal = 16.dp).padding(top = TopRow.TOP),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        val back = stringResource(R.string.back)
        Box(
            Modifier
                .size(TopRow.SIZE)
                .shadow(2.dp, CircleShape)
                .clip(CircleShape)
                .clickable(role = Role.Button, onClick = onBack)
                // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
                // iOS 26's glass circle (TreeDetail.swift:805), over the photograph.
                .glass(glassState, CircleShape, glass)
                .semantics { contentDescription = back }
                .testTag("back-to-map"),
            contentAlignment = Alignment.Center,
        ) {
            Icon(Sym.ArrowBack, null, tint = brand.ink, modifier = Modifier.size(22.dp))
        }
        Spacer(Modifier.weight(1f))
        Row(
            // Clipped, so each half's ripple stays inside the capsule (Airbnb's line, 2026-11-10).
            // The iPhone's toolbar pair (SweepFrames): share 39 wide, 16 apart, report
            // 44, ending 20 from the edge; evenly split, share sat 11 to the right.
            Modifier.padding(end = 4.dp).height(44.dp).shadow(2.dp, CircleShape).clip(CircleShape).glass(glassState, CircleShape, glass),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            val share = stringResource(R.string.share_tree)
            Box(
                Modifier.size(39.dp, 44.dp).clickable(role = Role.Button, onClick = onShare).semantics { contentDescription = share },
                contentAlignment = Alignment.Center,
            ) {
                Icon(Sym.ShareSemibold, null, tint = brand.moss, modifier = Modifier.size(22.dp))
            }
            Spacer(Modifier.width(5.dp))
            // The bookmark at the top too, beside Save in the bar (Hidde, 2026-12-16, AllTrails' pair).
            val save = if (hearted) stringResource(R.string.saved_tap_remove, tree.shownName) else stringResource(R.string.save_tree, tree.shownName)
            Box(
                Modifier.size(44.dp, 44.dp).clickable(role = Role.Button, onClick = onHeart)
                    .semantics { contentDescription = save; selected = hearted }.testTag("tree-save-top"),
                contentAlignment = Alignment.Center,
            ) {
                Icon(if (hearted) Sym.BookmarkFillSemibold else Sym.BookmarkSemibold, null, tint = brand.moss, modifier = Modifier.size(22.dp))
            }
            val report = stringResource(R.string.report_problem)
            Box {
                Box(
                    Modifier.size(44.dp, 44.dp).clickable(role = Role.Button) { menu = true }.semantics { contentDescription = report },
                    contentAlignment = Alignment.Center,
                ) {
                    Icon(Sym.MoreVert, null, tint = brand.moss, modifier = Modifier.size(22.dp))
                }
                DropdownMenu(expanded = menu, onDismissRequest = { menu = false }, containerColor = brand.surface) {
                    // SUGGEST AN EDIT, first (TreeDetail.swift ours-menu-suggest, Hidde 2026-11-30);
                    // Edit tree in its place on a tree you added (ours-menu-edit-own, 2026-12-14).
                    if (onEditOwn != null) {
                        DropdownMenuItem(
                            text = { MenuText(stringResource(R.string.et_menu), brand.ink) },
                            leadingIcon = { Icon(Sym.Edit, null, tint = brand.ink, modifier = Modifier.size(20.dp)) },
                            onClick = {
                                menu = false
                                onEditOwn()
                            },
                            modifier = Modifier.testTag("ours-menu-edit-own"),
                        )
                    } else {
                        DropdownMenuItem(
                            text = { MenuText(stringResource(R.string.et_suggest), brand.ink) },
                            leadingIcon = { Icon(Sym.Edit, null, tint = brand.ink, modifier = Modifier.size(20.dp)) },
                            onClick = {
                                menu = false
                                onSuggest()
                            },
                            modifier = Modifier.testTag("ours-menu-suggest"),
                        )
                    }
                    // TWO CHOICES, never a list of faults (Hidde, 2026-12-28: "suggest an edit",
                    // "somethings wrong", "die onderverdeling is wel lekker rustig"). Which fault it
                    // is, is asked under Getting there, or told in their own words here.
                    val opens = stringResource(R.string.opening_wrong)
                    DropdownMenuItem(
                        text = { MenuText(stringResource(R.string.something_wrong), brand.ink) },
                        leadingIcon = { Icon(Sym.FlagSemibold, null, tint = brand.ink, modifier = Modifier.size(20.dp)) },
                        onClick = {
                            menu = false
                            onReport(opens)
                        },
                        modifier = Modifier.testTag("ours-menu-wrong"),
                    )
                }
            }
        }
    }
}

/** TreeDetail.swift suggestionCard: your suggestion on this tree, not yet looked at. */
@Composable
private fun SuggestionPending() {
    val brand = Brand.colors
    Row(
        Modifier.fillMaxWidth().background(brand.gold.copy(alpha = 0.14f), androidx.compose.foundation.shape.RoundedCornerShape(10.dp)).padding(12.dp).testTag("suggestion-pending"),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        Icon(Sym.History, null, tint = brand.goldInk, modifier = Modifier.size(20.dp))
        Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
            Text(stringResource(R.string.et_suggest_pending), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
            Text(stringResource(R.string.et_suggest_pending_body), fontSize = 13.sp, color = brand.inkSoft)
        }
    }
}

// MARK: - Name, place, facts

@Composable
private fun Header(tree: Tree, votes: MyVotes, counts: VoteCounts, signedIn: Boolean, account: Account, actions: TreePageActions) {
    val brand = Brand.colors
    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text(
            if (tree.hasShownTitle) tree.shownName else translated(tree.name),
            fontFamily = BrandFace,
            fontWeight = FontWeight.Bold,
            fontSize = 30.sp,
            lineHeight = 35.sp,
            color = brand.ink,
            modifier = Modifier.semantics { heading() },
        )
        // summaryLine: "District, City" (the city the link) · the thumb.
        // CITY AND COUNTRY, both links (Hidde, 2026-12-16: the country "best interessant,
        // denk ik beter dan wijk"); the district stands at the address. The thumb goes
        // under them where the two do not fit on one line, and the dot goes with the line.
        PlaceAndVerdict {
            Row(verticalAlignment = Alignment.CenterVertically) {
                PlaceLink(tree.shownCity, Modifier.testTag("tree-city")) { actions.onGo(SearchHit.City(tree.citySlug, tree.city, tree.lat, tree.lng)) }
                if (tree.country.isNotEmpty() && tree.country != tree.city) {
                    Text(", ", fontSize = 15.sp, color = brand.ink, maxLines = 1)
                    PlaceLink(tree.shownCountry, Modifier.testTag("tree-country")) { actions.onGo(SearchHit.Country(tree.country)) }
                }
            }
            Text("·", fontSize = 15.sp, color = brand.inkSoft)
            WorthItButton(tree, votes, counts, signedIn, account, actions)
        }
    }
}

/**
 * TreeDetail.swift summaryLine (ViewThatFits): place, dot and thumb on one line, or the thumb
 * under the place without the dot. A FlowRow kept the dot, which then opened the second line
 * on its own (Hidde, 2026-12-18).
 */
@Composable
private fun PlaceAndVerdict(content: @Composable () -> Unit) {
    androidx.compose.ui.layout.Layout(content) { parts, limits ->
        val loose = limits.copy(minWidth = 0, minHeight = 0)
        val (place, dot, verdict) = parts.map { it.measure(loose) }
        val gap = 8.dp.roundToPx()
        val line = place.width + dot.width + verdict.width + 2 * gap
        if (line <= limits.maxWidth) {
            val h = maxOf(place.height, dot.height, verdict.height)
            layout(line, h) {
                place.placeRelative(0, (h - place.height) / 2)
                dot.placeRelative(place.width + gap, (h - dot.height) / 2)
                verdict.placeRelative(place.width + dot.width + 2 * gap, (h - verdict.height) / 2)
            }
        } else {
            layout(maxOf(place.width, verdict.width), place.height + verdict.height) {
                place.placeRelative(0, 0)
                verdict.placeRelative(0, place.height)
            }
        }
    }
}

@Composable
private fun PlaceLink(name: String, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val see = stringResource(R.string.see_every_tree_in, name)
    Text(
        name,
        fontSize = 15.sp,
        color = Brand.colors.ink,
        textDecoration = TextDecoration.Underline,
        maxLines = 1,
        modifier = modifier
            .heightIn(min = 44.dp)
            .clickable(role = Role.Button, onClick = onClick)
            .semantics { contentDescription = see }
            .wrapCentreVertically(),
    )
}

/** A text in a 44 point tall box, its line centred. */
private fun Modifier.wrapCentreVertically(): Modifier = layout { m, c ->
    val p = m.measure(c.copy(minHeight = 0))
    val h = maxOf(p.height, c.minHeight)
    layout(p.width, h) { p.place(0, (h - p.height) / 2) }
}

/** WorthItButton, compact: the thumb beside the place, and the count once there is one. */
@Composable
private fun WorthItButton(tree: Tree, votes: MyVotes, counts: VoteCounts, signedIn: Boolean, account: Account, actions: TreePageActions) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    val cast = votes.vote(tree.id) == "up"
    val label = if (cast) stringResource(R.string.worth_cast, tree.shownName) else stringResource(R.string.worth_ask, tree.shownName)
    fun send(why: String) = scope.launch {
        Submission.feedback(tree.city, Submission.treeField(tree.id, tree.name), why, account.fresh()?.accessToken)
    }
    fun tap() {
        if (cast) {
            send("vote undone: worth it")
            counts.record(tree.id, "up", "")
            votes.setVote(tree.id, "")
        } else {
            counts.record(tree.id, votes.vote(tree.id), "up")
            votes.setVote(tree.id, "up")
            send("worth it")
        }
    }
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(4.dp),
        modifier = Modifier
            .heightIn(min = 44.dp)
            .widthIn(min = 44.dp)
            .clickable(role = Role.Button, interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current) {
                if (!signedIn) actions.onNeedsSignIn { } else tap()
            }
            .semantics { contentDescription = label },
    ) {
        val tint = if (cast) brand.moss else brand.ink
        // WorthItButton(compact: true): hand.thumbsup at 13 semibold.
        Icon(if (cast) Sym.ThumbUpFillSemibold else Sym.ThumbUpSemibold, null, tint = tint, modifier = Modifier.size(17.dp))
        // The words beside the thumb (WorthIt.swift, Hidde 2026-11-22: "should we write
        // out worth the visit maybe?"), no background; the count after a middle dot.
        Text(stringResource(R.string.worth_the_visit), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = tint, maxLines = 1)
        counts.up(tree.id)?.let { n ->
            Text("· $n", fontSize = 15.sp, color = tint)
        }
    }
}

/**
 * THE FACTS WITHOUT A BOX (2026-12-16, AllTrails' trail page; TreeDetail.swift `facts`):
 * value over label, a hairline between, and no place at all for what we do not know.
 */
@Composable
private fun FactsBlock(tree: Tree, actions: TreePageActions, onAdd: () -> Unit) {
    val facts = buildList {
        val lo = tree.ageMin
        val hi = tree.ageMax
        val number = if (lo != null && lo > 0) (if (hi != null && hi > lo) "$lo-$hi" else "$lo") else tree.ageFact
        val words = tree.ageWords
        if (number != null) add(number to stringResource(R.string.years_old))
        else if (words != null) add(translated(words) to stringResource(R.string.age))
        tree.girthCm?.let { add(stringResource(R.string.girth_value, metres(it)) to stringResource(R.string.girth)) }
        tree.heightCm?.let { add(stringResource(R.string.girth_value, metres(it)) to stringResource(R.string.height)) }
    }
    Column(Modifier.fillMaxWidth()) {
        // WHAT IS MISSING IS AN OFFER (TreeDetail.swift addCell): "+ Add" over what we do not have.
        val missing = buildList {
            if (tree.ageMissing) add(stringResource(R.string.age))
            if (tree.girthCm == null) add(stringResource(R.string.girth))
            if (tree.heightCm == null) add(stringResource(R.string.height))
        }
        if (facts.isNotEmpty() || missing.isNotEmpty()) FactsRow(facts, if (missing.isEmpty()) null else factList(missing), onAdd)
        SpeciesRow(tree, actions)
        if (tree.paidEntry) Box(Modifier.padding(top = 12.dp)) { TicketBand(tree) }
    }
}

/** Beside each other with hairlines where they fit, else under each other (ViewThatFits). */
@Composable
private fun FactsRow(facts: List<Pair<String, String>>, missing: String?, onAdd: () -> Unit) {
    androidx.compose.ui.layout.SubcomposeLayout(Modifier.fillMaxWidth().padding(top = 4.dp, bottom = 16.dp).testTag("tree-facts")) { c ->
        val row = subcompose("row") {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(20.dp)) {
                facts.forEachIndexed { i, f ->
                    if (i > 0) Box(Modifier.width(1.dp).height(40.dp).background(Brand.colors.hairline))
                    FactCell(f.first, f.second)
                }
                if (missing != null) {
                    if (facts.isNotEmpty()) Box(Modifier.width(1.dp).height(40.dp).background(Brand.colors.hairline))
                    AddCell(missing, onAdd)
                }
            }
        }.first()
        val fits = row.maxIntrinsicWidth(androidx.compose.ui.unit.Constraints.Infinity) <= c.maxWidth
        val shown = if (fits) row else subcompose("column") {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                for (f in facts) FactCell(f.first, f.second)
                if (missing != null) AddCell(missing, onAdd)
            }
        }.first()
        val p = shown.measure(c.copy(minWidth = 0, minHeight = 0))
        layout(c.maxWidth, p.height) { p.placeRelative(0, 0) }
    }
}

@Composable
private fun FactCell(value: String, label: String) {
    Column(Modifier.semantics(mergeDescendants = true) {}, verticalArrangement = Arrangement.spacedBy(1.dp)) {
        Text(value, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 21.sp, lineHeight = 25.sp, color = Brand.colors.ink, maxLines = 1)
        Text(label, fontSize = 13.sp, color = Brand.colors.inkSoft, maxLines = 1)
    }
}

/** TreeDetail.swift addCell: the row's own shape, a button a finger can hit. */
@Composable
private fun AddCell(missing: String, onAdd: () -> Unit) {
    val brand = Brand.colors
    val add = stringResource(R.string.et_add)
    Column(
        Modifier
            .heightIn(min = 44.dp)
            .clip(RoundedCornerShape(8.dp))
            .clickable(role = Role.Button, onClick = onAdd)
            .semantics(mergeDescendants = true) { contentDescription = "$add: $missing" }
            .testTag("tree-add-facts"),
        verticalArrangement = Arrangement.spacedBy(1.dp, Alignment.CenterVertically),
    ) {
        Row(Modifier.height(25.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(4.dp)) {
            Icon(Sym.AddBold, null, tint = brand.moss, modifier = Modifier.size(18.dp))
            Text(add, fontSize = 16.sp, fontWeight = FontWeight.SemiBold, color = brand.moss, maxLines = 1)
        }
        Text(missing, fontSize = 13.sp, color = brand.inkSoft, maxLines = 1)
    }
}

/** The species, a row between two hairlines, to every one of them. */
@Composable
private fun SpeciesRow(tree: Tree, actions: TreePageActions) {
    val brand = Brand.colors
    val label = stringResource(R.string.species_see_all, tree.shownCommonName)
    val latin = tree.species.substringAfter('(', "").substringBefore(')').trim()
    Hairline()
    Row(
        Modifier
            .fillMaxWidth()
            .heightIn(min = 44.dp)
            .clickable(role = Role.Button) {
                Measure.event("tree_next", mapOf("to" to "species"))
                actions.onSpecies?.invoke(tree.commonName) ?: actions.onGo(SearchHit.Species(tree.commonName))
            }
            .semantics { contentDescription = label }
            .testTag("tree-species-fact")
            .padding(vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(1.dp)) {
            Text(tree.shownCommonName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 18.sp, lineHeight = 22.sp, color = brand.ink)
            if (latin.isNotEmpty()) Text(latin, fontSize = 15.sp, fontStyle = FontStyle.Italic, color = brand.inkSoft)
        }
        RowChevron()
    }
    Hairline()
}

@Composable
private fun RowChevron() = Icon(Sym.ChevronRightSemibold, null, tint = Brand.colors.inkSoft.copy(alpha = 0.7f), modifier = Modifier.size(18.dp))

@Composable
internal fun Hairline() = Box(Modifier.fillMaxWidth().height(1.dp).background(Brand.colors.hairline))

@Composable
internal fun FactColumn(label: String, modifier: Modifier = Modifier, value: @Composable () -> Unit) {
    Column(modifier, verticalArrangement = Arrangement.spacedBy(2.dp)) {
        Text(label, fontSize = 13.sp, color = Brand.colors.inkSoft)
        value()
    }
}

@Composable
internal fun FactValue(text: String, color: Color = Brand.colors.ink) {
    Text(
        text,
        fontFamily = BrandFace,
        fontWeight = FontWeight.Bold,
        fontSize = 19.sp,
        lineHeight = 23.sp,
        color = color,
        maxLines = 1,
        overflow = TextOverflow.Ellipsis,
    )
}

/** ticketBand: the blue kept, standing on its own inside the block. */
@Composable
private fun TicketBand(tree: Tree) {
    val brand = Brand.colors
    // Solid, so "more" can cover the line under it.
    val ground = TicketBlue.copy(alpha = 0.10f).compositeOver(brand.ground)
    Column {
        Row(
            Modifier.fillMaxWidth().background(ground, RoundedCornerShape(12.dp)).padding(horizontal = 16.dp, vertical = 12.dp),
            horizontalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            Icon(Sym.ConfirmationNumberFill, null, tint = TicketBlue, modifier = Modifier.padding(top = 1.dp).size(16.dp))
            Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
                Text(stringResource(R.string.ticket_needed), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
                // Two lines and "more", as the access line under Getting there.
                if (tree.access.isNotEmpty()) ExpandableText(translated(tree.access), lines = 2, style = sfStyle(fontSize = 13.sp, color = brand.ink), ground = ground)
            }
        }
    }
}

// MARK: - Seasons

@Composable
private fun seasonName(key: String): String = stringResource(
    when (key) {
        "spring" -> R.string.season_spring
        "summer" -> R.string.season_summer
        "autumn" -> R.string.season_autumn
        else -> R.string.season_winter
    },
)

/** seasonsRow: four tiles, each season's first photograph, the empty one of now asking. */
/**
 * TreeDetail.yourPhotos: your photographs of one of our trees, a row of 140
 * squares (Google Maps puts "your photos" on the place's own page). A tap opens
 * the full-screen viewer; once yours is on the page, "Share your photo" (Local
 * Guides' share on a published contribution, Hidde 2026-10-30).
 */
@Composable
private fun YourPhotos(tree: Tree, actions: TreePageActions, onOpen: (Int) -> Unit) {
    val brand = Brand.colors
    val shots = actions.ownShots.filter { it.photo != null }
    val mine = actions.myTrees ?: return
    if (shots.isEmpty()) return
    val added = ownRowOf(tree.sid, mine.all) != null
    Column(Modifier.fillMaxWidth().testTag("tree-your-photos"), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text(
            stringResource(if (shots.size == 1) R.string.tree_your_photo else R.string.tree_your_photos),
            fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 18.sp, color = brand.ink,
            modifier = Modifier.semantics { heading() },
        )
        if (shots.first().published) {
            Text(stringResource(R.string.tree_your_photo_live), fontSize = 13.sp, color = brand.inkSoft, modifier = Modifier.testTag("tree-your-photo-state"))
        }
        Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            shots.forEachIndexed { i, s ->
                Box(Modifier.size(140.dp).clip(RoundedCornerShape(12.dp)).clickable(role = Role.Button) { onOpen(i) }) {
                    OwnPhoto(s, mine, Modifier.fillMaxSize(), maxSide = 480) { Box(Modifier.fillMaxSize().background(brand.surfaceMuted)) }
                }
            }
        }
        val share = actions.onShareOwn
        if (shots.first().published && share != null) {
            // Who added the tree says so; who only photographed it says that (TreeDetail.yourPhotos).
            val text = if (added) stringResource(R.string.tree_added_share_text)
            else stringResource(R.string.tree_your_photo_share_text, tree.shownName, tree.shownCity)
            SheetButtonView(SheetButton(stringResource(R.string.tree_your_photo_share), SheetKind.SECONDARY, icon = Sym.Share) { share(shots.first(), text) }, Modifier.testTag("tree-your-photo-share"))
        }
    }
}

@Composable
private fun SeasonsRow(tree: Tree, onOpen: (Int) -> Unit, onAdd: () -> Unit) {
    val brand = Brand.colors
    val tiles = Seasons.tiles(tree)
    if (tiles.isEmpty()) return
    val month = remember { java.util.Calendar.getInstance().get(java.util.Calendar.MONTH) + 1 }
    val now = Seasons.now(month, tree.lat)
    val filled = tiles.count { it.first != null }
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Row(verticalAlignment = Alignment.Bottom) {
            Text(stringResource(R.string.seasons_heading), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 18.sp, color = brand.ink, modifier = Modifier.weight(1f))
            Text(stringResource(R.string.seasons_tally, filled), fontSize = 14.sp, fontWeight = FontWeight.Medium, color = brand.inkSoft)
        }
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            for (tile in tiles) {
                val name = seasonName(tile.key)
                val at = tile.first
                val shape = RoundedCornerShape(12.dp)
                if (at != null) {
                    val label = stringResource(R.string.season_photo, name, at + 1, tree.shots.size)
                    Column(
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(6.dp),
                        modifier = Modifier.weight(1f).clickable(role = Role.Button) { onOpen(at) }.semantics { contentDescription = label },
                    ) {
                        Box(
                            Modifier
                                .fillMaxWidth()
                                .aspectRatio(1f)
                                .then(
                                    if (tile.lead) {
                                        Modifier.drawBehind {
                                            val inset = -3.dp.toPx()
                                            drawRoundRect(
                                                brand.moss,
                                                topLeft = Offset(inset, inset),
                                                size = androidx.compose.ui.geometry.Size(size.width - 2 * inset, size.height - 2 * inset),
                                                cornerRadius = androidx.compose.ui.geometry.CornerRadius(15.dp.toPx()),
                                                style = androidx.compose.ui.graphics.drawscope.Stroke(2.dp.toPx()),
                                            )
                                        }
                                    } else {
                                        Modifier
                                    },
                                ),
                        ) {
                            RemoteImage(tree.shots[at].card, null, Modifier.fillMaxSize().clip(shape))
                            if (tile.count > 1) {
                                Box(
                                    Modifier
                                        .align(Alignment.TopEnd)
                                        .padding(6.dp)
                                        .heightIn(min = 22.dp)
                                        .widthIn(min = 22.dp)
                                        .background(Color.Black.copy(alpha = 0.55f), CircleShape)
                                        .padding(horizontal = 6.dp),
                                    contentAlignment = Alignment.Center,
                                ) {
                                    Text("${tile.count}", fontSize = 12.sp, fontWeight = FontWeight.Bold, color = Color.White)
                                }
                            }
                        }
                        Text(name, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
                    }
                } else {
                    val isNow = tile.key == now
                    val label = stringResource(R.string.season_add, name)
                    Column(
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(6.dp),
                        modifier = Modifier.weight(1f).clickable(role = Role.Button, onClick = onAdd).semantics { contentDescription = label },
                    ) {
                        Box(
                            Modifier.fillMaxWidth().aspectRatio(1f).background(if (isNow) brand.mossTint else brand.surfaceMuted, shape),
                            contentAlignment = Alignment.Center,
                        ) {
                            if (isNow) {
                                Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(3.dp)) {
                                    // camera and plus at 20 semibold (seasonTiles).
                                    Icon(Sym.PhotoCameraSemibold, null, tint = brand.moss, modifier = Modifier.size(27.dp))
                                    Text(stringResource(R.string.season_now), fontSize = 12.sp, fontWeight = FontWeight.Bold, color = brand.moss)
                                }
                            } else {
                                Icon(Sym.AddSemibold, null, tint = brand.inkSoft.copy(alpha = 0.7f), modifier = Modifier.size(27.dp))
                            }
                        }
                        Text(
                            name,
                            fontSize = 13.sp,
                            fontWeight = if (isNow) FontWeight.Bold else FontWeight.Medium,
                            color = if (isNow) brand.moss else brand.inkSoft,
                        )
                    }
                }
            }
        }
        if (filled == 4) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp), modifier = Modifier.padding(top = 2.dp)) {
                Icon(Sym.Check, null, tint = brand.moss, modifier = Modifier.size(16.dp))
                Text(stringResource(R.string.seasons_all), fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
            }
        }
    }
}

// MARK: - From people who stood here

@Composable
private fun NotesSection(tree: Tree, account: Account, signedIn: Boolean, actions: TreePageActions) {
    val brand = Brand.colors
    val notes = remember(tree.id) { TreeNotes() }
    val scope = rememberCoroutineScope()
    var writing by remember { mutableStateOf(false) }
    var allNotes by remember(tree.id) { mutableStateOf(false) }
    var text by remember { mutableStateOf("") }
    var saving by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    var me by remember { mutableStateOf<Pair<String?, Boolean>?>(null) }
    LaunchedEffect(tree.id, signedIn) {
        val s = if (signedIn) account.fresh() else null
        notes.load(tree.id, s?.accessToken)
        me = s?.let { session ->
            app.ancienttrees.account.Supa.rows("/rest/v1/profiles?select=display_name,public&user_id=eq.${session.userId}", session.accessToken)
                .firstOrNull()?.let { (it.optString("display_name").ifEmpty { null }) to it.optBoolean("public", false) }
        }
    }
    if (notes.gone) return
    fun open() {
        text = notes.mine?.body.orEmpty()
        failed = false
        writing = true
    }
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text(
            stringResource(R.string.notes_title),
            fontFamily = BrandFace,
            fontWeight = FontWeight.Bold,
            fontSize = 18.sp,
            color = brand.ink,
            modifier = Modifier.semantics { heading() },
        )
        val here = notes.here(tree.id)
        notes.mine?.let { m ->
            val pub = notes.minePublic(tree.id)
            NoteCard(
                m.body, m.date, stringResource(R.string.notes_your), initial = me?.first?.firstOrNull(), mine = true,
                noteId = pub?.noteId, answer = pub?.answer, answerDate = pub?.answerDate,
            )
        }
        // The first three, then "All n notes" (2026-12-16).
        val first = if (notes.mine == null) 3 else 2
        for (n in if (allNotes) here else here.take(first)) {
            NoteCard(
                n.body, n.date, n.authorName ?: stringResource(R.string.notes_visitor), initial = n.authorName?.firstOrNull(), mine = false, avatar = n.authorAvatar,
                noteId = n.noteId, answer = n.answer, answerDate = n.answerDate,
                onName = if (n.authorName == null) null else {
                    {
                        openPerson(scope, signedIn, n.authorId, actions) {
                            notes.authorId(tree.id, n.createdAt, account.fresh()?.accessToken)
                        }
                    }
                },
            )
        }
        if (!allNotes && here.size > first) {
            Row(
                Modifier.heightIn(min = 44.dp).clickable(role = Role.Button) { allNotes = true }.testTag("tree-notes-all"),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(5.dp),
            ) {
                Text(stringResource(R.string.notes_all, here.size + (if (notes.mine == null) 0 else 1)), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
                RowChevron()
            }
        }
        if (here.isEmpty() && notes.mine == null) {
            // One row, the words and the button (2026-12-16); under each other where the letters are large.
            val card = Modifier.fillMaxWidth().background(brand.surfaceMuted, RoundedCornerShape(14.dp)).padding(horizontal = 16.dp, vertical = 14.dp)
            val button: @Composable () -> Unit = {
                NoteButton(onGrey = true, edit = false) { if (!signedIn) actions.onNeedsSignIn { open() } else open() }
            }
            if (androidx.compose.ui.platform.LocalDensity.current.fontScale > 1.15f) Column(card, verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Text(stringResource(R.string.notes_none_sub), fontSize = 15.sp, color = brand.ink)
                button()
            } else Row(card, verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Text(stringResource(R.string.notes_none_sub), fontSize = 15.sp, color = brand.ink, modifier = Modifier.weight(1f))
                button()
            }
        } else {
            Box(Modifier.padding(top = 2.dp)) {
                NoteButton(onGrey = false, edit = notes.mine != null) { if (!signedIn) actions.onNeedsSignIn { open() } else open() }
            }
        }
    }
    if (writing) {
        val named = me?.takeIf { it.second }?.first
        BrandSheet(
            title = stringResource(R.string.note_sheet_title),
            message = tree.shownName,
            onDismiss = { writing = false },
            footnote = if (failed) stringResource(R.string.note_failed) else null,
            buttons = buildList {
                add(
                    SheetButton(stringResource(if (notes.mine == null) R.string.note_add else R.string.note_save), SheetKind.PRIMARY, enabled = text.isNotBlank() && !saving) {
                        val body = text.trim()
                        if (body.isEmpty() || saving) return@SheetButton
                        saving = true
                        scope.launch {
                            val token = account.fresh()?.accessToken
                            val ok = token != null && notes.save(tree.id, body, token)
                            saving = false
                            if (ok) writing = false else failed = true
                        }
                    },
                )
                if (notes.mine != null) {
                    add(
                        SheetButton(stringResource(R.string.note_delete), SheetKind.DESTRUCTIVE_QUIET) {
                            if (saving) return@SheetButton
                            saving = true
                            // Deleted at once, with Undo (the iPhone's deleteNote, 2026-11-30).
                            val body = notes.mine?.body.orEmpty()
                            scope.launch {
                                val token = account.fresh()?.accessToken
                                val ok = token != null && notes.delete(tree.id, token)
                                saving = false
                                if (ok) {
                                    writing = false
                                    if (body.isNotBlank()) actions.onNoteDeleted?.invoke {
                                        scope.launch {
                                            account.fresh()?.accessToken?.let { t -> notes.save(tree.id, body, t) }
                                        }
                                    }
                                } else failed = true
                            }
                        },
                    )
                }
                add(SheetButton(stringResource(R.string.cancel), SheetKind.QUIET) { writing = false })
            },
        ) {
            // THE KEYBOARD COMES UP WITH THE SHEET, as the iPhone's `.onAppear { focused = true }`
            // (Hidde on his Samsung, 2026-11-17: "duurt erg lang voordat het toetsenbord opent";
            // there was no focus at all, and only the field's first line took a tap). The whole
            // grey box focuses the field too.
            val focus = remember { androidx.compose.ui.focus.FocusRequester() }
            val keyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
            LaunchedEffect(Unit) {
                kotlinx.coroutines.delay(150)
                runCatching { focus.requestFocus(); keyboard?.show() }
            }
            Column(Modifier.fillMaxWidth().padding(top = 16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Box(
                    Modifier
                        .fillMaxWidth()
                        .heightIn(min = 120.dp)
                        .background(brand.surfaceMuted, RoundedCornerShape(14.dp))
                        .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {
                            runCatching { focus.requestFocus(); keyboard?.show() }
                        }
                        .padding(horizontal = 15.dp, vertical = 16.dp),
                ) {
                    BasicTextField(
                        value = text,
                        onValueChange = { text = it },
                        enabled = !saving,
                        textStyle = sfStyle(fontSize = 16.sp, color = brand.ink),
                        cursorBrush = SolidColor(brand.moss),
                        minLines = 4,
                        modifier = Modifier.fillMaxWidth().focusRequester(focus),
                    )
                    if (text.isEmpty()) {
                        Text(stringResource(R.string.note_placeholder), fontSize = 16.sp, color = brand.inkSoft.copy(alpha = 0.7f))
                    }
                }
                Text(stringResource(R.string.note_examples), fontSize = 13.sp, color = brand.inkSoft)
                Text(
                    if (named != null) stringResource(R.string.note_shown_as, named) else stringResource(R.string.note_shown_visitor),
                    fontSize = 13.sp,
                    color = brand.inkSoft,
                )
            }
        }
    }
}

@Composable
private fun NoteCard(
    body: String, date: java.time.Instant, name: String, initial: Char?, mine: Boolean, avatar: String? = null,
    noteId: String? = null, answer: String? = null, answerDate: java.time.Instant? = null, onName: (() -> Unit)? = null,
) {
    val brand = Brand.colors
    val day = remember(date) {
        DateTimeFormatter.ofLocalizedDate(FormatStyle.MEDIUM).withZone(ZoneId.systemDefault()).format(date)
    }
    Column(
        Modifier
            .fillMaxWidth()
            .background(if (mine) brand.mossTint else brand.surface, RoundedCornerShape(14.dp))
            .then(if (mine) Modifier else Modifier.border(1.dp, brand.hairline, RoundedCornerShape(14.dp)))
            .padding(horizontal = 14.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(6.dp),
    ) {
        Row(
            Modifier.then(if (onName != null) Modifier.clickable(role = Role.Button, onClick = onName) else Modifier),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            Box(
                Modifier.size(28.dp).clip(CircleShape).background(if (mine || initial != null) brand.moss.copy(alpha = 0.12f) else brand.creamDark),
                contentAlignment = Alignment.Center,
            ) {
                when {
                    avatar != null -> RemoteImage(avatar, null, Modifier.fillMaxSize(), placeholder = false)
                    initial != null -> Text(initial.uppercase(), fontFamily = BrandFace, fontWeight = FontWeight.Black, fontSize = 12.sp, color = brand.moss)
                    else -> Icon(Sym.LeafFill, null, tint = brand.moss, modifier = Modifier.size(14.dp))
                }
            }
            Text(name, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 1, modifier = Modifier.weight(1f))
            Text(day, fontSize = 12.sp, color = brand.inkSoft)
            // The heart on a note (Hidde, 2026-12-08, "wel likes!"): the photo heart at the
            // end of the person's line, id "note-<id>" (TreeDetail.swift noteCard).
            if (noteId != null) {
                Box(Modifier.height(28.dp), contentAlignment = Alignment.Center) { PhotoHeart("note-$noteId", forNote = true) }
            }
        }
        NoteWords(body, mine)
        // Our answer under the note (Google Maps' "Response from the owner"): indented with
        // a thin line, our logo in the same 28 circle, the words at the note's size.
        if (answer != null) {
            val answerDay = answerDate?.let { DateTimeFormatter.ofLocalizedDate(FormatStyle.MEDIUM).withZone(ZoneId.systemDefault()).format(it) }
            Row(Modifier.padding(top = 8.dp).height(IntrinsicSize.Min).semantics(mergeDescendants = true) {}.testTag("note-answer")) {
                Box(Modifier.width(2.dp).fillMaxHeight().background(brand.creamDark))
                Column(Modifier.padding(start = 14.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Box(Modifier.size(28.dp).clip(CircleShape).background(brand.moss.copy(alpha = 0.12f)), contentAlignment = Alignment.Center) {
                            Image(painterResource(R.drawable.tree_mark), null, Modifier.size(18.dp))
                        }
                        Text("Ancient Trees", fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 1)
                        if (answerDay != null) Text(answerDay, fontSize = 12.sp, color = brand.inkSoft)
                    }
                    Text(answer, fontSize = 16.sp, lineHeight = 22.sp, color = brand.ink)
                }
            }
        }
    }
}

@Composable
private fun NoteButton(onGrey: Boolean, edit: Boolean, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp),
        modifier = Modifier
            .heightIn(min = 44.dp)
            .background(if (onGrey) brand.surface else Color.Transparent, CircleShape)
            .border(1.dp, brand.hairline, CircleShape)
            .clickable(role = Role.Button, onClick = onClick)
            .padding(horizontal = 18.dp),
    ) {
        Icon(Sym.EditSquare, null, tint = brand.ink, modifier = Modifier.size(18.dp))
        Text(stringResource(if (edit) R.string.note_edit else R.string.note_write), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
    }
}

// MARK: - Getting there, something's wrong, discover more, credit

@Composable
private fun GettingThere(tree: Tree, kmAway: Double?, onPlace: () -> Unit, lastRow: @Composable () -> Unit) {
    val brand = Brand.colors
    val words = TextStyle(fontSize = 15.sp, lineHeight = 20.sp, color = brand.ink)
    val which = tree.howToRecognise.trim().ifEmpty { null }?.let { translated(tree.howToRecognise).trim() }
    val access = tree.access.trim().takeIf { it.isNotEmpty() && !tree.paidEntry && !Tree.accessPlainFree(it) }?.let { translated(tree.access).trim() }
    val transport = tree.transport.trim().ifEmpty { null }?.let { translated(tree.transport).trim() }
    Column(Modifier.testTag("tree-getting-there"), verticalArrangement = Arrangement.spacedBy(16.dp)) {
        Text(stringResource(R.string.getting_there), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 18.sp, color = brand.ink, modifier = Modifier.semantics { heading() })
        // The address, then the district and how far it is. The distance left the route
        // button (Hidde, 2026-12-16) and says nothing past a day's travel.
        val street = tree.address.orEmpty().trim()
        val district = placeDistrict(tree.neighbourhood, tree.city).orEmpty()
        val away = kmAway?.takeIf { it <= 100 }?.let { stringResource(R.string.far_away, farLabel(it)) }.orEmpty()
        val second = listOf(if (street.isEmpty() || district in street) "" else district, away).filter { it.isNotEmpty() }.joinToString(" · ")
        InfoRow(Sym.LocationOnSemibold) {
            Column(verticalArrangement = Arrangement.spacedBy(1.dp)) {
                Text(street.ifEmpty { district.ifEmpty { tree.shownCity } }, style = words)
                if (second.isNotEmpty()) Text(second, fontSize = 13.sp, color = brand.inkSoft)
            }
        }
        if (tree.precision == Precision.APPROXIMATE) {
            val label = stringResource(R.string.location_approx_label)
            val lead = stringResource(R.string.location_approx_short)
            val ask = stringResource(R.string.show_us_where)
            Box(
                Modifier.pull(11.dp, 11.dp).fillMaxWidth().heightIn(min = 44.dp).clickable(role = Role.Button, onClick = onPlace).semantics { contentDescription = label }.testTag("tree-location-line"),
                contentAlignment = Alignment.CenterStart,
            ) {
                InfoRow(Sym.LocationOffSemibold) {
                    Text(
                        buildAnnotatedString {
                            append("$lead ")
                            withStyle(SpanStyle(color = brand.moss, textDecoration = TextDecoration.Underline)) { append(ask) }
                        },
                        style = words,
                    )
                }
            }
        }
        which?.let { InfoRow(Sym.VisibilitySemibold) { ExpandableText(it, lines = 6, style = words) } }
        access?.let { InfoRow(Sym.DirectionsWalkSemibold) { ExpandableText(it, lines = 2, style = words) } }
        transport?.let { InfoRow(Sym.Tram) { ExpandableText(it, lines = 2, style = words) } }
        lastRow()
    }
}

/** A row under Getting there: the glyph in a fixed column, the words at reading size. */
@Composable
private fun InfoRow(icon: ImageVector, content: @Composable () -> Unit) {
    Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
        Box(Modifier.width(22.dp).padding(top = 1.dp), contentAlignment = Alignment.TopCenter) {
            Icon(icon, null, tint = Brand.colors.moss, modifier = Modifier.size(18.dp))
        }
        content()
    }
}

private data class Ask(val reason: String, val label: Int, val question: Int, val hint: Int)

private val ASKS = listOf(
    Ask("dead or gone", R.string.report_dead, R.string.ask_dead_q, R.string.ask_dead_hint),
    Ask("wrong location", R.string.report_location, R.string.ask_location_q, R.string.ask_location_hint),
    Ask("could not tell which tree", R.string.report_which, R.string.ask_which_q, R.string.ask_which_hint),
    Ask("could not reach it", R.string.report_reach, R.string.ask_reach_q, R.string.ask_reach_hint),
    Ask("on the map twice", R.string.report_twice, R.string.ask_twice_q, R.string.ask_twice_hint),
    Ask("something else", R.string.report_else, R.string.ask_else_q, R.string.ask_else_hint),
)

/** WorthItView: "Something's wrong", its six chips, and the one question after. */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun WorthItView(tree: Tree, account: Account, signedIn: Boolean, votes: MyVotes, actions: TreePageActions, ownTree: Boolean, onEdit: () -> Unit) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    var open by remember { mutableStateOf(false) }
    var detail by remember { mutableStateOf("") }
    fun send(verdict: String, reason: String) = scope.launch {
        Submission.feedback(tree.city, Submission.treeField(tree.id, tree.name), "$verdict: $reason", account.fresh()?.accessToken)
    }
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        // The 44-point target stays for the finger, the rhythm is the rows' (WorthIt.swift's -11).
        Column(
            Modifier.layout { m, c ->
                val pull = 11.dp.roundToPx()
                val p = m.measure(c)
                layout(p.width, p.height - 2 * pull) { p.place(0, -pull) }
            },
        ) {
            // Suggest an edit above it (Edit tree on a tree you added), WorthIt.swift EditRow.
            FixRow(Sym.Edit, stringResource(if (ownTree) R.string.et_menu else R.string.et_suggest),
                if (ownTree) "there-edit-own" else "there-suggest", onEdit)
            FixRow(Sym.FlagSemibold, stringResource(R.string.something_wrong), "tree-something-wrong") { open = !open }
        }
        if (open) {
            Text(stringResource(R.string.whats_wrong), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
            FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                for (a in ASKS) {
                    SmallBordered(stringResource(a.label)) {
                        if (!signedIn) {
                            actions.onNeedsSignIn { }
                        } else {
                            votes.markReported(tree.id, a.reason)
                            detail = ""
                            open = false
                            send("report", a.reason)
                        }
                    }
                }
                // WorthIt.swift copyrightForm (2026-12-06): "A photo here is mine" opens the
                // website's copyright notice form with this tree's page as the link. No account.
                val uri = androidx.compose.ui.platform.LocalUriHandler.current
                SmallBordered(stringResource(R.string.report_photo_mine)) {
                    uri.openUri(
                        android.net.Uri.parse("https://ancienttrees.app/contribute").buildUpon()
                            .appendQueryParameter("kind", "copyright")
                            .appendQueryParameter("where", "https://ancienttrees.app" + tree.url)
                            .build().toString(),
                    )
                }
            }
        }
        if (votes.hasReported(tree.id) && !open) {
            val sent = votes.hasDetailed(tree.id)
            Text(stringResource(if (sent) R.string.report_thanks_more else R.string.report_thanks), fontSize = 13.sp, color = brand.inkSoft)
            val ask = ASKS.firstOrNull { it.reason == votes.reason(tree.id) }
            if (!sent && ask != null) {
                Text(stringResource(ask.question), fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
                Box(
                    Modifier
                        .fillMaxWidth()
                        .heightIn(min = 60.dp)
                        .border(1.dp, brand.hairline, RoundedCornerShape(6.dp))
                        .padding(8.dp),
                ) {
                    BasicTextField(
                        value = detail,
                        onValueChange = { detail = it },
                        textStyle = sfStyle(fontSize = 17.sp, color = brand.ink),
                        cursorBrush = SolidColor(brand.moss),
                        // WorthIt.swift `lineLimit(2...4)`: the field is the whole box, so a tap
                        // anywhere in it lands.
                        minLines = 2,
                        maxLines = 4,
                        modifier = Modifier.fillMaxWidth(),
                    )
                    if (detail.isEmpty()) Text(stringResource(ask.hint), fontSize = 17.sp, color = brand.inkSoft.copy(alpha = 0.6f))
                }
                val ready = detail.trim().isNotEmpty()
                SmallBordered(stringResource(R.string.send), enabled = ready) {
                    if (!signedIn) {
                        actions.onNeedsSignIn { }
                    } else {
                        send("report detail", detail.trim().take(1000))
                        votes.markDetailed(tree.id)
                    }
                }
            }
        }
    }
}

/** One of the last rows under Getting there: the glyph in the rows' column, the words. */
@Composable
private fun FixRow(icon: ImageVector, label: String, tag: String, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        Modifier.fillMaxWidth().heightIn(min = 44.dp).clickable(role = Role.Button, onClick = onClick).testTag(tag),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Box(Modifier.width(22.dp), contentAlignment = Alignment.Center) { Icon(icon, null, tint = brand.moss, modifier = Modifier.size(18.dp)) }
        // No chevron: Android's lists end their rows without one (data/android-parity.json).
        Text(label, fontSize = 15.sp, color = brand.ink, modifier = Modifier.weight(1f))
    }
}

/** The system's small bordered button (.bordered, .small): a tinted capsule. */
@Composable
private fun SmallBordered(label: String, enabled: Boolean = true, onClick: () -> Unit) {
    val brand = Brand.colors
    Box(
        Modifier
            .heightIn(min = 28.dp)
            .clip(CircleShape)
            .clickable(enabled = enabled, role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.moss.copy(alpha = if (enabled) 0.12f else 0.06f), CircleShape)
            .padding(horizontal = 11.dp, vertical = 5.dp),
        contentAlignment = Alignment.Center,
    ) {
        Text(label, fontSize = 15.sp, color = if (enabled) brand.moss else brand.inkSoft.copy(alpha = 0.5f))
    }
}

/**
 * WHERE TO GO NEXT (2026-12-16; TreeDetail.swift whereNext): the four nearest trees of
 * this place as cards, then its two lists as rows. The Discover more chips became these.
 */
@Composable
private fun WhereNext(tree: Tree, actions: TreePageActions) {
    val brand = Brand.colors
    val cat = actions.catalogue ?: return
    val near = remember(tree.id, cat) {
        cat.trees(tree.citySlug).filter { it.id != tree.id }
            .map { it to Geo.km(tree.lat, tree.lng, it.lat, it.lng) }.sortedBy { it.second }.take(4)
    }
    val country = tree.country.isNotEmpty() && tree.country != tree.city && cat.byCountry[tree.country].orEmpty().any { it.id != tree.id }
    if (near.isEmpty() && !country) return
    fun next(to: String) = Measure.event("tree_next", mapOf("to" to to))
    Column(verticalArrangement = Arrangement.spacedBy(14.dp)) {
        if (near.isNotEmpty()) {
            Text(stringResource(R.string.nearby_trees), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 18.sp, color = brand.ink, modifier = Modifier.semantics { heading() })
            Row(
                Modifier.bleed(20.dp).horizontalScroll(rememberScrollState()).padding(horizontal = 20.dp),
                horizontalArrangement = Arrangement.spacedBy(12.dp),
            ) {
                for ((t, km) in near) NearCard(t, km) { next("nearby"); actions.onOpenTree?.invoke(t) ?: actions.onGo(SearchHit.OneTree(t)) }
            }
        }
        Column {
            Hairline()
            if (near.isNotEmpty()) NextRow(stringResource(R.string.trees_in, tree.shownCity), "tree-next-city") {
                next("city"); actions.onGo(SearchHit.City(tree.citySlug, tree.city, tree.lat, tree.lng))
            }
            if (country) NextRow(stringResource(R.string.trees_in, tree.shownCountry), "tree-next-country") {
                next("country"); actions.onGo(SearchHit.Country(tree.country))
            }
        }
    }
}

/** Past the page's margins, to the edges of the screen. */
private fun Modifier.bleed(side: Dp): Modifier = layout { m, c ->
    val extra = side.roundToPx() * 2
    val p = m.measure(c.copy(minWidth = c.minWidth + extra, maxWidth = c.maxWidth + extra))
    layout(p.width - extra, p.height) { p.place(-extra / 2, 0) }
}

@Composable
private fun NextRow(title: String, tag: String, onClick: () -> Unit) {
    Row(
        Modifier.fillMaxWidth().heightIn(min = 50.dp).clickable(role = Role.Button, onClick = onClick).testTag(tag),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Text(title, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = Brand.colors.ink, modifier = Modifier.weight(1f))
    }
    Hairline()
}

@Composable
private fun NearCard(t: Tree, km: Double, onClick: () -> Unit) {
    val brand = Brand.colors
    Column(Modifier.width(156.dp).clickable(role = Role.Button, onClick = onClick).testTag("tree-nearby-card"), verticalArrangement = Arrangement.spacedBy(3.dp)) {
        Box(
            Modifier.padding(bottom = 4.dp).fillMaxWidth().height(112.dp).clip(RoundedCornerShape(12.dp)).background(brand.surfaceMuted),
            contentAlignment = Alignment.Center,
        ) {
            val photo = t.photo
            if (photo != null) RemoteImage(photo.card, null, Modifier.fillMaxSize(), fallback = { Box(Modifier.fillMaxSize().background(brand.surfaceMuted)) })
            else SpeciesMark(t.species, brand.inkSoft.copy(alpha = 0.35f), Modifier.size(40.dp))
        }
        Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, lineHeight = 19.sp, color = brand.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
        Text(listOf(t.shownCommonName, farLabel(km)).filter { it.isNotEmpty() }.joinToString(" · "), fontSize = 13.sp, lineHeight = 17.sp, color = brand.inkSoft, maxLines = 2, overflow = TextOverflow.Ellipsis)
    }
}

/**
 * WHO TOOK THE PHOTOGRAPH, between it and the tree's name: face, name, when, and the heart
 * right beside them (TreeDetail.swift photographerLine; Hidde, 2026-12-18: "naast de naam
 * zetten"). It changes with the photograph showing; a licensed one carries its credit here.
 */
@Composable
private fun PhotographerLine(
    tree: Tree,
    shotAt: Int,
    authors: Map<String, app.ancienttrees.account.PhotoAuthors.Row>,
    hidden: Boolean,
    onPerson: (app.ancienttrees.account.PhotoAuthors.Row, String) -> Unit,
) {
    val brand = Brand.colors
    val shown = tree.shots.getOrNull(shotAt) ?: tree.photo
    val by = shown?.by
    val author = by?.let { authors[it] }
    val name = author?.authorName
    // 24 tall for the eye, 44 for the finger: the taps reach past the line.
    Row(
        Modifier.fillMaxWidth().height(24.dp).testTag("photo-line"),
        horizontalArrangement = Arrangement.spacedBy(6.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        // Nobody's name under the map, or under the "Your photo here" card.
        if (hidden) return@Row
        if (author != null && name != null) {
            Row(
                horizontalArrangement = Arrangement.spacedBy(8.dp),
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .weight(1f, fill = false)
                    .requiredHeight(44.dp)
                    .clickable(role = Role.Button) { onPerson(author, by) }
                    .testTag("photo-by"),
            ) {
                VisitorFace(name, author.authorAvatar, size = 24)
                Text(name, fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 1,
                    overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
            }
            SentAgo.short(author.publishedAt)?.let { w ->
                Text("· $w", fontSize = 13.sp, color = brand.inkSoft, maxLines = 1, softWrap = false)
            }
            Box(Modifier.requiredHeight(44.dp), contentAlignment = Alignment.Center) {
                PhotoHeart(shown.heartId ?: by.lowercase(), size = 20.dp)
            }
        } else CreditLine(tree, shotAt)
    }
}

/** The credit, the last line on the page and only where the licence asks for it. */
@Composable
private fun CreditLine(tree: Tree, shotAt: Int) {
    val brand = Brand.colors
    val context = LocalContext.current
    val p = tree.shots.getOrNull(shotAt) ?: tree.photo ?: return
    val c = p.credit ?: return
    val link = p.creditUrl
    Text(
        stringResource(R.string.photo_credit, c),
        fontSize = 10.sp,
        color = brand.inkSoft.copy(alpha = 0.45f),
        maxLines = 1,
        overflow = TextOverflow.Ellipsis,
        modifier = if (link != null) Modifier.clickable { openUrl(context, link) } else Modifier,
    )
}

// MARK: - The bar

/** BrandButtonStyle: the primary capsule, 48 high, as wide as the bar allows. */
@Composable
internal fun BigButton(label: String, icon: ImageVector, modifier: Modifier = Modifier, fallback: String? = null, onClick: () -> Unit) {
    val brand = Brand.colors
    // A label that does not fit (big text on a small phone: "Take me there · 18 mi"
    // was cut to "Take me there ·") gives way to its short form, never a cut word.
    var overflows by remember(label) { mutableStateOf(false) }
    Row(
        horizontalArrangement = Arrangement.Center,
        verticalAlignment = Alignment.CenterVertically,
        modifier = modifier
            .height(48.dp)
            .clip(CircleShape)
            .clickable(role = Role.Button, onClick = onClick)
            // The ripple stays inside the shape (Airbnb's line, 2026-11-10).
            .background(brand.moss, CircleShape)
            .padding(horizontal = 10.dp),
    ) {
        Icon(icon, null, tint = brand.onMoss, modifier = Modifier.size(21.dp)) // 16 semibold
        Spacer(Modifier.width(8.dp))
        val short = overflows || fallback == null || fallback == label
        FitText(
            if (short && fallback != null) fallback else label,
            fontSize = 16.sp,
            fontWeight = FontWeight.SemiBold,
            color = brand.onMoss,
            fits = short,
            onOverflow = { overflows = true },
        )
    }
}

/**
 * THE THREE BUTTONS WITH WORDS (Hidde, 2026-12-16; AllTrails' bar): Save first and green,
 * Take me there, Collect. At the tree itself Collect comes first and green. Saved and
 * collected are light green, and once collected nothing here is loud any more. White
 * capsules, as the iPhone before iOS 26: the glass is Apple's (data/android-parity.json).
 */
@Composable
private fun ActionBar(
    tree: Tree,
    standingHere: Boolean,
    collected: Boolean,
    hearted: Boolean,
    onDirections: () -> Unit,
    onCollect: () -> Unit,
    onHeart: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val ground = Brand.colors.ground
    val collectFirst = standingHere && !collected
    val save = stringResource(if (hearted) R.string.saved_tap_remove else R.string.save_tree, tree.shownName)
    val collectLabel = stringResource(if (collected) R.string.seen_it_done else R.string.seen_it)
    val saveWord = stringResource(if (hearted) R.string.tree_saved else R.string.tree_save_word)
    val walkWord = stringResource(R.string.bar_directions)
    val collectWord = stringResource(if (collected) R.string.seen_it_done else R.string.bar_collect)
    val savePill: @Composable (Boolean) -> Unit = { bare ->
        BarPill(
            if (hearted) Sym.BookmarkFillSemibold else Sym.BookmarkSemibold,
            saveWord,
            if (hearted) PillTone.DONE else if (!collectFirst && !collected) PillTone.LOUD else PillTone.PLAIN,
            Modifier.testTag("tree-save").semantics { contentDescription = save; selected = hearted }, bare, onHeart,
        )
    }
    val collectPill: @Composable (Boolean) -> Unit = { bare ->
        BarPill(
            if (collected) Sym.VerifiedFillSemibold else Sym.PhotoCameraSemibold,
            collectWord,
            if (collected) PillTone.DONE else if (collectFirst) PillTone.LOUD else PillTone.PLAIN,
            Modifier.testTag("tree-collect").semantics { contentDescription = collectLabel }, bare, onCollect,
        )
    }
    BoxWithConstraints(
        // The page fades out behind the buttons, so no half line of text stands between them.
        modifier.fillMaxWidth().background(
            androidx.compose.ui.graphics.Brush.verticalGradient(0f to ground.copy(alpha = 0f), 0.45f to ground.copy(alpha = 0.86f), 1f to ground),
        ).navigationBarsPadding(),
    ) {
        val room = maxWidth
        val bare = wordsOnly(listOf(saveWord, walkWord, collectWord), room)
        Box(Modifier.horizontalScroll(rememberScrollState())) {
            PillRow(room, Modifier.padding(top = 14.dp, bottom = 6.dp)) {
                if (collectFirst) collectPill(bare)
                savePill(bare)
                BarPill(Sym.TurnUpRightSemibold, walkWord, PillTone.PLAIN, Modifier.testTag("tree-take-me-there"), bare, onDirections)
                if (!collectFirst) collectPill(bare)
            }
        }
    }
}

private enum class PillTone { PLAIN, LOUD, DONE }

private val PILL_WORD = TextStyle(fontSize = 15.sp, fontWeight = FontWeight.SemiBold)
private val PILL_GLYPH = 21.dp
private val PILL_GAP = 6.dp

/**
 * The words without their glyphs: only where the glyphs push the last button off the screen and
 * the words alone do fit (French and Spanish on a 360 wide phone).
 */
@Composable
private fun wordsOnly(words: List<String>, room: Dp): Boolean {
    val measurer = androidx.compose.ui.text.rememberTextMeasurer()
    val style = androidx.compose.material3.LocalTextStyle.current.merge(PILL_WORD)
    val density = androidx.compose.ui.platform.LocalDensity.current
    return remember(words, room, style, density) {
        with(density) {
            val text = words.sumOf { measurer.measure(it, style, maxLines = 1, softWrap = false).size.width }.toDp()
            val (pad, gap, edge) = BAR_STEPS.last()
            val bare = text + pad * 2 * words.size + gap * (words.size - 1) + edge * 2
            bare <= room && bare + (PILL_GLYPH + PILL_GAP) * words.size > room
        }
    }
}

/** SaveHeart.swift BarPill: a glyph and its word in a capsule; [PillRow] gives it its width. */
@Composable
private fun BarPill(icon: ImageVector, words: String, tone: PillTone, modifier: Modifier, bare: Boolean, onClick: () -> Unit) {
    val brand = Brand.colors
    val ground = when (tone) { PillTone.LOUD -> brand.moss; PillTone.DONE -> brand.mossTint; PillTone.PLAIN -> brand.surface }
    Row(
        modifier
            .heightIn(min = 50.dp)
            .shadow(5.dp, CircleShape, ambientColor = Color.Black.copy(alpha = 0.28f), spotColor = Color.Black.copy(alpha = 0.28f))
            .clip(CircleShape)
            .background(ground, CircleShape)
            .clickable(role = Role.Button, onClick = onClick),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(PILL_GAP, Alignment.CenterHorizontally),
    ) {
        if (!bare) Icon(icon, null, tint = if (tone == PillTone.LOUD) brand.onMoss else brand.moss, modifier = Modifier.size(PILL_GLYPH))
        Text(
            words, style = androidx.compose.material3.LocalTextStyle.current.merge(PILL_WORD), maxLines = 1, softWrap = false,
            color = when (tone) { PillTone.LOUD -> brand.onMoss; PillTone.DONE -> brand.moss; PillTone.PLAIN -> brand.ink },
        )
    }
}

/**
 * Room inside a pill, between two, and at the screen's edge. The first two are the iPhone's
 * (TreeDetail.swift floatingBar). The last two are for screens no iPhone has: at 360 wide, the
 * commonest Android width, "Collect" stood half off the screen (Hidde, 2026-12-18).
 */
private val BAR_STEPS = listOf(
    Triple(14.dp, 8.dp, 20.dp),
    Triple(9.dp, 6.dp, 20.dp),
    Triple(8.dp, 6.dp, 16.dp),
    Triple(6.dp, 6.dp, 12.dp),
)

/** The bar takes the roomiest of [BAR_STEPS] that fits; where none does, it slides. */
@Composable
private fun PillRow(room: Dp, modifier: Modifier = Modifier, content: @Composable () -> Unit) {
    androidx.compose.ui.layout.Layout(content, modifier) { pills, _ ->
        val words = pills.map { it.maxIntrinsicWidth(androidx.compose.ui.unit.Constraints.Infinity) }
        fun width(pad: Dp, gap: Dp, edge: Dp) = words.sum() + pills.size * 2 * pad.roundToPx() + (pills.size - 1) * gap.roundToPx() + 2 * edge.roundToPx()
        val all = room.roundToPx()
        val step = BAR_STEPS.firstOrNull { (p, g, e) -> width(p, g, e) <= all } ?: BAR_STEPS.first()
        val (pad, gap, edge) = step.toList().map { it.roundToPx() }
        // EQUAL SHARES, as SwiftUI gives three .frame(maxWidth: .infinity) pills: a
        // pill whose words need more than its share keeps what it needs, and the
        // others share what is left (android_spacing, 2026-12-17).
        val need = words.map { it + 2 * pad }
        val room = (all - 2 * edge - (pills.size - 1) * gap).coerceAtLeast(need.sum())
        val wide = BooleanArray(pills.size)
        while (true) {
            val rest = pills.indices.filter { !wide[it] }
            if (rest.isEmpty()) break
            val share = (room - pills.indices.filter { wide[it] }.sumOf { need[it] }) / rest.size
            val grown = rest.filter { need[it] > share }
            if (grown.isEmpty()) break
            grown.forEach { wide[it] = true }
        }
        val shareLeft = pills.indices.filter { !wide[it] }.let { r -> if (r.isEmpty()) 0 else (room - pills.indices.filter { wide[it] }.sumOf { need[it] }) / r.size }
        val placed = pills.mapIndexed { i, m -> m.measure(androidx.compose.ui.unit.Constraints.fixedWidth(if (wide[i]) need[i] else shareLeft)) }
        val h = placed.maxOf { it.height }
        layout(placed.sumOf { it.width } + (placed.size - 1) * gap + 2 * edge, h) {
            var x = edge
            for (p in placed) { p.placeRelative(x, 0); x += p.width + gap }
        }
    }
}

