// A tree only you have: ios Screens/TreeDetail.swift with `mine` set, the same
// page as ours with the other half of it drawn (Hidde, 2026-08-24: "het is
// dezelfde boom pagina als onze bomen alleen dan dat de eindgebruiker de velden
// kan invullen"). Your photograph as the hero, the ellipsis menu of what you can
// change, the empty fields offered in green, More photographs, and one action
// in the bar: Share this tree. The pieces it shares with our trees' page come
// from TreeDetail.kt (FactColumn, FactValue, Hairline, BigButton).
//
// Not here yet, its own screen in data/android-parity.json:
// "Merge with another tree" (MergeChooser). "Move the pin" came 2026-11-29.

package app.ancienttrees.ui

import android.content.Intent
import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.IntrinsicSize
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.statusBarsIgnoringVisibility
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.zIndex
import androidx.core.content.FileProvider
import app.ancienttrees.R
import app.ancienttrees.feed.shownName
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.feed.shownCommonName
import app.ancienttrees.account.Collector
import app.ancienttrees.account.MyTrees
import app.ancienttrees.account.OwnSighting
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.CollectRules
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Tree
import kotlinx.coroutines.launch

/** TreeDetail.EditableField: a field on your own tree. */
enum class EditableField { NAME, AGE, GIRTH, STORY }

/** TreeDetail.minePlace: the nearest city we publish within 30 km, the day-trip boundary. */
fun minePlace(catalogue: Catalogue, lat: Double, lng: Double): Pair<String, String>? {
    val best = catalogue.trees.minByOrNull { Geo.km(lat, lng, it.lat, it.lng) } ?: return null
    // TreeDetail.minePlace: only a place the tree stands IN (5 km, the "in Nara"
    // line); further out the town the phone names (Plus answer, 2026-11-22).
    if (Geo.km(lat, lng, best.lat, best.lng) > CollectRules.OUR_PLACE_KM) return null
    return best.city to best.citySlug
}

