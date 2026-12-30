// EDIT TREE: everything about a tree you added, on one screen. The iPhone's
// Screens/EditTree.swift (Hidde, 2026-11-30, "Ja, bouw het"; contract in
// drafts/design-2026-11-30-edit-tree/SPEC.md), in Android's form where the system
// has one: Material's full-screen dialog bar (SheetNavBar: the X, the title, Save)
// and its outlined fields (FormField). The rest is the iPhone's: the sections, their
// order, the words, the photo sheet and the confirmations.
//
// The text fields and the pin are kept here until Save and written in one
// MyTrees.update; a photograph added, deleted or given another month is written at
// once, as Polarsteps does with photos. Nothing is kept on the phone (hard rule 11).

package app.ancienttrees.ui

import app.ancienttrees.feed.shownCity
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.runtime.LaunchedEffect
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.feed.SpeciesShown
import app.ancienttrees.account.Collector
import app.ancienttrees.account.MyTrees
import app.ancienttrees.account.OwnSighting
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.Geo
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import java.util.Calendar
import java.util.Locale

/** The month of a photograph, short ("Oct"), in English as the iPhone's EditTree.monthName. */
fun monthShort(m: Int): String =
    if (m in 1..12) java.text.DateFormatSymbols(Locale.UK).shortMonths[m - 1] else ""

