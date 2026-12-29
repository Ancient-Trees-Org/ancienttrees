// WHAT YOU CAN SAY ABOUT A TREE YOU ARE ADDING, each in its own shape. Ported from
// ios Screens/DraftFields.swift (Hidde, 2026-12-23, on six equal lines with "+ Add":
// "wel een heel oninspirerend lijstje ... het zijn allemaal andere waarden"): a choice
// is a field with an arrow, a short fact a small field, the story a box with room in
// it, a photograph a square with a plus. You type on the page itself; only the species
// list, the pin map and the camera open something. The words live in DraftTree until Save.

package app.ancienttrees.ui

import android.graphics.Bitmap
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.account.Collector

@Composable
fun DraftFields(
    /** The reader's own name for it; empty shows [madeUp] in its place. */
    typed: String, onTyped: (String) -> Unit, madeUp: String,
    unsure: Boolean,
    species: String, onSpecies: () -> Unit,
    age: String, onAge: (String) -> Unit,
    girth: String, onGirth: (String) -> Unit,
    story: String, onStory: (String) -> Unit,
    /** The photograph it began with, then the further ones. */
    photos: List<Bitmap>, room: Boolean,
    onPin: () -> Unit, onCamera: () -> Unit, onLibrary: () -> Unit,
) {
    val brand = Brand.colors
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        if (!unsure) {
            NameLine(typed, onTyped, madeUp, onPin)
            // The fields are not homework (DraftFields.swift; Hidde, 2026-12-29).
            Text(stringResource(R.string.ot_we_look), fontSize = 15.sp, color = brand.ink, modifier = Modifier.testTag("draft-we-look"))
        }
        FormField(
            species.ifEmpty { stringResource(R.string.et_not_sure) }, {}, stringResource(R.string.cf_species),
            Modifier.fillMaxWidth().testTag("draft-species"), trailingIcon = Sym.ChevronRight, onClick = onSpecies,
        )
        Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
            FormField(age, onAge, stringResource(R.string.cf_age), Modifier.weight(1f).testTag("draft-age"), placeholder = stringResource(R.string.et_age_prompt))
            FormField(
                girth, onGirth, stringResource(R.string.cf_girth), Modifier.weight(1f).testTag("draft-girth"),
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), placeholder = stringResource(R.string.cf_in_metres),
            )
        }
        FormField(
            story, onStory, stringResource(if (unsure) R.string.cf_tells_apart else R.string.et_special),
            Modifier.fillMaxWidth().testTag("draft-note"), singleLine = false, minLines = 3, placeholder = stringResource(R.string.et_special_prompt),
        )
        // Said where it is typed: the words go public with the name (Hidde, 2026-11-15).
        // Not on the unsure page, whose words only reach us.
        if (!unsure) Text(stringResource(R.string.ot_story_hint), fontSize = 13.sp, color = brand.inkSoft, modifier = Modifier.padding(horizontal = 2.dp))
        Photos(photos, room, onCamera, onLibrary)
    }
}

/** The name is typed where it stands: the made-up one is its placeholder. */
@Composable
private fun NameLine(typed: String, onTyped: (String) -> Unit, madeUp: String, onPin: () -> Unit) {
    val brand = Brand.colors
    val focus = remember { FocusRequester() }
    val keyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current
    val style = TextStyle(fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, lineHeight = 35.sp, color = brand.ink)
    val label = stringResource(R.string.et_name)
    Column {
        Row(verticalAlignment = Alignment.CenterVertically) {
            BasicTextField(
                value = typed, onValueChange = onTyped, textStyle = style, cursorBrush = SolidColor(brand.moss),
                modifier = Modifier.weight(1f).focusRequester(focus).semantics { contentDescription = label }.testTag("draft-name"),
                decorationBox = { inner -> Box { if (typed.isEmpty()) Text(madeUp, style = style); inner() } },
            )
            Box(
                Modifier.size(48.dp).clip(RoundedCornerShape(50)).clickable { focus.requestFocus(); keyboard?.show() }.clearAndSetSemantics { },
                contentAlignment = Alignment.Center,
            ) { Icon(Sym.EditSemibold, null, tint = brand.moss, modifier = Modifier.size(22.dp)) }
        }
        Row(
            Modifier.heightIn(min = 48.dp).clip(RoundedCornerShape(12.dp)).clickable(role = Role.Button, onClick = onPin).testTag("draft-pin"),
            verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp),
        ) {
            Icon(Sym.PinDrop, null, tint = brand.moss, modifier = Modifier.size(20.dp))
            Text(stringResource(R.string.ot_move_pin), fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = brand.moss)
        }
    }
}

@Composable
private fun Photos(photos: List<Bitmap>, room: Boolean, onCamera: () -> Unit, onLibrary: () -> Unit) {
    val brand = Brand.colors
    val shape = RoundedCornerShape(14.dp)
    var menu by remember { mutableStateOf<Int?>(null) }
    Column(Modifier.padding(top = 6.dp).testTag("more-photos"), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text(stringResource(R.string.et_photos), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 17.sp, color = brand.ink)
        Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
            for (i in 0 until maxOf(1 + Collector.MAX_EXTRAS, photos.size)) {
                val square = Modifier.weight(1f).aspectRatio(1f)
                if (i < photos.size) {
                    Image(photos[i].asImageBitmap(), null, contentScale = ContentScale.Crop,
                        modifier = square.clip(shape).testTag(if (i == 0) "draft-photo" else "draft-extra-photo"))
                } else if (!room) {
                    Spacer(square)
                } else Box(square) {
                    val add = stringResource(R.string.ot_add_photo)
                    Box(
                        Modifier.fillMaxSize().clip(shape).background(brand.surfaceMuted).clickable(role = Role.Button) { menu = i }
                            .semantics { contentDescription = add }.testTag(if (i == photos.size) "add-extra-photo" else "add-extra-photo-$i"),
                        contentAlignment = Alignment.Center,
                    ) { Icon(Sym.AddSemibold, null, tint = brand.moss, modifier = Modifier.size(28.dp)) }
                    DropdownMenu(expanded = menu == i, onDismissRequest = { menu = null }, containerColor = brand.surface) {
                        DropdownMenuItem(
                            text = { MenuText(stringResource(R.string.collect_camera), brand.ink) },
                            leadingIcon = { Icon(Sym.PhotoCamera, null, tint = brand.ink) },
                            onClick = { menu = null; onCamera() },
                        )
                        DropdownMenuItem(
                            text = { MenuText(stringResource(R.string.cf_choose), brand.ink) },
                            leadingIcon = { Icon(Sym.PhotoLibrary, null, tint = brand.ink) },
                            onClick = { menu = null; onLibrary() },
                        )
                    }
                }
            }
        }
    }
}