@Composable
fun OwnTree(
    id: String,
    mine: MyTrees,
    catalogue: Catalogue,
    onBack: () -> Unit,
    onCity: (slug: String, name: String) -> Unit,
    /** The signed-in account, for Merge with another tree (TreeDetail.merge). */
    account: app.ancienttrees.account.Account? = null,
    /** Merged into one of ours: the tick's haptic and "Trees merged" are the root's. */
    onMerged: ((Tree) -> Unit)? = null,
) {
    PlainText { OwnTreeInner(id, mine, catalogue, onBack, onCity, account, onMerged) }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun OwnTreeInner(
    id: String,
    mine: MyTrees,
    catalogue: Catalogue,
    onBack: () -> Unit,
    onCity: (slug: String, name: String) -> Unit,
    account: app.ancienttrees.account.Account?,
    onMerged: ((Tree) -> Unit)?,
) {
    val brand = Brand.colors
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    // The live record, so an edit shows at once.
    val s = mine.byId(id)
    if (s == null) {
        // "That tree is gone" (ContentView .mine).
        Box(Modifier.fillMaxSize().background(brand.ground), contentAlignment = Alignment.Center) {
            Text(stringResource(R.string.ot_gone), fontSize = 17.sp, color = brand.inkSoft)
        }
        return
    }
    val tree = s.asTree()
    var editing by remember { mutableStateOf<EditableField?>(null) }
    var choosingSpecies by remember { mutableStateOf(false) }
    var removing by remember { mutableStateOf(false) }
    var placing by remember { mutableStateOf(false) }
    // Edit tree (EditTree.kt), the one screen for everything on a tree you added.
    var editingTree by remember { mutableStateOf(false) }
    var merging by remember { mutableStateOf(false) }
    var preparing by remember { mutableStateOf(false) }
    var shareFailed by remember { mutableStateOf(false) }
    val place = remember(s.lat, s.lng, catalogue) { minePlace(catalogue, s.lat, s.lng) }
    // TreeDetail.geocodedPlace: too far from any city of ours, the town's own name,
    // grey and not a link (the iPhone's reverseGeocodeLocation, locality first).
    var geocoded by remember(s.lat, s.lng) { mutableStateOf<String?>(null) }
    LaunchedEffect(s.lat, s.lng, place == null) {
        if (place != null || geocoded != null || !android.location.Geocoder.isPresent()) return@LaunchedEffect
        val found = kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.IO) {
            runCatching {
                @Suppress("DEPRECATION")
                android.location.Geocoder(context).getFromLocation(s.lat, s.lng, 1)?.firstOrNull()
            }.getOrNull()
        }
        geocoded = found?.let { it.locality ?: it.adminArea }
        // Sightings.namePlace: a name WE made follows the town the phone names,
        // "A tree in Knaresborough", never "A tree near Ripon" (Plus answer, 2026-11-22).
        val town = found?.locality ?: return@LaunchedEffect
        val near = CollectRules.nearestTree(s.lat, s.lng, catalogue.trees)?.first?.city
        val madeUp = setOfNotNull(
            context.getString(R.string.cf_unnamed),
            near?.let { context.getString(R.string.cf_a_tree_at, context.getString(R.string.cf_near_city, it)) },
        )
        val renamed = context.getString(R.string.cf_a_tree_at, context.getString(R.string.cf_in_city, town))
        CollectRules.renameForTown(s.name, madeUp, renamed)?.let { mine.update(s.id, name = it) }
    }

    BoxWithConstraints(Modifier.fillMaxSize().background(brand.ground)) {
        // heroHeight: the photograph's shape across the page, stopped at 60 percent of
        // the page. The Swift's page is its scroll view: under the status bar, above
        // the home indicator (TreeDetail.swift pageSize), so the navigation bar is
        // not page here either.
        val navBottom = with(androidx.compose.ui.platform.LocalDensity.current) {
            androidx.compose.foundation.layout.WindowInsets.navigationBars
                .getBottom(androidx.compose.ui.platform.LocalDensity.current).toDp()
        }
        val heroHeight = minOf(maxWidth * (4f / 3f), (maxHeight - navBottom) * 0.6f)
        val scroll = rememberScrollState()
        // The photograph and the page, for the glass buttons and the soft top edge (Glass.kt).
        val ownGlass = dev.chrisbanes.haze.rememberHazeState()
        Column(Modifier.fillMaxSize().glassSource(ownGlass).verticalScroll(scroll)) {
            Box(Modifier.zIndex(0f).graphicsLayer { translationY = scroll.value * 0.5f }) {
                OwnPhoto(s, mine, Modifier.fillMaxWidth().height(heroHeight), maxSide = 1600) {
                    Box(Modifier.fillMaxWidth().height(heroHeight).background(brand.surfaceMuted))
                }
            }
            Column(
                verticalArrangement = Arrangement.spacedBy(28.dp),
                modifier = Modifier
                    .zIndex(1f)
                    .fillMaxWidth()
                    .background(brand.ground, RoundedCornerShape(topStart = 16.dp, topEnd = 16.dp))
                    .padding(horizontal = 20.dp)
                    .padding(top = 20.dp),
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text(
                        tree.shownName,
                        fontFamily = BrandFace,
                        fontWeight = FontWeight.Bold,
                        fontSize = 30.sp,
                        lineHeight = 35.sp,
                        color = brand.ink,
                        modifier = Modifier.semantics { heading() },
                    )
                    // placeLink: the city near it, tappable, or nothing when none is near.
                    if (place != null) {
                        val see = stringResource(R.string.see_every_tree_in, place.first)
                        Box(Modifier.heightIn(min = 44.dp), contentAlignment = Alignment.CenterStart) {
                            Text(
                                place.first,
                                fontSize = 15.sp,
                                color = brand.ink,
                                textDecoration = TextDecoration.Underline,
                                maxLines = 1,
                                modifier = Modifier
                                    .clickable(role = Role.Button, interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current) {
                                        onCity(place.second, place.first)
                                    }
                                    .semantics { contentDescription = see },
                            )
                        }
                    }
                    if (place == null) geocoded?.let { named ->
                        Box(Modifier.heightIn(min = 44.dp), contentAlignment = Alignment.CenterStart) {
                            Text(named, fontSize = 15.sp, color = brand.inkSoft, maxLines = 1)
                        }
                    }
                    // Pending while it waits for our look (TreeDetail.swift's mine-awaits, 2026-12-14).
                    if (s.awaitsLook) MineAwaits()
                    if (s.onlyYours) MineOnly()
                    if (s.published) MineStatus()
                    // Pending (TreeDetail.swift's mine-pending): the reader judge has not
                    // taken your change in yet (scripts/reader_edits.py).
                    if (s.published && OwnSighting.pending(s, catalogue.trees.firstOrNull { it.sid == s.id.lowercase() }?.seen)) MinePending()
                    OwnFacts(s, onEdit = { editingTree = true }, onSpecies = { editingTree = true })
                }
                // story: the blank to fill, or the words you wrote.
                if (s.note.isEmpty()) {
                    Blank(stringResource(R.string.ot_prompt_story)) { editingTree = true }
                } else {
                    ExpandableText(
                        androidx.compose.ui.text.AnnotatedString(s.note),
                        lines = 6,
                        style = TextStyle(fontSize = 17.sp, lineHeight = 22.sp, color = brand.ink),
                    )
                }
                MorePhotos(s, mine)
                Spacer(Modifier.height(90.dp).navigationBarsPadding())
            }
        }

        // iOS 26's soft edge over the photograph's top (review 2026-11-11, row 56).
        TopEdge(ownGlass)
        OwnTopButtons(
            glassState = ownGlass,
            onBack = onBack,
            onEditTree = { editingTree = true },
            // The iPhone's second line: not on an approved tree, which is ours by
            // then, nor on one already folded into ours (TreeDetail.swift, live).
            onMerge = if (account != null && s.treeId == null && !s.published) ({ merging = true }) else null,
        )

        // ONE ACTION, AND IT IS SHARE (Hidde, 2026-09-01): the unlisted page, made on the tap.
        Column(Modifier.align(Alignment.BottomCenter).fillMaxWidth().background(brand.ground)) {
            Box(Modifier.fillMaxWidth().height(0.5.dp).background(brand.hairline))
            Row(Modifier.fillMaxWidth().padding(horizontal = 20.dp).padding(top = 10.dp, bottom = 8.dp).navigationBarsPadding()) {
                BigButton(stringResource(R.string.share_tree), Sym.ShareSemibold, Modifier.weight(1f)) {
                    if (preparing) return@BigButton
                    preparing = true
                    scope.launch {
                        val url = mine.publish(s.id)
                        preparing = false
                        if (url == null) {
                            shareFailed = true
                            return@launch
                        }
                        app.ancienttrees.account.Measure.event("share_tapped", mapOf("where" to "your_photo"))
                        // THE CARD BESIDE THE LINK (Kit/ShareCard.swift, Strava): Instagram
                        // takes the picture, Messages takes both.
                        val card = runCatching {
                            kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Default) {
                                val photo = s.photo?.let { path -> mine.photoBytes(path) }?.let { b ->
                                    android.graphics.BitmapFactory.decodeByteArray(b, 0, b.size)
                                }
                                ShareCard.file(context, ShareCard.render(context, photo, s.name, s.species, java.util.Date(s.date)))
                            }
                        }.getOrNull()
                        val image = card?.let { androidx.core.content.FileProvider.getUriForFile(context, context.packageName + ".photos", it) }
                        val send = Intent(Intent.ACTION_SEND).apply {
                            type = if (image != null) "image/jpeg" else "text/plain"
                            putExtra(Intent.EXTRA_SUBJECT, tree.shownName)
                            putExtra(Intent.EXTRA_TEXT, url)
                            if (image != null) {
                                putExtra(Intent.EXTRA_STREAM, image)
                                clipData = android.content.ClipData.newRawUri(null, image)
                                addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
                            }
                        }
                        context.startActivity(Intent.createChooser(send, null))
                    }
                }
            }
        }
    }

    Lingering(editing) { field ->
        FieldEditor(
            field = field,
            initial = when (field) {
                EditableField.NAME -> s.name
                EditableField.AGE -> s.age.orEmpty()
                EditableField.GIRTH -> s.girthCm?.let { metres(it) }.orEmpty()
                EditableField.STORY -> s.note
            },
            onCancel = { editing = null },
            onSave = { text ->
                editing = null
                scope.launch {
                    when (field) {
                        EditableField.NAME -> if (text.isNotEmpty()) mine.update(s.id, name = text)
                        EditableField.AGE -> mine.update(s.id, age = text)
                        // Empty clears it; something unreadable keeps what was there.
                        EditableField.GIRTH -> if (text.isEmpty()) mine.update(s.id, girthCm = 0) else girthCm(text)?.let { mine.update(s.id, girthCm = it) }
                        EditableField.STORY -> mine.update(s.id, note = text)
                    }
                }
            },
        )
    }
    if (choosingSpecies) {
        // SpeciesChooser.swift, as the iPhone's own tree names its species.
        SpeciesChooser(
            catalogue = catalogue,
            // nearbySpecies: ordering only, never a claim.
            nearby = remember(s.lat, s.lng) {
                catalogue.trees.filter { Geo.km(s.lat, s.lng, it.lat, it.lng) < 3 && it.commonName.isNotEmpty() }.map { it.commonName }.distinct()
            },
            current = tree.commonName,
            onPick = { picked ->
                val latin = if ('(' in picked) null else catalogue.scientificName(picked)
                scope.launch { mine.update(s.id, species = if (latin != null) "$picked ($latin)" else picked) }
            },
            onClose = { choosingSpecies = false },
        )
    }
    if (removing) {
        BrandSheet(
            title = stringResource(R.string.ot_remove_title, tree.shownName),
            message = stringResource(R.string.ot_remove_body),
            onDismiss = { removing = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.ot_remove), SheetKind.DESTRUCTIVE) {
                    removing = false
                    // NOT THE PAGE'S SCOPE (ESC-2026-11-28): onBack() leaves the page at
                    // once, which cancelled the removal between deleting the photographs
                    // and deleting the row, so the tree came back on the next load.
                    kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.Main).launch { mine.remove(s.id) }
                    onBack()
                },
                SheetButton(stringResource(R.string.ot_keep), SheetKind.SECONDARY) { removing = false },
            ),
        )
    }
    // MOVE THE PIN (TreeDetail.swift's mine-menu, PlacePin): your tree, so the pin
    // moves on your account at once (ESC-2026-11-28: a reader could not correct it).
    if (placing) {
        PlacePin(
            tree = tree,
            account = null,
            signedIn = true,
            onNeedsSignIn = { },
            onDismiss = { placing = false },
            spanMetres = PinStart.opening(s.lat, s.lng, false, PinStart.codes(), catalogue).let { if (it.metres == PinStart.STREET_METRES) 300.0 else it.metres },
            startAt = PinStart.opening(s.lat, s.lng, false, PinStart.codes(), catalogue).let { app.ancienttrees.feed.Here(it.lat, it.lng) },
            onPlaced = { lat, lng ->
                placing = false
                kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.Main).launch { mine.update(s.id, at = lat to lng) }
            },
        )
    }
    // MERGE WITH ANOTHER TREE (TreeDetail.merge): instant, because it only changes the
    // person's own tree (MyTrees.fold); the tick follows, and further than 400 m it is
    // also the pin correction CollectSheet.reportPin sends.
    if (merging && account != null) {
        MergeChooser(
            catalogue = catalogue,
            lat = s.lat,
            lng = s.lng,
            onMerge = { t ->
                kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.Main).launch {
                    val metres = (Geo.km(s.lat, s.lng, t.lat, t.lng) * 1000).toInt()
                    if (metres > 400) {
                        app.ancienttrees.account.Submission.correction(
                            t.city, t.name,
                            String.format(java.util.Locale.ROOT, "%.6f, %.6f (%s)", s.lat, s.lng, "where the person's own tree stands"),
                            "A tree the person added, merged into this one $metres m from the published position. " +
                                "Our pin was ${if (t.precision == app.ancienttrees.feed.Precision.CONFIRMED) "marked confirmed" else "marked approximate"}.",
                            t.url, account.fresh()?.accessToken,
                        )
                    }
                    app.ancienttrees.account.Collector.tick(account, t.id)
                    if (mine.fold(s.id, t.id, t.name)) onMerged?.invoke(t)
                }
            },
            onClose = { merging = false },
        )
    }
    if (editingTree) {
        EditTree(
            sighting = s,
            mine = mine,
            catalogue = catalogue,
            onClose = { editingTree = false },
            onRemove = {
                // Not the page's scope (ESC-2026-11-28): leaving must not cancel the removal.
                kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.Main).launch { mine.remove(s.id) }
                onBack()
            },
        )
    }
    // NEWS IS THE SNACKBAR: a failed share says so and leaves.
    if (shareFailed) {
        LaunchedEffect(Unit) {
            kotlinx.coroutines.delay(3000)
            shareFailed = false
        }
        Box(Modifier.fillMaxSize().navigationBarsPadding().padding(bottom = 90.dp), contentAlignment = Alignment.BottomCenter) {
            Text(
                stringResource(R.string.ot_share_failed),
                color = brand.surface,
                fontSize = 15.sp,
                modifier = Modifier.padding(horizontal = 20.dp).background(brand.ink, RoundedCornerShape(12.dp)).padding(14.dp),
            )
        }
    }
}