@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
fun EditTree(
    sighting: OwnSighting,
    mine: MyTrees,
    catalogue: Catalogue,
    onClose: () -> Unit,
    /** Remove this tree, confirmed here; the page removes it and leaves. */
    onRemove: () -> Unit,
    /**
     * The tree as it stands on the map, when it does: its page's own text can be edited
     * too (Hidde, 2026-12-15). That text is ours, not a field of your row, so a change to
     * it goes as a suggested edit, signed with `account`.
     */
    published: app.ancienttrees.feed.Tree? = null,
    account: app.ancienttrees.account.Account? = null,
    /** The text went: the page shows its Pending card and the snackbar. */
    onSuggested: () -> Unit = {},
    /** Merge with one of ours, above Remove (EditTree.swift onMerge, 2026-12-30); null where it cannot. */
    onMerge: ((app.ancienttrees.feed.Tree) -> Unit)? = null,
    /** Opened from one line on your own page: the cursor stands in that field (EditTree.swift startAt). */
    startAt: EditableField? = null,
) {
    val brand = Brand.colors
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    val live = mine.byId(sighting.id) ?: sighting
    val girthText = sighting.girthCm?.let { metres(it) }.orEmpty()

    var name by remember { mutableStateOf(sighting.name) }
    var species by remember { mutableStateOf(sighting.species.orEmpty()) }
    var age by remember { mutableStateOf(sighting.age.orEmpty()) }
    var girth by remember { mutableStateOf(girthText) }
    var note by remember { mutableStateOf(sighting.note) }
    var story by remember { mutableStateOf(published?.story.orEmpty()) }
    var sending by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    val newStory = published?.let { changedStory(it.story, story) }
    var lat by remember { mutableStateOf(sighting.lat) }
    var lng by remember { mutableStateOf(sighting.lng) }

    var choosingSpecies by remember { mutableStateOf(false) }
    var placing by remember { mutableStateOf(false) }
    var viewing by remember { mutableStateOf<Int?>(null) } // -1 the lead, n a further one
    var discarding by remember { mutableStateOf(false) }
    var removing by remember { mutableStateOf(false) }
    var merging by remember { mutableStateOf(false) }
    val cursor = remember { FocusRequester() }
    fun Modifier.at(f: EditableField) = if (f == startAt) focusRequester(cursor) else this
    if (startAt != null) {
        val keyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
        LaunchedEffect(Unit) {
            // After the screen has risen; a focus asked for during it is dropped.
            kotlinx.coroutines.delay(450)
            runCatching { cursor.requestFocus(); keyboard?.show() }
        }
    }

    val dirty = name != sighting.name || species != sighting.species.orEmpty() || age != sighting.age.orEmpty() ||
        girth != girthText || note != sighting.note || newStory != null ||
        kotlin.math.abs(lat - sighting.lat) > 0.000001 || kotlin.math.abs(lng - sighting.lng) > 0.000001

    fun cancel() { if (dirty) discarding = true else onClose() }

    fun save() {
        val g: Int? = when {
            girth == girthText -> null
            girth.isBlank() -> 0
            // Something unreadable keeps what was there (the field editor's rule).
            else -> girthCm(girth)
        }
        val moved = kotlin.math.abs(lat - sighting.lat) > 0.000001 || kotlin.math.abs(lng - sighting.lng) > 0.000001
        // Not the sheet's scope: closing it must not cancel the write.
        CoroutineScope(Dispatchers.Main).launch {
            mine.update(
                sighting.id,
                name = if (name != sighting.name) OwnSighting.oneLine(name) else null,
                species = if (species != sighting.species.orEmpty()) species else null,
                age = if (age != sighting.age.orEmpty()) age else null,
                girthCm = g,
                note = if (note != sighting.note) note else null,
                at = if (moved) lat to lng else null,
            )
        }
        onClose()
    }

    // The page's text first, because it needs the network: when it does not go
    // through, the screen stays open with everything you typed.
    fun send() {
        if (sending) return
        if (published == null || account == null || newStory == null) { save(); return }
        sending = true
        failed = false
        scope.launch {
            val ok = postSuggestion(published, listOf(storyLine(newStory)), null, account)
            sending = false
            if (ok) { save(); onSuggested() } else failed = true
        }
    }

    // The add-a-photo flow of MorePhotos: camera or library, each with its month.
    val shot = remember { java.io.File(context.cacheDir, "photos").apply { mkdirs() }.let { java.io.File(it, "edit-extra.jpg") } }
    fun add(bytes: ByteArray?, fromCamera: Boolean = false) {
        scope.launch {
            val jpeg = bytes?.let { Collector.downsized(it) } ?: return@launch
            val month = Collector.month(Collector.takenIn(bytes) ?: if (fromCamera) java.util.Date() else null)
            mine.addExtra(sighting.id, jpeg, month)
        }
    }
    val room = (MyTrees.MAX_EXTRAS - live.extras.size).coerceAtLeast(1)
    val library = rememberGalleryPick(maxOf(2, room)) { uris ->
        for (u in uris.take(room)) add(runCatching { context.contentResolver.openInputStream(u)?.use { it.readBytes() } }.getOrNull())
    }
    // The camera inside the app (InAppCamera.kt, 2026-12-02): the edits on this
    // sheet live in memory until Save, and the system camera could cost them.
    val camera = rememberInAppCamera(onChooseInstead = { library() }) { ok ->
        if (!ok) return@rememberInAppCamera
        val raw = runCatching { shot.readBytes() }.getOrNull()
        shot.delete()
        raw?.let { r -> CoroutineScope(Dispatchers.IO).launch { app.ancienttrees.account.CameraRoll.keep(context, r) } }
        add(raw, fromCamera = true)
    }

    AppSheet(
        onDismissRequest = { cancel() },
        containerColor = brand.ground,
        dragHandle = null,
        floating = false,
        modifier = Modifier.statusBarsPadding(),
    ) {
        TreeForm(
            title = stringResource(R.string.et_title), save = stringResource(R.string.ot_save), saving = sending,
            onCancel = { cancel() }, onSave = { send() }, cancelTag = "edit-tree-cancel", saveTag = "edit-tree-save",
            photoCount = 1 + live.extras.size,
            caption = { n ->
                if (n == 0) Calendar.getInstance().apply { timeInMillis = live.date }.let { "${monthShort(it.get(Calendar.MONTH) + 1)} ${it.get(Calendar.YEAR)}" }
                else live.extraMonths.getOrNull(n - 1)?.let { monthShort(it) } ?: " "
            },
            photo = { n, m -> OwnPhoto(if (n == 0) live else live.copy(photo = live.extras[n - 1], demo = null), mine, m, maxSide = 300) {} },
            onPhoto = { n -> viewing = n - 1 },
            room = live.extras.size < MyTrees.MAX_EXTRAS,
            onCamera = { runCatching { camera.launch(shot) } }, onLibrary = { library() },
            lat = lat, lng = lng, place = remember(lat, lng, catalogue) { minePlace(catalogue, lat, lng)?.first }, onPin = { placing = true },
            name = name, onName = { name = it }, namePrompt = stringResource(R.string.et_name_prompt),
            species = species, onSpecies = { choosingSpecies = true },
            age = age, onAge = { age = it }, girth = girth, onGirth = { girth = it }, note = note, onNote = { note = it },
            cursor = { f -> Modifier.at(f) },
            description = {
                if (published != null && account != null && published.story.isNotEmpty()) {
                    FormField(story, { story = it }, stringResource(R.string.et_description), Modifier.fillMaxWidth().testTag("edit-tree-description"),
                        singleLine = false, minLines = 4)
                }
            },
            failed = failed,
            foot = {
                if (onMerge != null) Box(
                    Modifier.fillMaxWidth().heightIn(min = 50.dp).clickable(role = Role.Button) { merging = true }.testTag("edit-tree-merge"),
                    contentAlignment = Alignment.Center,
                ) { Text(stringResource(R.string.ot_merge), fontSize = 17.sp, color = brand.ink) }
                // REMOVE, last and marked (Polarsteps' Delete step, iNaturalist's Delete).
                Box(
                    Modifier.fillMaxWidth().heightIn(min = 50.dp).clickable(role = Role.Button) { removing = true }.testTag("edit-tree-remove"),
                    contentAlignment = Alignment.Center,
                ) { Text(stringResource(R.string.et_remove), fontSize = 17.sp, color = brand.dangerText) }
            },
        )
    }

    if (choosingSpecies) {
        SpeciesChooser(
            catalogue = catalogue,
            nearby = remember(lat, lng) {
                catalogue.trees.filter { Geo.km(lat, lng, it.lat, it.lng) < 3 && it.commonName.isNotEmpty() }.map { it.commonName }.distinct()
            },
            current = species.substringBefore("(").trim(),
            onPick = { picked ->
                val latin = if ('(' in picked) null else catalogue.scientificName(picked)
                species = if (latin != null) "$picked ($latin)" else picked
            },
            onClose = { choosingSpecies = false },
        )
    }
    if (placing) {
        val start = PinStart.opening(lat, lng, false, PinStart.codes(), catalogue)
        val pinTree = remember(lat, lng) { live.copy(lat = lat, lng = lng).asTree() }
        PlacePinWindow(onDismiss = { placing = false }) {
        PlacePin(
            tree = pinTree,
            account = null,
            signedIn = true,
            onNeedsSignIn = { },
            onDismiss = { placing = false },
            spanMetres = if (start.metres == PinStart.STREET_METRES) 300.0 else start.metres,
            startAt = app.ancienttrees.feed.Here(start.lat, start.lng),
            onPlaced = { la, ln ->
                placing = false
                lat = la
                lng = ln
            },
        )
        }
    }
    viewing?.let { which ->
        EditPhotoSheet(live, mine, extra = which.takeIf { it >= 0 }, onClose = { viewing = null })
    }
    if (discarding) {
        BrandSheet(
            title = stringResource(R.string.et_discard_title),
            onDismiss = { discarding = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.et_discard), SheetKind.DESTRUCTIVE) { discarding = false; onClose() },
                SheetButton(stringResource(R.string.et_keep_editing), SheetKind.SECONDARY) { discarding = false },
            ),
        )
    }
    if (merging) MergeChooser(
        catalogue = catalogue, lat = sighting.lat, lng = sighting.lng,
        onMerge = { t -> onClose(); onMerge?.invoke(t) }, onClose = { merging = false },
    )
    if (removing) {
        BrandSheet(
            title = stringResource(R.string.ot_remove_title, OwnSighting.oneLine(sighting.name)),
            message = stringResource(R.string.ot_remove_body),
            onDismiss = { removing = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.ot_remove), SheetKind.DESTRUCTIVE) {
                    removing = false
                    onClose()
                    onRemove()
                },
                SheetButton(stringResource(R.string.ot_keep), SheetKind.SECONDARY) { removing = false },
            ),
        )
    }
}

