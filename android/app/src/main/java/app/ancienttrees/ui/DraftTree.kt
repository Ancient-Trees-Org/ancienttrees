// A tree only you have, still being added: its own page as a draft, with Save at
// the foot. Ported from ios Screens/TreeDetail.swift where `mine` is a draft
// (Hidde, 2026-09-26: the form before the page "asks the same info", so the page
// is the form; CONVENTIONS.md, "Adding a tree: straight to its page"), its
// FieldEditor, and Screens/SpeciesChooser.swift.
//
// The draft lives in memory until Save (data/cross-device.json: unsent drafts
// are the device's); Save sends it to the account and to us as a tree, and the
// page then stays as your tree (OwnTree.kt) with Share at the foot.

package app.ancienttrees.ui



import app.ancienttrees.account.Submission

import app.ancienttrees.feed.Geo

import app.ancienttrees.feed.Tree

import android.graphics.BitmapFactory
import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.platform.LocalContext
import androidx.core.content.FileProvider
import app.ancienttrees.account.Account
import app.ancienttrees.account.MyTrees
import kotlinx.coroutines.launch
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.statusBarsIgnoringVisibility
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.VerticalDivider
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.feed.shownName
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.account.Collector
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.CollectRules
import app.ancienttrees.feed.filterSpecies

/**
 * Sightings.girthCm(parsing:), the iPhone's rule exactly: metres as typed
 * ("4.2", "4,2 m"), centimetres when it says cm or the number is 30 or more
 * ("350", "350 cm"), to centimetres, kept only between 10 cm and 50 m. Until
 * 2026-11-30 Android read every number as metres and dropped anything from 50
 * up, so a girth typed in centimetres vanished on Save without a word.
 */
fun girthCm(text: String): Int? {
    val t = text.lowercase().replace(",", ".").trim()
    val isCm = t.endsWith("cm")
    val isM = !isCm && t.endsWith("m")
    val n = t.filter { it in "0123456789." }.toDoubleOrNull()?.takeIf { it > 0 } ?: return null
    val cm = Math.round(if (isCm) n else if (isM || n < 30) n * 100 else n).toInt()
    return cm.takeIf { it in 10..5000 }
}

/**
 * [account] and [mine] given: Save sends the tree here and, once the account
 * holds it, THE PAGE STAYS AS YOUR TREE with Share at the foot (TreeDetail's
 * `live`: "a draft that is saved on this page turns into a saved tree on this
 * page without being opened again"), under the "Added to your trees" sheet.
 * Without them Save hands the draft to [onSave] and the page closes, as before.
 * [onDiscard] also closes the saved page. [onCity] makes the city a link.
 */