/** mineStatus: said only once it made the map (Hidde, 2026-10-08, iNaturalist's Research Grade). */
@Composable
private fun MineStatus() {
    val brand = Brand.colors
    Row(
        Modifier.fillMaxWidth().background(brand.moss.copy(alpha = 0.12f), RoundedCornerShape(10.dp)).padding(12.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        // The First find seal, gold with a white tick (2026-11-30).
        FirstFindSeal(20.dp)
        Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
            Text(stringResource(R.string.ot_approved), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
            Text(stringResource(R.string.ot_approved_body), fontSize = 13.sp, color = brand.inkSoft)
        }
    }
}

/** mine-awaits: a tree you added that we have not looked at yet (Hidde, 2026-12-14). */
@Composable
private fun MineAwaits() {
    val brand = Brand.colors
    Row(
        Modifier.fillMaxWidth().background(brand.gold.copy(alpha = 0.14f), RoundedCornerShape(10.dp)).padding(12.dp).testTag("mine-awaits"),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        Icon(Sym.History, null, tint = brand.goldInk, modifier = Modifier.size(20.dp))
        Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
            Text(stringResource(R.string.ot_pending), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
            Text(stringResource(R.string.ot_pending_body), fontSize = 13.sp, color = brand.inkSoft)
        }
    }
}

/** mine-only: looked at, not on the map; where it is and that it still can, never a no (Hidde, 2026-12-14). */
@Composable
private fun MineOnly() {
    val brand = Brand.colors
    Row(
        Modifier.fillMaxWidth().background(brand.ink.copy(alpha = 0.05f), RoundedCornerShape(10.dp)).padding(12.dp).testTag("mine-only"),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        Icon(Sym.Park, null, tint = brand.inkSoft, modifier = Modifier.size(20.dp))
        Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
            Text(stringResource(R.string.ot_only), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
            Text(stringResource(R.string.ot_only_body), fontSize = 13.sp, color = brand.inkSoft)
        }
    }
}

/** mine-pending: you changed a tree on the map and the reader judge has not taken it in yet. */
@Composable
private fun MinePending() {
    val brand = Brand.colors
    Row(
        Modifier.fillMaxWidth().background(brand.gold.copy(alpha = 0.14f), RoundedCornerShape(10.dp)).padding(12.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        Icon(Sym.History, null, tint = brand.goldInk, modifier = Modifier.size(20.dp))
        Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
            Text(stringResource(R.string.et_pending), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.ink)
            Text(stringResource(R.string.et_pending_body), fontSize = 13.sp, color = brand.inkSoft)
        }
    }
}

/** factsBlock with your blanks: Age and Girth side by side, Species under them. */
@Composable
private fun OwnFacts(s: OwnSighting, onEdit: (EditableField) -> Unit, onSpecies: () -> Unit) {
    val brand = Brand.colors
    val shape = RoundedCornerShape(14.dp)
    val tree = s.asTree()
    Column(Modifier.fillMaxWidth().clip(shape).background(brand.surface, shape).border(1.dp, brand.hairline, shape)) {
        Column(Modifier.padding(top = 12.dp, bottom = 4.dp).padding(horizontal = 16.dp)) {
            Row(Modifier.height(IntrinsicSize.Min)) {
                Box(Modifier.weight(1f).padding(end = 16.dp)) {
                    val age = s.age
                    if (age == null) {
                        FactColumn(stringResource(R.string.age)) { AddValue(stringResource(R.string.ot_add_age)) { onEdit(EditableField.AGE) } }
                    } else {
                        val first = age.split(',', ';', '(').first().trim()
                        FactColumn(stringResource(R.string.age)) { FactValue(if (first.length > 24) stringResource(R.string.age_see_story) else first) }
                    }
                }
                Box(Modifier.width(1.dp).height(44.dp).background(brand.hairline))
                Box(Modifier.weight(1f).padding(start = 16.dp)) {
                    FactColumn(stringResource(R.string.girth)) {
                        val g = s.girthCm
                        if (g != null) FactValue(stringResource(R.string.girth_value, metres(g)))
                        else AddValue(stringResource(R.string.ot_add_girth)) { onEdit(EditableField.GIRTH) }
                    }
                }
            }
            Column(Modifier.fillMaxWidth()) {
                Hairline()
                val addSpecies = stringResource(R.string.ot_add_species)
                Box(
                    // TreeDetail.swift speciesColumn: the whole column is one button,
                    // at least 44, the label and "Add" inside it; with its own 44 under
                    // the label the card ran 18 taller than the iPhone's.
                    Modifier.padding(top = 10.dp).let {
                        if (tree.species.isEmpty()) it.fillMaxWidth().heightIn(min = 44.dp)
                            .clickable(role = Role.Button, onClick = onSpecies)
                            .semantics(mergeDescendants = true) { contentDescription = addSpecies }
                        else it
                    },
                ) {
                    // ON YOUR OWN TREE THIS NAMES THE SPECIES, it does not browse to one.
                    FactColumn(stringResource(R.string.species)) {
                        if (tree.species.isEmpty()) {
                            AddValue(addSpecies, null)
                        } else {
                            Text(
                                tree.shownCommonName,
                                fontFamily = BrandFace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 19.sp,
                                lineHeight = 23.sp,
                                color = brand.moss,
                                maxLines = 2,
                                modifier = Modifier.clickable(role = Role.Button, onClick = onSpecies),
                            )
                        }
                    }
                }
            }
        }
    }
}

/** addValue: "Add", never "Add it"; the label above names the field. */
@Composable
private fun AddValue(label: String, onClick: (() -> Unit)?) {
    val brand = Brand.colors
    Row(
        // Its own 44 button (age, girth), or, inside a column that is the button
        // (species: TreeDetail.swift speciesColumn), plain words at their height.
        if (onClick == null) Modifier else Modifier
            .heightIn(min = 44.dp)
            .clickable(role = Role.Button, interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current, onClick = onClick)
            .semantics { contentDescription = label },
        verticalAlignment = Alignment.Top,
        horizontalArrangement = Arrangement.spacedBy(4.dp),
    ) {
        Icon(Sym.AddCircle, null, tint = brand.moss, modifier = Modifier.size(18.dp).padding(top = 2.dp))
        Text(stringResource(R.string.ot_add), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.moss)
    }
}

/** blank: an empty field offered rather than hidden, in green. */
@Composable
private fun Blank(label: String, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        Modifier.heightIn(min = 44.dp).clickable(role = Role.Button, onClick = onClick),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(5.dp),
    ) {
        Icon(Sym.AddCircle, null, tint = brand.moss, modifier = Modifier.size(18.dp))
        Text(label, fontSize = 15.sp, color = brand.moss)
    }
}

