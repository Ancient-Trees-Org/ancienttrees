// ONE SHEET FOR EVERY QUESTION, ported from ios Kit/BrandSheet.swift (CLAUDE.md,
// "One sheet for every overlay"): an icon tile, the title in the brand face at 26
// centred, one line under it, then capsule buttons 12 apart and a footnote. The
// sheet itself is Android's modal bottom sheet, docked, with no X (Hidde,
// 2026-11-17; CONVENTIONS.md "A bottom sheet on Android"): Material's sheets
// close by a swipe down, the system back or a tap on the scrim; the iPhone keeps
// its grey close circle top right.

package app.ancienttrees.ui

import androidx.compose.ui.platform.testTag
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.combinedClickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.ime
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
import androidx.compose.ui.layout.layout
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R

/** SheetButton.Kind: what a button in a sheet looks like. */
enum class SheetKind { PRIMARY, SECONDARY, DESTRUCTIVE, DESTRUCTIVE_QUIET, QUIET, ON_TINT }

class SheetHead(val picture: @Composable () -> Unit, val action: () -> Unit)

data class SheetButton(
    val label: String,
    val kind: SheetKind = SheetKind.SECONDARY,
    val icon: ImageVector? = null,
    /** The iPhone's accessibility identifier, for the walks (FlowWalk.swift taps by it). */
    val tag: String? = null,
    /** SwiftUI's .disabled: dimmed and deaf, e.g. Add note with nothing typed. */
    val enabled: Boolean = true,
    /** The sheet stays open under it: a Send that may fail (AddFacts). */
    val stays: Boolean = false,
    val action: () -> Unit,
)

/** SheetButtonStyle: a capsule the width of the sheet, 48 high (44 for the quiet two). */
@Composable
fun SheetButtonView(
    b: SheetButton,
    modifier: Modifier = Modifier,
    /** A second way in on a long press (CollectIntro.swift:136, iNaturalist's camera button). */
    onLongPress: (() -> Unit)? = null,
) {
    val brand = Brand.colors
    val quiet = b.kind == SheetKind.QUIET || b.kind == SheetKind.DESTRUCTIVE_QUIET
    val fg = when (b.kind) {
        SheetKind.PRIMARY -> brand.onMoss
        SheetKind.SECONDARY -> brand.ink
        SheetKind.ON_TINT -> brand.moss
        SheetKind.DESTRUCTIVE -> Color.White
        SheetKind.DESTRUCTIVE_QUIET -> brand.dangerText
        SheetKind.QUIET -> brand.inkSoft
    }
    val bg = when (b.kind) {
        SheetKind.PRIMARY -> brand.moss
        SheetKind.SECONDARY -> brand.creamDark
        // The light button inside a green box, where grey goes muddy (Leaderboards).
        SheetKind.ON_TINT -> brand.surface
        SheetKind.DESTRUCTIVE -> brand.danger
        else -> Color.Transparent
    }
    Row(
        horizontalArrangement = Arrangement.Center,
        verticalAlignment = Alignment.CenterVertically,
        modifier = modifier
            .fillMaxWidth()
            // At least: two lines at the largest text ("Sag mir, wenn es da ist") were cut (2026-12-22).
            .heightIn(min = if (quiet) 44.dp else 48.dp)
            // The ripple stays inside the capsule (Airbnb's line, 2026-11-10).
            .clip(RoundedCornerShape(50))
            .graphicsLayer { alpha = if (b.enabled) 1f else 0.4f }
            .then(
                if (onLongPress != null) Modifier.combinedClickable(enabled = b.enabled, role = Role.Button, onLongClick = onLongPress, onClick = b.action)
                else Modifier.clickable(enabled = b.enabled, role = Role.Button, onClick = b.action),
            )
            .background(bg, RoundedCornerShape(50))
            .then(if (b.tag != null) Modifier.testTag(b.tag) else Modifier),
    ) {
        b.icon?.let {
            // The label's symbol takes the button's 16 (quiet 15) semibold (BrandSheet.swift:62).
            Icon(Sym.semibold(it), null, tint = fg, modifier = Modifier.size(if (quiet) 20.dp else 21.dp))
            Spacer(Modifier.width(8.dp))
        }
        Text(b.label, color = fg, fontSize = if (quiet) 15.sp else 16.sp, fontWeight = FontWeight.SemiBold,
            textAlign = androidx.compose.ui.text.style.TextAlign.Center, modifier = Modifier.weight(1f, fill = false).padding(horizontal = 12.dp))
    }
}