@Composable
fun DraftTree(
    initial: Collector.Draft,
    catalogue: Catalogue,
    onSave: (Collector.Draft, String?) -> Unit,
    onDiscard: () -> Unit,
    account: Account? = null,
    mine: MyTrees? = null,
    onCity: ((slug: String, name: String) -> Unit)? = null,
    /** Merged into one of ours (MergeChooser): the tick and "Trees merged" are the root's. */
    onMerged: ((Tree) -> Unit)? = null,
) {
    val brand = Brand.colors
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    // THE DRAFT'S OWN PLACE CAN MOVE (ESC-2026-11-28, a reader in Ferrara): with no
    // fix the draft opened at Dam square, and "Move the pin" sent us a correction
    // while the draft kept Amsterdam, so Save put the tree there. Moving the pin on
    // a draft now moves the draft, as Airbnb's location step does.
    var draft by remember { mutableStateOf(initial) }
    // The name we made up is the placeholder; what the reader types over it wins.
    var madeUp by remember { mutableStateOf(draft.name) }
    var typed by remember { mutableStateOf("") }
    val name = app.ancienttrees.account.OwnSighting.oneLine(typed).trim().ifEmpty { madeUp }
    var age by remember { mutableStateOf("") }
    var girth by remember { mutableStateOf("") }
    var species by remember { mutableStateOf("") }
    var story by remember { mutableStateOf("") }
    var extras by remember { mutableStateOf(draft.extras) }
    var extraMonths by remember { mutableStateOf(draft.extras.indices.map { draft.extraMonths.getOrNull(it) }) }
    var choosingSpecies by remember { mutableStateOf(false) }
    var confirmingDiscard by remember { mutableStateOf(false) }
    var placing by remember { mutableStateOf(false) }
    var saving by remember { mutableStateOf(false) }
    var saveFailed by remember { mutableStateOf(false) }
    var savedId by remember { mutableStateOf<String?>(null) }
    var justSaved by remember { mutableStateOf(false) }
    var shareTick by remember { mutableStateOf(0) }
    // "I'M NOT SURE WHICH" (Hidde, 2026-12-01): the same page with the shortlist on
    // top, Send at the foot, and the thank-you after it (Collector.saveUnsure).
    val among = remember(draft.unsureOf, catalogue) { draft.unsureOf.mapNotNull { catalogue.byId[it] } }
    val unsure = draft.unsureOf.isNotEmpty()
    var sentUnsure by remember { mutableStateOf(false) }
    // placeLink: the nearest city we publish within 30 km, as on your saved tree.
    val place = remember(draft.lat, draft.lng, catalogue) { minePlace(catalogue, draft.lat, draft.lng) }
    val city = place?.first

    // SAVED: the same page, now your tree, read from the account.
    val saved = savedId?.let { id -> mine?.takeIf { it.byId(id) != null } }
    if (saved != null) {
        // Merge moved here with the menu: a page still being filled in has none (TreeDetail.swift).
        OwnTree(savedId!!, saved, catalogue, onBack = onDiscard, onCity = { slug, n -> onCity?.invoke(slug, n) },
            account = account, onMerged = onMerged, shareTick = shareTick)
        if (justSaved) {
            // THE CARD TO SHARE, WHERE YOU LAND (TreeDetail.swift; Hidde, 2026-12-23).
            val country = place?.let { p -> catalogue.trees.firstOrNull { it.citySlug == p.second }?.country }
            val card by androidx.compose.runtime.produceState<android.graphics.Bitmap?>(null) {
                value = kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Default) {
                    runCatching {
                        ShareCard.render(context, draft.jpeg?.takeIf { it.size > 1 }?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }, name,
                            place?.let { ShareCard.place(it.first, country) } ?: species.substringBefore("(").trim().ifEmpty { null }, species.ifEmpty { null })
                    }.getOrNull()
                }
            }
            // Put away without sharing: the question about hearing when this tree is on the
            // map (TreeDetail.swift; account/Push.kt Why).
            fun putAway() {
                justSaved = false
                app.ancienttrees.account.Push.did(app.ancienttrees.account.Push.Why.ADDED, name)
            }
            BrandSheet(
                title = stringResource(R.string.cf_added_title),
                onDismiss = { putAway() },
                buttons = listOf(
                    // Done in green, Share grey: a reader took Share for the save (TreeDetail.swift; Hidde, 2026-12-29).
                    SheetButton(stringResource(R.string.cf_done), SheetKind.PRIMARY, tag = "saved-done") { putAway() },
                    SheetButton(stringResource(R.string.cf_share_yours), SheetKind.SECONDARY, Sym.ShareSemibold, tag = "saved-share") { justSaved = false; shareTick++ },
                ),
                extra = {
                    // Smaller under large text or on a short screen, so Done and Share stay in sight.
                    val short = androidx.compose.ui.platform.LocalConfiguration.current.screenHeightDp < 700
                    val tall = if (short || androidx.compose.ui.platform.LocalDensity.current.fontScale > 1.15f) 220.dp else 330.dp
                    Box(Modifier.padding(top = 18.dp).height(tall), contentAlignment = Alignment.Center) {
                        card?.let {
                            Image(it.asImageBitmap(), null, contentScale = ContentScale.Fit,
                                modifier = Modifier.height(tall).shadow(10.dp, RoundedCornerShape(18.dp)).clip(RoundedCornerShape(18.dp)).testTag("saved-card"))
                        }
                    }
                    // What happens next (TreeDetail.swift saved-next; Hidde, 2026-12-14).
                    Text(
                        stringResource(R.string.ot_added_next),
                        fontSize = 15.sp,
                        color = Brand.colors.ink,
                        textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                        modifier = Modifier.fillMaxWidth().padding(top = 14.dp).testTag("saved-next"),
                    )
                },
            )
        }
        return
    }

    fun save() {
        val d = draft.copy(name = name, note = story, species = species.ifEmpty { null }, age = age.ifEmpty { null },
            girthCm = girthCm(girth), extras = extras, extraMonths = extraMonths)
        if (account == null || mine == null) {
            onSave(d, city)
            return
        }
        if (saving) return
        saving = true
        if (unsure) {
            scope.launch {
                val ok = Collector.saveUnsure(account, d, city, among.map { it.id to it.name })
                saving = false
                if (ok) sentUnsure = true else saveFailed = true
            }
            return
        }
        scope.launch {
            val ok = Collector.saveDraft(account, d, city)
            if (ok) mine.keepStandIn(d)
            if (ok) mine.load(force = true)
            saving = false
            when {
                ok && mine.byId(d.id) != null -> {
                    mine.byId(d.id)?.photo?.let { path ->
                        kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Default) {
                            draft.jpeg?.takeIf { it.size > 1 }?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }
                        }?.let { keepOwnPhoto(path, it) }
                    }
                    savedId = d.id; justSaved = true
                }
                ok -> onDiscard()
                else -> saveFailed = true
            }
        }
    }

    // A FURTHER PHOTOGRAPH (morePhotosRow): camera or your photos, kept with the draft.
    val shotFile = remember { java.io.File(context.cacheDir, "photos").apply { mkdirs() }.let { java.io.File(it, "draft-extra.jpg") } }
    // Each with the month its file says, the camera's being now (2026-11-20).
    fun addExtra(raw: ByteArray?, fromCamera: Boolean = false) {
        scope.launch {
            val jpeg = raw?.let { Collector.downsized(it) } ?: return@launch
            val month = Collector.month(Collector.takenIn(raw) ?: if (fromCamera) java.util.Date() else null)
            if (extras.size < Collector.MAX_EXTRAS) {
                extras = extras + jpeg
                extraMonths = extraMonths + month
            }
        }
    }
    val room = (Collector.MAX_EXTRAS - extras.size).coerceAtLeast(1)
    val extraLibrary = rememberGalleryPick(maxOf(2, Collector.MAX_EXTRAS)) { uris ->
        for (u in uris.take(room)) addExtra(runCatching { context.contentResolver.openInputStream(u)?.use { it.readBytes() } }.getOrNull())
    }
    // THE CAMERA INSIDE THE APP (InAppCamera.kt, 2026-12-02): the tree being added
    // lives in memory only (hard rule 11), and the system camera sent the app
    // behind it, where Android ended it and the whole draft was gone. In the app,
    // the app stays on screen and the draft with it.
    val extraCamera = rememberInAppCamera(onChooseInstead = { extraLibrary() }) { ok ->
        if (!ok) return@rememberInAppCamera
        val raw = runCatching { shotFile.readBytes() }.getOrNull()
        shotFile.delete()
        // Every camera photograph also in the gallery (CameraPicker.swift: CameraRoll.keep).
        raw?.let { r -> kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.IO).launch { app.ancienttrees.account.CameraRoll.keep(context, r) } }
        addExtra(raw, fromCamera = true)
    }

    BackHandler { if (!saving) confirmingDiscard = true }

    Box(Modifier.fillMaxSize().background(brand.ground)) {
        Column(Modifier.fillMaxSize().imePadding().verticalScroll(rememberScrollState())) {
            val bmp = remember(draft.jpeg) {
                draft.jpeg?.takeIf { it.size > 1 }?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }
            }
            // Shorter while you add, so every field below it is in view (TreeDetail.swift heroHeight).
            val screen = androidx.compose.ui.platform.LocalConfiguration.current
            val heroH = (screen.screenHeightDp * 0.26f).coerceIn(170f, 220f).dp
            Box(Modifier.fillMaxWidth().height(heroH)) {
                if (bmp != null) {
                    Image(bmp.asImageBitmap(), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
                }
            }
            Column(
                verticalArrangement = Arrangement.spacedBy(20.dp),
                modifier = Modifier.padding(horizontal = 20.dp).padding(top = 20.dp),
            ) {
                if (unsure) {
                    Text(
                        stringResource(R.string.cf_unsure_title),
                        fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, lineHeight = 35.sp, color = brand.ink,
                    )
                    UnsureCard(among)
                }
                DraftFields(
                    typed = typed, onTyped = { typed = it }, madeUp = madeUp, unsure = unsure,
                    species = SpeciesShown.name(species.substringBefore("(").trim()), onSpecies = { choosingSpecies = true },
                    age = age, onAge = { age = it }, girth = girth, onGirth = { girth = it }, story = story, onStory = { story = it },
                    photos = remember(bmp, extras) { listOfNotNull(bmp) + extras.mapNotNull { BitmapFactory.decodeByteArray(it, 0, it.size) } },
                    room = extras.size < Collector.MAX_EXTRAS,
                    onPin = { placing = true },
                    onCamera = { runCatching { extraCamera.launch(shotFile) } },
                    onLibrary = { extraLibrary() },
                )
                Spacer(Modifier.height(90.dp).navigationBarsPadding())
            }
        }

        // The back circle, which asks before anything is thrown away. No menu: every
        // field stands on the page (TreeDetail.swift, 2026-12-23).
        DraftBack { if (!saving) confirmingDiscard = true }

        // SAVE, on a tree still being added: the bar at the foot. After it the
        // page stays and this becomes Share (OwnTree above).
        Column(Modifier.align(Alignment.BottomCenter).fillMaxWidth().background(brand.ground)) {
            HorizontalDivider(color = brand.hairline)
            SheetButtonView(
                if (unsure) SheetButton(stringResource(if (saving) R.string.cf_adding else R.string.send), SheetKind.PRIMARY, Sym.SendFill) { save() }
                else SheetButton(stringResource(if (saving) R.string.cf_adding else R.string.cf_save_tree), SheetKind.PRIMARY, Sym.Check) { save() },
                Modifier.padding(horizontal = 20.dp, vertical = 10.dp).navigationBarsPadding().testTag("draft-save"),
            )
        }
    }
    if (saveFailed) CollectFailedSheet(onDismiss = { saveFailed = false })
    // After Send: today's thank-you, and Done closes the page (nothing was added
    // to your trees, so the page does not turn into one).
    if (sentUnsure) {
        BrandSheet(
            icon = Sym.SendFill,
            title = stringResource(R.string.cf_thanks),
            message = stringResource(R.string.cf_unsure_message),
            onDismiss = onDiscard,
            buttons = listOf(SheetButton(stringResource(R.string.cf_done), SheetKind.PRIMARY, tag = "collect-unsure-done") { onDiscard() }),
        )
    }
    // MOVE THE PIN (TreeDetail's mine-menu): the same full-screen map as on ours.
    if (placing && account != null) {
        PlacePin(
            tree = draftTree(draft, name, species),
            account = account,
            signedIn = true,
            onNeedsSignIn = { },
            onDismiss = { placing = false },
            // Still on Dam square, the app's no-fix default: open on a country, not a street.
            spanMetres = PinStart.opening(draft.lat, draft.lng, false, PinStart.codes(), catalogue).let { if (it.metres == PinStart.STREET_METRES) 300.0 else it.metres },
            startAt = PinStart.opening(draft.lat, draft.lng, false, PinStart.codes(), catalogue).let { app.ancienttrees.feed.Here(it.lat, it.lng) },
            onPlaced = { lat, lng ->
                // The name we made up followed the old place ("A tree in Amsterdam"): it
                // follows the new one too; a name the reader typed stands over it.
                madeUp = minePlace(catalogue, lat, lng)
                    ?.let { context.getString(R.string.cf_a_tree_at, context.getString(R.string.cf_in_city, it.first)) }
                    ?: context.getString(R.string.cf_unnamed)
                draft = draft.copy(lat = lat, lng = lng, fixNote = "placed on the map by the reader", place = null)
                placing = false
            },
        )
    }
    if (choosingSpecies) {
        SpeciesChooser(
            catalogue = catalogue,
            nearby = CollectRules.nearby(draft.lat, draft.lng, catalogue.trees).map { it.commonName },
            current = species,
            onPick = { picked ->
                species = picked
                // Sightings.fallbackName: "Oak in Nara" the moment a species is known.
                val kind = picked.substringBefore("(").trim()
                madeUp = draft.place?.let { "$kind $it" } ?: kind
                choosingSpecies = false
            },
            onClose = { choosingSpecies = false },
        )
    }
    if (confirmingDiscard) {
        BrandSheet(
            title = stringResource(R.string.cf_discard_title),
            message = stringResource(R.string.cf_discard_body),
            onDismiss = { confirmingDiscard = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.cf_discard), SheetKind.DESTRUCTIVE) {
                    confirmingDiscard = false
                    onDiscard()
                },
                SheetButton(stringResource(R.string.cf_keep_editing), SheetKind.SECONDARY) { confirmingDiscard = false },
            ),
        )
    }
}