/** morePhotosRow: the further photographs, and an Add photo tile with camera or library. */
@Composable
private fun MorePhotos(s: OwnSighting, mine: MyTrees) {
    val brand = Brand.colors
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var menu by remember { mutableStateOf(false) }
    val shot = remember { java.io.File(context.cacheDir, "photos").apply { mkdirs() }.let { java.io.File(it, "extra.jpg") } }
    // Each with the month its file says, the camera's being now (2026-11-20).
    fun add(bytes: ByteArray?, fromCamera: Boolean = false) {
        scope.launch {
            val jpeg = bytes?.let { Collector.downsized(it) } ?: return@launch
            val month = Collector.month(Collector.takenIn(bytes) ?: if (fromCamera) java.util.Date() else null)
            mine.addExtra(s.id, jpeg, month)
        }
    }
    val room = (MyTrees.MAX_EXTRAS - s.extras.size).coerceAtLeast(1)
    val library = rememberGalleryPick(maxOf(2, room)) { uris ->
        for (u in uris.take(room)) add(runCatching { context.contentResolver.openInputStream(u)?.use { it.readBytes() } }.getOrNull())
    }
    // The camera inside the app (InAppCamera.kt, 2026-12-02), so Android never ends it behind the camera.
    val camera = rememberInAppCamera(onChooseInstead = { library() }) { ok ->
        if (!ok) return@rememberInAppCamera
        val raw = runCatching { shot.readBytes() }.getOrNull()
        shot.delete()
        // Every camera photograph also in the gallery (CameraPicker.swift: CameraRoll.keep).
        raw?.let { r -> kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.IO).launch { app.ancienttrees.account.CameraRoll.keep(context, r) } }
        add(raw, fromCamera = true)
    }
    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text(stringResource(R.string.ot_more_photos), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink)
        Text(stringResource(R.string.ot_more_photos_body), fontSize = 13.sp, color = brand.inkSoft)
        Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            for (path in listOfNotNull(s.sign) + s.extras) {
                OwnPhoto(s.copy(photo = path, demo = null), mine, Modifier.size(88.dp).clip(RoundedCornerShape(12.dp)), maxSide = 300) {}
            }
            if (s.extras.size < MyTrees.MAX_EXTRAS) {
                Box {
                    Column(
                        Modifier
                            .size(88.dp)
                            .background(brand.surfaceMuted, RoundedCornerShape(12.dp))
                            .clickable(role = Role.Button) { menu = true },
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(6.dp, Alignment.CenterVertically),
                    ) {
                        Icon(Sym.Add, null, tint = brand.moss, modifier = Modifier.size(22.dp))
                        Text(stringResource(R.string.ot_add_photo), fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
                    }
                    DropdownMenu(expanded = menu, onDismissRequest = { menu = false }, containerColor = brand.surface) {
                        DropdownMenuItem(
                            text = { MenuText(stringResource(R.string.collect_camera), brand.ink) },
                            leadingIcon = { Icon(Sym.PhotoCamera, null, tint = brand.ink) },
                            onClick = {
                                menu = false
                                runCatching { camera.launch(shot) }
                            },
                        )
                        DropdownMenuItem(
                            text = { MenuText(stringResource(R.string.cf_choose), brand.ink) },
                            leadingIcon = { Icon(Sym.PhotoLibrary, null, tint = brand.ink) },
                            onClick = {
                                menu = false
                                library()
                            },
                        )
                    }
                }
            }
        }
    }
}