/** SheetIconTile: the glyph on the moss tint, 56 square, radius 14. */
@Composable
fun SheetIconTile(icon: ImageVector, tint: Color? = null, ground: Color? = null) {
    val brand = Brand.colors
    Box(
        Modifier.size(56.dp).background(ground ?: brand.mossTint, RoundedCornerShape(14.dp)),
        contentAlignment = Alignment.Center,
    ) {
        // .font(.system(size: 24, weight: .semibold)): the twin at weight 600, 24 pt as 32 dp.
        Icon(Sym.semibold(icon), null, tint = tint ?: brand.moss, modifier = Modifier.size(32.dp))
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun BrandSheet(
    title: String,
    onDismiss: () -> Unit,
    buttons: List<SheetButton>,
    icon: ImageVector? = null,
    message: String? = null,
    footnote: String? = null,
    /** BrandSheet.swift `points`: what a choice shows, one checked line each. */
    points: List<String> = emptyList(),
    /** BrandSheet.swift `tint: .gold`, the early-adopter sheet's tile. */
    iconTint: Color? = null,
    iconGround: Color? = null,
    /** BrandSheet.swift `head`: a round picture over a title that opens a page. */
    head: SheetHead? = null,
    extra: @Composable ColumnScope.() -> Unit = {},
) {
    val brand = Brand.colors
    AppSheet(
        // Fitted, and a drag up grows it to the full height (BrandSheet.swift:193, SignIn.swift:148).
        grows = true,
        onDismissRequest = onDismiss,
        containerColor = brand.ground,
        // Its way out is the swipe, the back and the scrim; the walks find it by this.
        modifier = Modifier.testTag("brand-sheet"),
    ) {
        // A button slides the sheet down first, then acts (Sheet.kt, the iPhone's dismiss()).
        val close = LocalSheetClose.current
        // BrandSheet.swift starts its content 36 below the sheet's top, the handle
        // drawn inside that room; AppSheet's handle keeps 48 (Sheet.kt) and the
        // column its 12, so this sheet comes 24 up (the title sat 24 lower).
        Box(
            Modifier.layout { m, c ->
                val p = m.measure(c)
                val t = 24.dp.roundToPx()
                layout(p.width, (p.height - t).coerceAtLeast(0)) { p.place(0, -t) }
            },
        ) {
            val scroll = rememberScrollState()
            Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                modifier = Modifier
                    .fillMaxWidth()
                    .verticalScroll(scroll)
                    .padding(horizontal = 24.dp)
                    // BrandSheet.swift: the last button 28 above the sheet's foot. The
                    // docked sheet keeps the navigation bar clear under that (Sheet.kt).
                    .padding(top = 12.dp, bottom = 28.dp),
            ) {
                icon?.let {
                    SheetIconTile(it, iconTint, iconGround)
                    Spacer(Modifier.height(16.dp))
                }
                val headline: @Composable (Modifier) -> Unit = { m ->
                    Text(
                        title,
                        fontFamily = BrandFace,
                        fontWeight = FontWeight.Bold,
                        fontSize = 26.sp,
                        lineHeight = 31.sp,
                        color = brand.ink,
                        textAlign = TextAlign.Center,
                        style = headlineStyle(),
                        modifier = m.semantics { heading() },
                    )
                }
                if (head == null) headline(Modifier.padding(horizontal = 18.dp)) else Column(
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(10.dp),
                    modifier = Modifier.clickable(role = Role.Button) { close(head.action) }.testTag("sheet-head"),
                ) {
                    Box(Modifier.size(84.dp)) { head.picture() }
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(6.dp),
                        modifier = Modifier.padding(horizontal = 18.dp),
                    ) {
                        headline(Modifier.weight(1f, fill = false))
                        Icon(Sym.ChevronRight, null, tint = brand.inkSoft.copy(alpha = 0.6f), modifier = Modifier.size(20.dp))
                    }
                }
                message?.let {
                    Text(
                        it,
                        fontSize = 15.sp,
                        color = brand.inkSoft,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(top = 8.dp),
                    )
                }
                if (points.isNotEmpty()) SheetPoints(points)
                extra()
                Column(
                    verticalArrangement = Arrangement.spacedBy(12.dp),
                    modifier = Modifier.fillMaxWidth().padding(top = 22.dp),
                ) {
                    for (b in buttons) SheetButtonView(if (b.stays) b else b.copy(action = { close(b.action) }))
                }
                footnote?.let {
                    Text(
                        it,
                        fontSize = 13.sp,
                        color = brand.inkSoft,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(top = 14.dp),
                    )
                }
            }
        }
    }
}

/**
 * SheetCloseButton: a 30 point grey circle with the cross, in a 48 point target.
 * On Android only where a sheet cannot simply be swiped away or is full height
 * (the collect steps); a docked short sheet carries none (Sheet.kt).
 */
@Composable
fun SheetCloseButton(onClick: () -> Unit, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    val label = stringResource(R.string.close)
    // Inside a sheet the cross slides it down first (Sheet.kt).
    val close = LocalSheetClose.current
    Box(
        contentAlignment = Alignment.Center,
        modifier = modifier
            .padding(end = 10.dp)
            .size(48.dp)
            .clip(CircleShape)
            .clickable(role = Role.Button) { close(onClick) }
            .semantics { contentDescription = label },
    ) {
        Box(Modifier.size(30.dp).background(brand.surfaceMuted, CircleShape), contentAlignment = Alignment.Center) {
            // xmark at 13 bold (SheetCloseButton).
            Icon(Sym.CloseBold, null, tint = brand.inkSoft, modifier = Modifier.size(17.dp))
        }
    }
}

/** BrandSheet.swift's points: a check in moss and the line, left-aligned under the message. */
@Composable
private fun SheetPoints(points: List<String>) {
    val brand = Brand.colors
    Column(
        verticalArrangement = Arrangement.spacedBy(10.dp),
        modifier = Modifier.fillMaxWidth().padding(top = 18.dp),
    ) {
        for (p in points) {
            Row(verticalAlignment = Alignment.Top) {
                Icon(Sym.Check, null, tint = brand.moss, modifier = Modifier.size(16.dp).padding(top = 2.dp))
                Spacer(Modifier.width(10.dp))
                Text(p, fontSize = 15.sp, color = brand.ink)
            }
        }
    }
}