/** The back circle on a draft, which asks before it leaves. */
@Composable
@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
private fun DraftBack(onBack: () -> Unit) {
    val back = stringResource(R.string.cf_back)
    // At the top of the safe area, as the iPhone's toolbar (BackButton {16, 62}).
    Box(Modifier.windowInsetsPadding(androidx.compose.foundation.layout.WindowInsets.statusBarsIgnoringVisibility).padding(horizontal = 16.dp).padding(top = TopRow.TOP)) {
        Box(
            Modifier.size(TopRow.SIZE).softDisc()
                .clickable(role = Role.Button, onClick = onBack).semantics { contentDescription = back }.testTag("draft-back"),
            contentAlignment = Alignment.Center,
        ) {
            Icon(Sym.ArrowBack, null, tint = Brand.colors.moss, modifier = Modifier.size(20.dp))
        }
    }
}

/**
 * "You weren't sure which of these it is": the shortlist from the list you came
 * from, each with its photo (or its species mark), in the Facts block's border.
 * Nothing in it is a button: which trunk it is, we work out (design C, 2026-12-01).
 */
@Composable
private fun UnsureCard(among: List<Tree>) {
    val brand = Brand.colors
    Column(
        Modifier.fillMaxWidth().border(1.dp, brand.hairline, RoundedCornerShape(16.dp)).padding(horizontal = 16.dp, vertical = 12.dp)
            .testTag("unsure-card"),
    ) {
        Text(stringResource(R.string.cf_unsure_card), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.ink)
        Text(stringResource(R.string.cf_unsure_card_sub), fontSize = 14.sp, color = brand.inkSoft, modifier = Modifier.padding(top = 2.dp, bottom = 6.dp))
        among.forEachIndexed { i, t ->
            if (i > 0) HorizontalDivider(color = brand.hairline)
            Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth().heightIn(min = 48.dp)) {
                Box(Modifier.size(36.dp).clip(RoundedCornerShape(8.dp)).background(brand.surfaceMuted), contentAlignment = Alignment.Center) {
                    val p = t.photo
                    if (p != null) RemoteImage(p.card, null, Modifier.fillMaxSize()) else SpeciesMark(t.commonName, brand.moss, Modifier.fillMaxSize())
                }
                Spacer(Modifier.width(10.dp))
                Text(t.shownName, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink, maxLines = 2)
            }
        }
    }
}

