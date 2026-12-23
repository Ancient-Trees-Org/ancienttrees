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

private enum class Field { NAME, AGE, GIRTH, STORY }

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
    var name by remember { mutableStateOf(draft.name) }
    var named by remember { mutableStateOf(false) }
    var age by remember { mutableStateOf("") }
    var girth by remember { mutableStateOf<Int?>(null) }
    var species by remember { mutableStateOf("") }
    var story by remember { mutableStateOf("") }
    var extras by remember { mutableStateOf(draft.extras) }
    var extraMonths by remember { mutableStateOf(draft.extras.indices.map { draft.extraMonths.getOrNull(it) }) }
    var editing by remember { mutableStateOf<Field?>(null) }
    var choosingSpecies by remember { mutableStateOf(false) }
    var confirmingDiscard by remember { mutableStateOf(false) }
    var removing by remember { mutableStateOf(false) }
    var placing by remember { mutableStateOf(false) }
    var merging by remember { mutableStateOf(false) }
    var saving by remember { mutableStateOf(false) }
    var saveFailed by remember { mutableStateOf(false) }
    var savedId by remember { mutableStateOf<String?>(null) }
    var savedName by remember { mutableStateOf<String?>(null) }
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
        OwnTree(savedId!!, saved, catalogue, onBack = onDiscard, onCity = { slug, n -> onCity?.invoke(slug, n) })
        savedName?.let { n ->
            val done = { savedName = null }
            BrandSheet(
                icon = Sym.VerifiedFill,
                // The name under the title, not in it: "You added A tree in
                // Amsterdam" reads wrong. No "with your photograph".
                title = stringResource(R.string.cf_added_title),
                message = n,
                onDismiss = done,
                buttons = listOf(SheetButton(stringResource(R.string.cf_done), SheetKind.PRIMARY, tag = "saved-done", action = done)),
                // What happens next (TreeDetail.swift saved-next; Hidde, 2026-12-14).
                extra = {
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
            girthCm = girth, extras = extras, extraMonths = extraMonths)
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
                ok && mine.byId(d.id) != null -> { savedId = d.id; savedName = d.name }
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
        Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState())) {
            val bmp = remember(draft.jpeg) {
                draft.jpeg?.takeIf { it.size > 1 }?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }
            }
            // heroHeight: the photograph's shape across the page, at most 60 percent of the screen.
            val screen = androidx.compose.ui.platform.LocalConfiguration.current
            val heroH = remember(bmp, screen) {
                val w = screen.screenWidthDp.toFloat()
                val ratio = bmp?.let { it.width.toFloat() / it.height } ?: 1f
                minOf(w / ratio, screen.screenHeightDp * 0.6f).dp
            }
            Box(Modifier.fillMaxWidth().height(heroH)) {
                if (bmp != null) {
                    Image(bmp.asImageBitmap(), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
                }
            }
            Column(
                verticalArrangement = Arrangement.spacedBy(28.dp),
                modifier = Modifier.padding(horizontal = 20.dp).padding(top = 20.dp),
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Text(
                        if (unsure) stringResource(R.string.cf_unsure_title) else name,
                        fontFamily = BrandFace,
                        fontWeight = FontWeight.ExtraBold,
                        fontSize = 28.sp,
                        lineHeight = 33.sp,
                        color = brand.ink,
                        modifier = if (unsure) Modifier else Modifier.clickable(role = Role.Button) { editing = Field.NAME },
                    )
                    if (unsure) {
                        UnsureCard(among)
                    } else if (place != null) {
                        // placeLink: the city near it, tappable, or nothing when none is near.
                        val see = stringResource(R.string.see_every_tree_in, place.first)
                        Box(Modifier.heightIn(min = 44.dp), contentAlignment = Alignment.CenterStart) {
                            Text(
                                place.first,
                                fontSize = 15.sp,
                                color = brand.ink,
                                textDecoration = TextDecoration.Underline,
                                maxLines = 1,
                                modifier = if (onCity == null) Modifier else Modifier
                                    .clickable(role = Role.Button, interactionSource = remember { MutableInteractionSource() }, indication = androidx.compose.foundation.LocalIndication.current) {
                                        onCity(place.second, place.first)
                                    }
                                    .semantics { contentDescription = see }
                                    .testTag("draft-city"),
                            )
                        }
                    }
                    Facts(age, girth, species, onAge = { editing = Field.AGE }, onGirth = { editing = Field.GIRTH }, onSpecies = { choosingSpecies = true })
                }
                if (story.isEmpty()) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        modifier = Modifier.heightIn(min = 44.dp).clickable(role = Role.Button) { editing = Field.STORY },
                    ) {
                        Icon(Sym.AddCircle, null, tint = brand.moss, modifier = Modifier.size(18.dp))
                        Spacer(Modifier.width(5.dp))
                        Text(stringResource(if (unsure) R.string.cf_tells_apart else R.string.cf_special), fontSize = 15.sp, color = brand.moss)
                    }
                } else {
                    Text(story, fontSize = 17.sp, lineHeight = 22.sp, color = brand.ink, modifier = Modifier.clickable { editing = Field.STORY })
                }
                // morePhotosRow: up to three further photographs, the sign among
                // them, and the Add photo tile with camera or your photos.
                Column(verticalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.testTag("more-photos")) {
                    Text(stringResource(R.string.cf_more_photos), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = brand.ink)
                    Text(stringResource(R.string.ot_more_photos_body), fontSize = 13.sp, color = brand.inkSoft)
                    var tileMenu by remember { mutableStateOf(false) }
                    Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        for (e in extras) {
                            val b = remember(e) { BitmapFactory.decodeByteArray(e, 0, e.size) }
                            if (b != null) {
                                Image(b.asImageBitmap(), null, contentScale = ContentScale.Crop, modifier = Modifier.size(88.dp).clip(RoundedCornerShape(12.dp)).testTag("draft-extra-photo"))
                            }
                        }
                        if (extras.size < Collector.MAX_EXTRAS) {
                            Box {
                                Column(
                                    Modifier
                                        .size(88.dp)
                                        .background(brand.surfaceMuted, RoundedCornerShape(12.dp))
                                        .clickable(role = Role.Button) { tileMenu = true }
                                        .testTag("add-extra-photo"),
                                    horizontalAlignment = Alignment.CenterHorizontally,
                                    verticalArrangement = Arrangement.spacedBy(6.dp, Alignment.CenterVertically),
                                ) {
                                    Icon(Sym.Add, null, tint = brand.moss, modifier = Modifier.size(22.dp))
                                    Text(stringResource(R.string.ot_add_photo), fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
                                }
                                DropdownMenu(expanded = tileMenu, onDismissRequest = { tileMenu = false }, containerColor = brand.surface) {
                                    DropdownMenuItem(
                                        text = { MenuText(stringResource(R.string.collect_camera), brand.ink) },
                                        leadingIcon = { Icon(Sym.PhotoCamera, null, tint = brand.ink) },
                                        onClick = {
                                            tileMenu = false
                                            runCatching { extraCamera.launch(shotFile) }
                                        },
                                    )
                                    DropdownMenuItem(
                                        text = { MenuText(stringResource(R.string.cf_choose), brand.ink) },
                                        leadingIcon = { Icon(Sym.PhotoLibrary, null, tint = brand.ink) },
                                        onClick = {
                                            tileMenu = false
                                            extraLibrary()
                                        },
                                    )
                                }
                            }
                        }
                    }
                }
                Spacer(Modifier.height(90.dp))
            }
        }

        // The back circle, which asks before anything is thrown away, and the
        // ellipsis menu your saved tree carries: the fields you can fill, then
        // Remove, last and marked (TreeDetail's mine-menu, drafts included).
        DraftTopButtons(
            onBack = { if (!saving) confirmingDiscard = true },
            onEdit = { editing = it },
            onSpecies = { choosingSpecies = true },
            onRemove = { removing = true },
            onMovePin = { placing = true },
            onMerge = if (account != null && onMerged != null && !unsure) ({ merging = true }) else null,
            nameable = !unsure,
        )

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
                // The name followed the old place ("A tree in Amsterdam"): it follows
                // the new one too, unless the reader typed a name of their own.
                if (!named) {
                    name = minePlace(catalogue, lat, lng)
                        ?.let { context.getString(R.string.cf_a_tree_at, context.getString(R.string.cf_in_city, it.first)) }
                        ?: context.getString(R.string.cf_unnamed)
                }
                draft = draft.copy(lat = lat, lng = lng, fixNote = "placed on the map by the reader", place = null)
                placing = false
            },
        )
    }
    // MERGE WITH ANOTHER TREE (TreeDetail.merge): the photographs go to that tree
    // of ours and it is ticked, instantly; further than 400 m it is also the pin
    // correction CollectSheet.reportPin sends.
    if (merging && account != null) {
        MergeChooser(
            catalogue = catalogue,
            lat = draft.lat,
            lng = draft.lng,
            onMerge = { t ->
                scope.launch {
                    val jpeg = draft.jpeg
                    val ok = if (jpeg != null) {
                        Collector.collect(account, t.id, t.name, jpeg, draft.lat, draft.lng, extras, draft.taken,
                            draft.takenBasis, extraMonths, draft.photoFrom, draft.fixNote)
                    } else {
                        Collector.tick(account, t.id)
                    }
                    val metres = (Geo.km(draft.lat, draft.lng, t.lat, t.lng) * 1000).toInt()
                    if (ok && metres > 400) {
                        Submission.correction(
                            t.city, t.name,
                            String.format(java.util.Locale.ROOT, "%.6f, %.6f (%s)", draft.lat, draft.lng, draft.fixNote.ifEmpty { "where the person's own tree stands" }),
                            "A tree the person added, merged into this one $metres m from the published position. " +
                                "Our pin was ${if (t.precision == app.ancienttrees.feed.Precision.CONFIRMED) "marked confirmed" else "marked approximate"}.",
                            t.url, account.fresh()?.accessToken,
                        )
                    }
                    if (ok) onMerged?.invoke(t) else saveFailed = true
                }
            },
            onClose = { merging = false },
        )
    }
    if (removing) {
        BrandSheet(
            title = stringResource(R.string.ot_remove_title, name),
            message = stringResource(R.string.ot_remove_body),
            onDismiss = { removing = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.ot_remove), SheetKind.DESTRUCTIVE) {
                    removing = false
                    onDiscard()
                },
                SheetButton(stringResource(R.string.ot_keep), SheetKind.SECONDARY) { removing = false },
            ),
        )
    }

    Lingering(editing) { f ->
        FieldEditor(
            prompt = stringResource(
                when (f) {
                    Field.NAME -> R.string.cf_q_name
                    Field.AGE -> R.string.cf_q_age
                    Field.GIRTH -> R.string.cf_q_girth
                    Field.STORY -> R.string.cf_special
                },
            ),
            // The iPhone's EditField.hint: girth explains the unit; the story says,
            // where it is typed, that the words go public with the profile name
            // (Hidde, 2026-11-15; qa check_a_readers_words_go_public_only_after_the_field_said_so).
            hint = when (f) {
                Field.GIRTH -> stringResource(R.string.cf_girth_hint)
                Field.STORY -> stringResource(R.string.ot_story_hint)
                else -> null
            },
            decimal = f == Field.GIRTH,
            initial = when (f) {
                Field.NAME -> name
                Field.AGE -> age
                Field.GIRTH -> girth?.let { String.format(java.util.Locale.ROOT, "%.1f", it / 100.0) }.orEmpty()
                Field.STORY -> story
            },
            long = f == Field.STORY,
            onSave = { text ->
                when (f) {
                    Field.NAME -> if (text.isNotEmpty()) { name = text; named = true }
                    Field.AGE -> age = text
                    Field.GIRTH -> girth = if (text.isEmpty()) null else girthCm(text) ?: girth
                    Field.STORY -> story = text
                }
                editing = null
            },
            onCancel = { editing = null },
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
                if (!named) {
                    val kind = picked.substringBefore("(").trim()
                    name = draft.place?.let { "$kind $it" } ?: kind
                }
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

/** OwnTree's top row on a draft: back that asks, and the ⋯ menu (TreeDetail's mine-menu). */
@Composable
@OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
private fun DraftTopButtons(
    onBack: () -> Unit,
    onEdit: (Field) -> Unit,
    onSpecies: () -> Unit,
    onRemove: () -> Unit,
    onMovePin: () -> Unit,
    onMerge: (() -> Unit)?,
    /** "I'm not sure which": no name to change, the shortlist stands for it. */
    nameable: Boolean = true,
) {
    val brand = Brand.colors
    var menu by remember { mutableStateOf(false) }
    Row(
        // At the top of the safe area, as the iPhone's toolbar (BackButton {16, 62}).
        Modifier.fillMaxWidth().windowInsetsPadding(androidx.compose.foundation.layout.WindowInsets.statusBarsIgnoringVisibility).padding(horizontal = 16.dp).padding(top = TopRow.TOP),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        val back = stringResource(R.string.cf_back)
        Box(
            Modifier.size(TopRow.SIZE).softDisc()
                .clickable(role = Role.Button, onClick = onBack).semantics { contentDescription = back }.testTag("draft-back"),
            contentAlignment = Alignment.Center,
        ) {
            Icon(Sym.ArrowBack, null, tint = brand.moss, modifier = Modifier.size(20.dp))
        }
        Spacer(Modifier.weight(1f))
        val more = stringResource(R.string.ot_more)
        Box {
            Box(
                Modifier.size(TopRow.SIZE).softDisc()
                    .clickable(role = Role.Button) { menu = true }.semantics { contentDescription = more }.testTag("mine-menu"),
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
                if (nameable) item(R.string.ot_change_name, Sym.Edit) { onEdit(Field.NAME) }
                item(R.string.ot_change_species, Sym.Leaf) { onSpecies() }
                item(R.string.ot_change_age, Sym.CalendarMonth) { onEdit(Field.AGE) }
                item(R.string.ot_change_girth, Sym.Straighten) { onEdit(Field.GIRTH) }
                item(R.string.ot_move_pin, Sym.PinDrop) { onMovePin() }
                // A draft is neither ours nor folded into ours yet, so it may merge.
                if (onMerge != null) item(R.string.ot_merge, Sym.Merge) { onMerge() }
                HorizontalDivider(color = brand.hairline)
                item(R.string.ot_remove_tree, Sym.Delete, danger = true) { onRemove() }
            }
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

/** The bordered block, labels on top: Age and Girth side by side, Species under them. */
@Composable
private fun Facts(age: String, girth: Int?, species: String, onAge: () -> Unit, onGirth: () -> Unit, onSpecies: () -> Unit) {
    val brand = Brand.colors
    Column(
        Modifier
            .padding(top = 10.dp)
            .fillMaxWidth()
            .border(1.dp, brand.hairline, RoundedCornerShape(14.dp))
            .padding(horizontal = 16.dp, vertical = 12.dp),
    ) {
        Row(Modifier.height(androidx.compose.foundation.layout.IntrinsicSize.Min)) {
            FactColumn(stringResource(R.string.cf_age), age.ifEmpty { null }, Modifier.weight(1f), onAge)
            VerticalDivider(color = brand.hairline, modifier = Modifier.padding(horizontal = 12.dp))
            FactColumn(stringResource(R.string.cf_girth), girth?.let { metres(it) }, Modifier.weight(1f), onGirth)
        }
        HorizontalDivider(color = brand.hairline, modifier = Modifier.padding(vertical = 10.dp))
        FactColumn(stringResource(R.string.cf_species), SpeciesShown.name(species.substringBefore("(").trim()).ifEmpty { null }, Modifier.fillMaxWidth(), onSpecies)
    }
}

@Composable
private fun FactColumn(label: String, value: String?, modifier: Modifier, onClick: () -> Unit) {
    val brand = Brand.colors
    Column(modifier.heightIn(min = 44.dp).clickable(role = Role.Button, onClick = onClick), verticalArrangement = Arrangement.spacedBy(2.dp)) {
        Text(label, fontSize = 13.sp, color = brand.inkSoft)
        if (value == null) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Sym.AddCircle, null, tint = brand.moss, modifier = Modifier.size(15.dp))
                Spacer(Modifier.width(4.dp))
                Text(stringResource(R.string.cf_add), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = brand.moss)
            }
        } else {
            Text(value, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 19.sp, color = brand.ink, maxLines = 2)
        }
    }
}

/**
 * FieldEditor: one sheet for every blank, the same as OwnTree's (the iPhone has one
 * FieldEditor for both): Android's dialog bar, the field itself 4 lines tall for
 * the story so every part of it takes a tap, a decimal keypad for girth, and the
 * keyboard up with the sheet (TreeDetail.swift `.onAppear { focused = true }`).
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun FieldEditor(prompt: String, hint: String?, decimal: Boolean, initial: String, long: Boolean, onSave: (String) -> Unit, onCancel: () -> Unit) {
    val brand = Brand.colors
    var text by remember { mutableStateOf(initial) }
    val focus = remember { FocusRequester() }
    val keyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
    LaunchedEffect(Unit) {
        // A beat for the sheet to attach: on the first frame the keyboard was asked
        // for and did not come (the age field, test-account walk 2026-11-17).
        kotlinx.coroutines.delay(150)
        runCatching { focus.requestFocus(); keyboard?.show() }
    }
    AppSheet(onDismissRequest = onCancel, containerColor = brand.ground) {
        Column(Modifier.fillMaxWidth().padding(bottom = 16.dp).imePadding()) {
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
                    singleLine = !long,
                    minLines = if (long) 4 else 1,
                    keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(
                        keyboardType = if (decimal) androidx.compose.ui.text.input.KeyboardType.Decimal else androidx.compose.ui.text.input.KeyboardType.Text,
                    ),
                    modifier = Modifier.fillMaxWidth().focusRequester(focus),
                    decorationBox = { inner ->
                        Box {
                            if (text.isEmpty()) Text(prompt, fontSize = 17.sp, color = brand.inkSoft.copy(alpha = 0.6f))
                            inner()
                        }
                    },
                )
                if (hint != null) {
                    Spacer(Modifier.height(12.dp))
                    Text(hint, fontSize = 13.sp, color = brand.inkSoft)
                }
                Spacer(Modifier.height(24.dp))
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