/**
 * EVERYTHING ABOUT A TREE YOU HAVE, ON ONE SCREEN: Edit tree and Add new tree are this
 * same form (EditTree.swift; Hidde, 2026-12-30: "cant we just use that one twice so we
 * keep it consistent"), as Contacts uses one screen for a new contact and an old one.
 */
@Composable
fun TreeForm(
    title: String, save: String, saving: Boolean,
    onCancel: () -> Unit, onSave: () -> Unit, cancelTag: String, saveTag: String,
    /** The photograph it began with first, then the further ones. */
    photoCount: Int, caption: (Int) -> String, photo: @Composable (Int, Modifier) -> Unit, onPhoto: ((Int) -> Unit)?,
    room: Boolean, onCamera: () -> Unit, onLibrary: () -> Unit,
    lat: Double, lng: Double, place: String?, onPin: () -> Unit,
    name: String, onName: (String) -> Unit, namePrompt: String,
    species: String, onSpecies: () -> Unit,
    age: String, onAge: (String) -> Unit, girth: String, onGirth: (String) -> Unit, note: String, onNote: (String) -> Unit,
    /** They could not say which of ours it is: no name to give, and the words only reach us. */
    unsure: Boolean = false,
    cursor: (EditableField) -> Modifier = { Modifier },
    top: (@Composable () -> Unit)? = null,
    description: @Composable () -> Unit = {},
    failed: Boolean = false,
    foot: (@Composable () -> Unit)? = null,
) {
    val brand = Brand.colors
    var addMenu by remember { mutableStateOf(false) }
    Column(Modifier.fillMaxWidth().fillMaxHeight().imePadding().testTag("edit-tree")) {
        SheetNavBar(
            full = true, leading = stringResource(R.string.cancel) to onCancel, title = title,
            trailing = save to onSave, trailingEnabled = !saving, leadingTag = cancelTag, trailingTag = saveTag,
        )
        Column(
            Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp).padding(top = 20.dp, bottom = 40.dp).navigationBarsPadding(),
            verticalArrangement = Arrangement.spacedBy(26.dp),
        ) {
            top?.invoke()
            // PHOTOS: yours first, then the plus.
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Heading(stringResource(R.string.et_photos))
                Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    for (n in 0 until photoCount) {
                        Tile(caption(n), (if (onPhoto != null) Modifier.clickable(role = Role.Button) { onPhoto(n) } else Modifier).testTag("edit-tree-photo-$n")) {
                            photo(n, Modifier.size(92.dp).clip(RoundedCornerShape(14.dp)))
                        }
                    }
                    if (room) Box {
                        Tile(stringResource(R.string.et_add), Modifier.clickable(role = Role.Button) { addMenu = true }.testTag("edit-tree-add-photo")) {
                            Box(
                                Modifier.size(92.dp).border(1.5.dp, brand.hairline, RoundedCornerShape(14.dp)),
                                contentAlignment = Alignment.Center,
                            ) { Icon(Sym.Add, null, tint = brand.moss, modifier = Modifier.size(30.dp)) }
                        }
                        DropdownMenu(expanded = addMenu, onDismissRequest = { addMenu = false }, containerColor = brand.surface) {
                            DropdownMenuItem(
                                text = { MenuText(stringResource(R.string.collect_camera), brand.ink) },
                                leadingIcon = { Icon(Sym.PhotoCamera, null, tint = brand.ink) },
                                onClick = { addMenu = false; onCamera() },
                            )
                            DropdownMenuItem(
                                text = { MenuText(stringResource(R.string.cf_choose), brand.ink) },
                                leadingIcon = { Icon(Sym.PhotoLibrary, null, tint = brand.ink) },
                                onClick = { addMenu = false; onLibrary() },
                            )
                        }
                    }
                }
            }
            // WHERE IT STANDS
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Heading(stringResource(R.string.et_where))
                MapInset(lat, lng, side = null, height = 150.dp, modifier = Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp)))
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(place ?: stringResource(R.string.et_your_pin), fontSize = 15.sp, color = brand.ink, modifier = Modifier.weight(1f))
                    Row(
                        Modifier.heightIn(min = 44.dp).clickable(role = Role.Button, onClick = onPin).testTag("edit-tree-move-pin"),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(4.dp),
                    ) {
                        Icon(Sym.PinDrop, null, tint = brand.moss, modifier = Modifier.size(18.dp))
                        Text(stringResource(R.string.ot_move_pin), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
                    }
                }
            }
            // ABOUT THE TREE
            Column(verticalArrangement = Arrangement.spacedBy(14.dp)) {
                Heading(stringResource(R.string.et_about))
                if (!unsure) FormField(name, onName, stringResource(R.string.et_name), Modifier.fillMaxWidth().testTag("edit-tree-name"), placeholder = namePrompt)
                FormField(
                    if (species.isEmpty()) stringResource(R.string.et_not_sure) else SpeciesShown.name(species.substringBefore("(").trim()),
                    {}, stringResource(R.string.et_species), Modifier.fillMaxWidth().testTag("edit-tree-species"),
                    trailingIcon = Sym.ChevronRight, onClick = onSpecies,
                )
                FormField(age, onAge, stringResource(R.string.et_age), Modifier.fillMaxWidth().then(cursor(EditableField.AGE)).testTag("edit-tree-age"),
                    placeholder = stringResource(R.string.et_age_prompt))
                FormField(girth, onGirth, stringResource(R.string.et_girth), Modifier.fillMaxWidth().then(cursor(EditableField.GIRTH)).testTag("edit-tree-girth"),
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
                    placeholder = stringResource(R.string.et_girth_prompt))
                description()
                FormField(note, onNote, stringResource(if (unsure) R.string.cf_tells_apart else R.string.et_special),
                    Modifier.fillMaxWidth().then(cursor(EditableField.STORY)).testTag("edit-tree-note"),
                    singleLine = false, minLines = 4, placeholder = stringResource(R.string.et_special_prompt))
                if (!unsure) Text(stringResource(R.string.et_hint), fontSize = 13.sp, color = brand.inkSoft, modifier = Modifier.padding(horizontal = 2.dp))
                if (failed) Text(stringResource(R.string.et_failed), fontSize = 13.sp, color = brand.dangerText)
            }
            foot?.invoke()
        }
    }
}