/** Back, and the ellipsis menu: the fields you can fill, then Remove, last and marked. */
@Composable
@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
private fun OwnTopButtons(glassState: dev.chrisbanes.haze.HazeState?, onBack: () -> Unit, onEditTree: () -> Unit, onMerge: (() -> Unit)? = null) {
    val brand = Brand.colors
    var menu by remember { mutableStateOf(false) }
    Row(
        // At the top of the safe area, as the iPhone's toolbar (BackButton {16, 62}).
        Modifier.fillMaxWidth().windowInsetsPadding(androidx.compose.foundation.layout.WindowInsets.statusBarsIgnoringVisibility).padding(horizontal = 16.dp).padding(top = TopRow.TOP),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        val back = stringResource(R.string.back)
        Box(
            // Glass circles tinted by the photograph, as the tree page's (review row 57).
            Modifier.size(TopRow.SIZE).shadow(2.dp, CircleShape).glass(glassState, CircleShape, brand.surface)
                .clickable(role = Role.Button, onClick = onBack).semantics { contentDescription = back },
            contentAlignment = Alignment.Center,
        ) {
            Icon(Sym.ArrowBack, null, tint = brand.moss, modifier = Modifier.size(20.dp))
        }
        Spacer(Modifier.weight(1f))
        val more = stringResource(R.string.ot_more)
        Box {
            Box(
                Modifier.size(TopRow.SIZE).shadow(2.dp, CircleShape).glass(glassState, CircleShape, brand.surface)
                    .clickable(role = Role.Button) { menu = true }.semantics { contentDescription = more },
                contentAlignment = Alignment.Center,
            ) {
                Icon(Sym.MoreVert, null, tint = brand.moss, modifier = Modifier.size(22.dp)) // overflow: Android's form
            }
            DropdownMenu(expanded = menu, onDismissRequest = { menu = false }, containerColor = brand.surface) {
                @Composable
                fun item(label: Int, icon: androidx.compose.ui.graphics.vector.ImageVector, danger: Boolean = false, go: () -> Unit) =
                    DropdownMenuItem(
                        text = { MenuText(stringResource(label), if (danger) brand.dangerText else brand.ink) },
                        leadingIcon = { Icon(icon, null, tint = if (danger) brand.dangerText else brand.ink, modifier = Modifier.size(20.dp)) },
                        onClick = {
                            menu = false
                            go()
                        },
                    )
                // ONE EDIT TREE (Hidde, 2026-11-30), as the iPhone's menu: the field lines
                // and Remove moved into EditTree.kt; Merge is its second line (2026-12-06,
                // Hidde: "Ja, Merge erbij", one design on every platform).
                item(R.string.et_menu, Sym.Edit) { onEditTree() }
                if (onMerge != null) item(R.string.ot_merge, Sym.Merge) { onMerge() }
            }
        }
    }
}