/** The draft as a tree, for the pin map (Sightings.asTree). */
private fun draftTree(d: Collector.Draft, name: String, species: String): Tree = Tree(
    id = "mine-" + d.id,
    name = name,
    species = species,
    age = null,
    ageShort = null,
    lat = d.lat,
    lng = d.lng,
    city = d.place.orEmpty(),
    citySlug = "",
    country = "",
    neighbourhood = "",
    access = "",
    paidEntry = false,
    transport = "",
    story = "",
    storyLatin = emptyList(),
    howToRecognise = "",
    url = "",
    precision = app.ancienttrees.feed.Precision.CONFIRMED,
    photo = null,
    saves = 0,
    mini = false,
)

/**
 * The iPhone's toolbar buttons on your own tree and a draft: a white disc with a
 * soft, wide shadow and no edge, the Discover search field's shadow (Compose
 * scales shadow colour down, so these numbers give the iPhone's softness).
 */
@Composable
internal fun Modifier.softDisc(): Modifier = this
    .shadow(6.dp, CircleShape, ambientColor = androidx.compose.ui.graphics.Color.Black.copy(alpha = 0.18f), spotColor = androidx.compose.ui.graphics.Color.Black.copy(alpha = 0.32f))
    .background(Brand.colors.surface, CircleShape)