@Composable
private fun Heading(text: String) {
    Text(text, fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 20.sp, color = Brand.colors.ink)
}

@Composable
private fun Tile(caption: String, modifier: Modifier = Modifier, content: @Composable () -> Unit) {
    Column(modifier, horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(4.dp)) {
        content()
        Text(caption, fontSize = 12.sp, color = Brand.colors.inkSoft)
    }
}

/**
 * EditPhotoSheet (EditTree.swift): one photograph large, the month it was taken (its
 * season on the tree's page), and Delete for a further photograph; the lead photograph
 * is the tree, so it has no Delete.
 */
@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
private fun EditPhotoSheet(s: OwnSighting, mine: MyTrees, extra: Int?, onClose: () -> Unit) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    val current = if (extra == null) Calendar.getInstance().apply { timeInMillis = s.date }.get(Calendar.MONTH) + 1
        else s.extraMonths.getOrNull(extra)
    var menu by remember { mutableStateOf(false) }
    var deleting by remember { mutableStateOf(false) }
    AppSheet(onDismissRequest = onClose, containerColor = brand.ground) {
        Column(Modifier.fillMaxWidth().padding(horizontal = 20.dp).padding(bottom = 24.dp).navigationBarsPadding(), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            val shown = if (extra == null) s else s.copy(photo = s.extras.getOrNull(extra), demo = null)
            OwnPhoto(shown, mine, Modifier.fillMaxWidth().height(300.dp).clip(RoundedCornerShape(16.dp)), maxSide = 1200) {}
            Box {
                FormField(
                    current?.let { java.text.DateFormatSymbols(Locale.UK).months[it - 1] }.orEmpty(),
                    {}, stringResource(R.string.et_taken_in), Modifier.fillMaxWidth().testTag("edit-photo-month"),
                    trailingIcon = Sym.KeyboardArrowDown, onClick = { menu = true },
                )
                DropdownMenu(expanded = menu, onDismissRequest = { menu = false }, containerColor = brand.surface) {
                    for (m in 1..12) DropdownMenuItem(
                        text = { MenuText(java.text.DateFormatSymbols(Locale.UK).months[m - 1], brand.ink) },
                        onClick = {
                            menu = false
                            if (m != current) scope.launch { mine.setMonth(s.id, extra, m) }
                        },
                    )
                }
            }
            if (extra != null) {
                Box(
                    Modifier.fillMaxWidth().heightIn(min = 44.dp).clickable(role = Role.Button) { deleting = true }.testTag("edit-photo-delete"),
                    contentAlignment = Alignment.CenterStart,
                ) { Text(stringResource(R.string.et_delete_photo), fontSize = 17.sp, color = brand.dangerText) }
            }
            Spacer(Modifier.height(4.dp))
        }
    }
    if (deleting && extra != null) {
        BrandSheet(
            title = stringResource(R.string.photo_delete_title),
            message = stringResource(R.string.photo_delete_message),
            onDismiss = { deleting = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.et_delete_photo), SheetKind.DESTRUCTIVE) {
                    deleting = false
                    CoroutineScope(Dispatchers.Main).launch { mine.removeExtra(s.id, extra) }
                    onClose()
                },
                SheetButton(stringResource(R.string.cancel), SheetKind.SECONDARY) { deleting = false },
            ),
        )
    }
}