/** FieldEditor: one sheet for every blank, Cancel and Save at the top, the prompt as its title. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun FieldEditor(field: EditableField, initial: String, onCancel: () -> Unit, onSave: (String) -> Unit) {
    val brand = Brand.colors
    var text by remember { mutableStateOf(initial) }
    val focus = remember { FocusRequester() }
    // The keyboard up with the sheet, as the iPhone's `.onAppear { focused = true }`;
    // requestFocus alone left it down inside a sheet (the note sheet, 2026-11-17).
    val keyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
    LaunchedEffect(Unit) {
        // A beat for the sheet to attach: on the first frame the keyboard was asked
        // for and did not come (the age field, test-account walk 2026-11-17).
        kotlinx.coroutines.delay(150)
        runCatching { focus.requestFocus(); keyboard?.show() }
    }
    val prompt = stringResource(
        when (field) {
            EditableField.NAME -> R.string.ot_prompt_name
            EditableField.AGE -> R.string.ot_prompt_age
            EditableField.GIRTH -> R.string.ot_prompt_girth
            EditableField.STORY -> R.string.ot_prompt_story
        },
    )
    AppSheet(
        onDismissRequest = onCancel,
        containerColor = brand.ground,
    ) {
        Column(Modifier.fillMaxWidth().padding(bottom = 16.dp).imePadding()) {
            // Android's dialog bar (SheetNavBar): the X for Cancel, the prompt, Save at the end.
            SheetNavBar(
                full = false,
                leading = stringResource(R.string.cancel) to onCancel,
                title = prompt,
                trailing = stringResource(R.string.ot_save) to { onSave(text.trim()) },
            )
            Column(Modifier.fillMaxWidth().padding(horizontal = 16.dp)) {
            Spacer(Modifier.height(12.dp))
            BasicTextField(
                value = text,
                onValueChange = { text = it },
                textStyle = sfStyle(fontSize = 17.sp, color = brand.ink),
                cursorBrush = SolidColor(brand.moss),
                singleLine = field != EditableField.STORY,
                minLines = if (field == EditableField.STORY) 4 else 1,
                keyboardOptions = KeyboardOptions(keyboardType = if (field == EditableField.GIRTH) KeyboardType.Decimal else KeyboardType.Text),
                modifier = Modifier.fillMaxWidth().focusRequester(focus),
                decorationBox = { inner ->
                    Box {
                        if (text.isEmpty()) Text(prompt, fontSize = 17.sp, color = brand.inkSoft.copy(alpha = 0.6f))
                        inner()
                    }
                },
            )
            // The iPhone's EditField.hint (TreeDetail.swift): girth explains the
            // unit; the story says, where it is typed, that the words go public
            // with the profile name once the tree is live (Hidde, 2026-11-15:
            // "zeg dus ook dat het openbaar wordt"; scripts/reader_text_notes.py).
            val hint = when (field) {
                EditableField.GIRTH -> stringResource(R.string.ot_girth_hint)
                EditableField.STORY -> stringResource(R.string.ot_story_hint)
                else -> null
            }
            if (hint != null) {
                Spacer(Modifier.height(12.dp))
                Text(hint, fontSize = 13.sp, color = brand.inkSoft)
            }
            Spacer(Modifier.height(24.dp))
            }
        }
    }
}