/**
 * SuggestEdit (EditTree.swift): on one of our trees, the same screen as Edit tree with
 * Send, the place and the facts only, filled with what the tree has now. Send is one
 * tree_reports row, reason "suggested edit", a line per changed field (SPEC.md).
 */
fun suggestLines(tree: app.ancienttrees.feed.Tree, name: String, species: String, age: String,
                 girth: String, height: String, lat: Double, lng: Double, story: String? = null): List<String> {
    val out = mutableListOf<String>()
    val n = OwnSighting.oneLine(name)
    if (n != tree.name && n.isNotEmpty()) out += "name: ${tree.name} -> $n"
    if (species.trim() != tree.species.trim()) out += "species: ${show(tree.species)} -> ${show(species)}"
    out += measureLines(tree, age, girth, height)
    if (kotlin.math.abs(lat - tree.lat) > 0.000001 || kotlin.math.abs(lng - tree.lng) > 0.000001) {
        out += String.format(Locale.US, "pin: %.5f,%.5f -> %.5f,%.5f", tree.lat, tree.lng, lat, lng)
    }
    story?.let { changedStory(tree.story, it) }?.let { out += storyLine(it) }
    return out
}

private fun show(s: String?) = s?.trim().orEmpty().ifEmpty { "(none)" }

/** "25", "25,5" and "25 m" are one tree; null for anything else, sent as written (SuggestEdit.heightM). */
fun heightM(text: String): Double? {
    val t = text.lowercase().replace(",", ".").trim()
    if (!Regex("[0-9]+([.][0-9]+)? *m?").matches(t)) return null
    val n = Math.round(t.filter { it in "0123456789." }.toDouble() * 10) / 10.0
    return n.takeIf { it in 0.5..130.0 }
}

/** SuggestEdit.measureLines: age, girth (centimetres) and height (metres) that changed. Shared with the Add sheet. */
fun measureLines(tree: app.ancienttrees.feed.Tree, age: String, girth: String, height: String): List<String> {
    val out = mutableListOf<String>()
    if (age.trim() != tree.age.orEmpty().trim()) out += "age: ${show(tree.age)} -> ${show(age)}"
    if (girth.trim() != tree.girthCm?.let { metres(it) }.orEmpty()) {
        out += "girth_cm: ${tree.girthCm?.toString() ?: "(none)"} -> ${girthCm(girth)?.toString() ?: show(girth)}"
    }
    val was = tree.heightCm?.let { metres(it) }
    if (height.trim() != was.orEmpty()) {
        out += "height_m: ${was ?: "(none)"} -> ${heightM(height)?.let { metres(Math.round(it * 100).toInt()) } ?: show(height)}"
    }
    return out
}

/** The page's text as it was changed, or null when it was left alone or emptied (SuggestEdit.changedStory). */
fun changedStory(old: String, new: String): String? = new.trim().takeIf { it.isNotEmpty() && it != old.trim() }?.take(3000)

/** The whole new text, last and under its own line (SPEC.md). */
fun storyLine(text: String): String = "description:\n$text"

/** One suggested edit in your reports (tree_reports, RLS: your own row). */
suspend fun postSuggestion(tree: app.ancienttrees.feed.Tree, lines: List<String>, pin: Pair<Double, Double>?,
                           account: app.ancienttrees.account.Account): Boolean {
    val s = account.fresh() ?: return false
    val body = org.json.JSONObject()
        .put("tree_id", tree.id).put("tree", "${tree.id} (${tree.name})")
        .put("reason", "suggested edit").put("detail", lines.joinToString("\n"))
        .put("city", tree.city).put("page", "app:suggest-edit")
    if (pin != null) body.put("lat", pin.first).put("lng", pin.second)
    return app.ancienttrees.account.Supa.send(
        "/rest/v1/tree_reports", token = s.accessToken, body = body.toString(), prefer = "return=minimal",
    ).ok
}

@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
fun SuggestEdit(
    tree: app.ancienttrees.feed.Tree,
    account: app.ancienttrees.account.Account,
    catalogue: Catalogue?,
    onClose: () -> Unit,
    onSent: () -> Unit,
) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    val girthText = tree.girthCm?.let { metres(it) }.orEmpty()
    var name by remember { mutableStateOf(tree.name) }
    var species by remember { mutableStateOf(tree.species) }
    var age by remember { mutableStateOf(tree.age.orEmpty()) }
    var girth by remember { mutableStateOf(girthText) }
    var height by remember { mutableStateOf(tree.heightCm?.let { metres(it) }.orEmpty()) }
    var story by remember { mutableStateOf(tree.story) }
    var lat by remember { mutableStateOf(tree.lat) }
    var lng by remember { mutableStateOf(tree.lng) }
    var choosingSpecies by remember { mutableStateOf(false) }
    var placing by remember { mutableStateOf(false) }
    var discarding by remember { mutableStateOf(false) }
    var sending by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    val changes = suggestLines(tree, name, species, age, girth, height, lat, lng, story)

    fun cancel() { if (changes.isEmpty()) onClose() else discarding = true }
    fun send() {
        if (changes.isEmpty()) { onClose(); return }
        if (sending) return
        sending = true
        failed = false
        scope.launch {
            val moved = kotlin.math.abs(lat - tree.lat) > 0.000001 || kotlin.math.abs(lng - tree.lng) > 0.000001
            val ok = postSuggestion(tree, changes, if (moved) lat to lng else null, account)
            sending = false
            if (ok) { onClose(); onSent() } else failed = true
        }
    }

    AppSheet(onDismissRequest = { cancel() }, containerColor = brand.ground, dragHandle = null, floating = false, modifier = Modifier.statusBarsPadding()) {
        Column(Modifier.fillMaxWidth().fillMaxHeight().imePadding().testTag("suggest-edit")) {
            SheetNavBar(
                full = true,
                leading = stringResource(R.string.cancel) to { cancel() },
                title = stringResource(R.string.et_suggest),
                trailing = stringResource(R.string.et_send) to { send() },
                trailingEnabled = !sending,
                leadingTag = "suggest-cancel",
                trailingTag = "suggest-send",
            )
            Column(
                Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp).padding(top = 20.dp, bottom = 40.dp).navigationBarsPadding(),
                verticalArrangement = Arrangement.spacedBy(26.dp),
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Heading(stringResource(R.string.et_where))
                    MapInset(lat, lng, side = null, height = 150.dp, modifier = Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp)))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text(tree.shownCity, fontSize = 15.sp, color = brand.ink, modifier = Modifier.weight(1f))
                        Row(
                            Modifier.heightIn(min = 44.dp).clickable(role = Role.Button) { placing = true }.testTag("suggest-move-pin"),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(4.dp),
                        ) {
                            Icon(Sym.PinDrop, null, tint = brand.moss, modifier = Modifier.size(18.dp))
                            Text(stringResource(R.string.ot_move_pin), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
                        }
                    }
                }
                Column(verticalArrangement = Arrangement.spacedBy(14.dp)) {
                    Heading(stringResource(R.string.et_about))
                    FormField(name, { name = it }, stringResource(R.string.et_name), Modifier.fillMaxWidth().testTag("suggest-name"),
                        placeholder = stringResource(R.string.et_ours_name_prompt))
                    FormField(
                        if (species.isEmpty()) stringResource(R.string.et_not_sure) else SpeciesShown.name(species.substringBefore("(").trim()),
                        {}, stringResource(R.string.et_species), Modifier.fillMaxWidth().testTag("suggest-species"),
                        trailingIcon = Sym.ChevronRight, onClick = { if (catalogue != null) choosingSpecies = true },
                    )
                    FormField(age, { age = it }, stringResource(R.string.et_age), Modifier.fillMaxWidth().testTag("suggest-age"),
                        placeholder = stringResource(R.string.et_age_prompt))
                    FormField(girth, { girth = it }, stringResource(R.string.et_girth), Modifier.fillMaxWidth().testTag("suggest-girth"),
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
                        placeholder = stringResource(R.string.et_girth_prompt))
                    FormField(height, { height = it }, stringResource(R.string.height), Modifier.fillMaxWidth().testTag("suggest-height"),
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
                        placeholder = stringResource(R.string.et_height_prompt))
                    if (tree.story.isNotEmpty()) {
                        FormField(story, { story = it }, stringResource(R.string.et_description), Modifier.fillMaxWidth().testTag("suggest-description"),
                            singleLine = false, minLines = 4)
                    }
                    if (failed) Text(stringResource(R.string.et_failed), fontSize = 13.sp, color = brand.dangerText)
                }
            }
        }
    }
    if (choosingSpecies && catalogue != null) {
        SpeciesChooser(
            catalogue = catalogue,
            nearby = remember(lat, lng) {
                catalogue.trees.filter { Geo.km(lat, lng, it.lat, it.lng) < 3 && it.commonName.isNotEmpty() }.map { it.commonName }.distinct()
            },
            current = species.substringBefore("(").trim(),
            onPick = { picked ->
                val latin = if ('(' in picked) null else catalogue.scientificName(picked)
                species = if (latin != null) "$picked ($latin)" else picked
            },
            onClose = { choosingSpecies = false },
        )
    }
    if (placing) {
        PlacePinWindow(onDismiss = { placing = false }) {
        PlacePin(
            tree = tree,
            account = null,
            signedIn = true,
            onNeedsSignIn = { },
            onDismiss = { placing = false },
            spanMetres = 300.0,
            startAt = app.ancienttrees.feed.Here(lat, lng),
            onPlaced = { la, ln ->
                placing = false
                lat = la
                lng = ln
            },
        )
        }
    }
    if (discarding) {
        BrandSheet(
            title = stringResource(R.string.et_discard_title),
            onDismiss = { discarding = false },
            buttons = listOf(
                SheetButton(stringResource(R.string.et_discard), SheetKind.DESTRUCTIVE) { discarding = false; onClose() },
                SheetButton(stringResource(R.string.et_keep_editing), SheetKind.SECONDARY) { discarding = false },
            ),
        )
    }
}

/**
 * AddFacts (EditTree.swift): age, girth and height, always all three with ours filled in,
 * the small door to Suggest an edit and sent as the same row.
 */
@Composable
fun AddFacts(tree: app.ancienttrees.feed.Tree, account: app.ancienttrees.account.Account, onClose: () -> Unit, onSent: () -> Unit) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    var age by remember { mutableStateOf(tree.age.orEmpty()) }
    var girth by remember { mutableStateOf(tree.girthCm?.let { metres(it) }.orEmpty()) }
    var height by remember { mutableStateOf(tree.heightCm?.let { metres(it) }.orEmpty()) }
    var sending by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    // What to do once the sheet has slid away (its Send stays until the server has it).
    var leave by remember { mutableStateOf<(() -> Unit)?>(null) }
    BrandSheet(
        title = factList(listOf(stringResource(R.string.age), stringResource(R.string.girth), stringResource(R.string.height))),
        message = stringResource(R.string.facts_hint),
        onDismiss = onClose,
        buttons = listOf(
            // The sheet stays until the server has it: a failed send keeps what you typed.
            SheetButton(stringResource(R.string.et_send), SheetKind.PRIMARY, tag = "facts-send", stays = true) {
                val lines = measureLines(tree, age, girth, height)
                if (lines.isEmpty()) leave = onClose
                else if (!sending) {
                    sending = true
                    failed = false
                    scope.launch {
                        val ok = postSuggestion(tree, lines, null, account)
                        sending = false
                        if (ok) leave = { onClose(); onSent() } else failed = true
                    }
                }
            },
        ),
    ) {
        val close = LocalSheetClose.current
        androidx.compose.runtime.LaunchedEffect(leave) { leave?.let { close(it) } }
        Column(Modifier.fillMaxWidth().padding(top = 18.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            FormField(age, { age = it }, stringResource(R.string.et_age), Modifier.fillMaxWidth().testTag("facts-age"),
                placeholder = stringResource(R.string.et_age_prompt))
            FormField(girth, { girth = it }, stringResource(R.string.et_girth), Modifier.fillMaxWidth().testTag("facts-girth"),
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), placeholder = stringResource(R.string.et_girth_prompt))
            FormField(height, { height = it }, stringResource(R.string.height), Modifier.fillMaxWidth().testTag("facts-height"),
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), placeholder = stringResource(R.string.et_height_prompt))
            if (failed) Text(stringResource(R.string.et_failed), fontSize = 13.sp, color = brand.dangerText)
        }
    }
}

/** "Age, girth and height" in the app's language (AddFacts.list, the website's factList). */
@Composable
fun factList(labels: List<String>): String {
    // The language the strings came out in: a phone in Swedish reads us in English.
    val lang = androidx.compose.ui.platform.LocalConfiguration.current.locales[0].language
        .takeIf { it in APP_LANGUAGES } ?: "en"
    val words = factWords(labels, lang)
    val locale = if (lang == "en") Locale.UK else Locale(lang)
    return android.icu.text.ListFormatter.getInstance(locale).format(words)
}

/** Only the first keeps its capital, except in German. */
fun factWords(labels: List<String>, lang: String): List<String> =
    labels.mapIndexed { i, l -> if (i > 0 && lang != "de") l.lowercase(Locale(lang)) else l }

/** Whether this account has a Suggest an edit on this tree the reader judge has not closed. */
suspend fun openSuggestion(treeId: String, token: String): Boolean = runCatching {
    app.ancienttrees.account.Supa.rows(
        "/rest/v1/tree_reports?select=id&reason=eq.suggested%20edit&outcome=is.null&tree_id=eq.${java.net.URLEncoder.encode(treeId, "UTF-8")}&limit=1",
        token,
    ).isNotEmpty()
}.getOrDefault(false)
