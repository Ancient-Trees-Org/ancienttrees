// The bottom bar. On the iPhone (ios Screens/TabBar.swift) three places float in a
// grey capsule with the camera on its own disc beside it: Apple's iOS 26 tab bar.
//
// ANDROID TAKES ANDROID'S BAR (Hidde, 2026-11-17: "dat voelt als iOS specifiek",
// then "volg maar gewoon polarsteps en alltrails"). The tab bar is the platform's
// own control on both phones, so by Airbnb's line it takes each platform's form:
// docked to the bottom edge across the full width, 56 above the system bar, a word
// under every icon, the chosen place in the brand colour with a filled glyph and no
// pill behind it. Measured on his Galaxy S21 Ultra the same day: AllTrails and
// Polarsteps both draw exactly this, 56 high, white, five labelled items
// (CONVENTIONS.md "A tab bar on Android"). The places, glyphs, order and the camera
// stay the iPhone's; adding a tree is the last item with its word under it, because
// on a docked Android bar every item carries one.
//
// Glyphs are Material Symbols, the Android counterpart of SF Symbols. We never draw icons.

package app.ancienttrees.ui

import androidx.compose.foundation.layout.offset
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.foundation.background
import androidx.compose.ui.draw.shadow
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.requiredSize
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.windowInsetsBottomHeight
import androidx.compose.material3.Icon
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R

object TabBar {
    /** The bar's height above the system bar: AllTrails' and Polarsteps' 56 on Android. */
    val HEIGHT = 56.dp

    /**
     * How deep the bar stands over what lies behind it, above the safe area: lists
     * and sheets keep this much room at their foot.
     */
    val floatDepth: Dp
        @Composable get() = HEIGHT

    /** The collect deed's tag: not a tab, intercepted, as on the iPhone. */
    const val COLLECT = 3
}

/** [tab] is the tab it selects, not its place: the Feed came in third with tab 4 (2026-11-26, TabBar.Item.tag on the iPhone). */
private data class TabItem(val title: Int, val outline: ImageVector, val filled: ImageVector, val tab: Int, val tag: String)

private val ITEMS = listOf(
    TabItem(R.string.tab_map, Sym.Map, Sym.MapFill, 0, "tab-map"),
    TabItem(R.string.tab_discover, Sym.Search, Sym.Search, 1, "tab-discover"),
    // THE FEED (Hidde, 2026-11-26): two people, Polarsteps' Activity tab; person.2 on the iPhone, Material's group here.
    TabItem(R.string.tab_feed, Sym.Group, Sym.GroupFill, Feed.TAB, "tab-feed"),
    TabItem(R.string.tab_my_trees, Sym.Leaf, Sym.LeafFill, 2, "tab-my-trees"),
)

@Composable
fun TabBar(selected: Int, select: (Int) -> Unit, collect: () -> Unit, modifier: Modifier = Modifier) {
    val brand = Brand.colors
    // Polarsteps' soft line over the bar (measured on the Samsung: 4 px fading from
    // the page to white), so the list ends against the menu instead of running into it.
    Column(
        modifier
            .fillMaxWidth()
            .shadow(3.dp, androidx.compose.ui.graphics.RectangleShape, ambientColor = androidx.compose.ui.graphics.Color.Black.copy(alpha = 0.08f), spotColor = androidx.compose.ui.graphics.Color.Black.copy(alpha = 0.08f))
            .background(brand.ground),
    ) {
        Row(Modifier.fillMaxWidth().height(TabBar.HEIGHT), verticalAlignment = Alignment.CenterVertically) {
            ITEMS.forEach { item ->
                val i = item.tab
                val on = i == selected
                BarItem(
                    title = stringResource(item.title),
                    glyph = if (on) item.filled else item.outline,
                    on = on,
                    role = Role.Tab,
                    modifier = Modifier.semantics { this.selected = on }.testTag(item.tag),
                ) { select(i) }
            }
            // A TREE WITH A PLUS, "Add" (TabBar.swift TreePlus; Hidde, 2026-12-22), was the camera.
            BarItem(
                title = stringResource(R.string.tab_collect),
                glyph = null,
                on = false,
                role = Role.Button,
                modifier = Modifier.testTag("tab-collect"),
                onClick = collect,
            )
        }
        // ONE WHITE GROUND UNDER THE SYSTEM'S BUTTONS, as Polarsteps and AllTrails have it
        // on Hidde's Samsung (2026-11-17): a grey strip there read as our menu cutting
        // through Android's.
        Spacer(Modifier.fillMaxWidth().windowInsetsBottomHeight(WindowInsets.navigationBars))
    }
}

@Composable
private fun RowScope.BarItem(title: String, glyph: ImageVector?, on: Boolean, role: Role, modifier: Modifier, onClick: () -> Unit) {
    val brand = Brand.colors
    val tint = if (on) brand.moss else brand.inkSoft
    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center,
        modifier = modifier
            .weight(1f)
            .fillMaxHeight()
            .clickable(role = role, onClick = onClick),
    ) {
        if (glyph == null) TreePlus(tint)
        else Icon(glyph, contentDescription = null, tint = tint, modifier = Modifier.size(26.dp)) // AllTrails' glyph weight, measured on Hidde's Samsung (2026-11-17)
        Spacer(Modifier.height(4.dp))
        // THE LABEL GROWS ONLY SO FAR (2026-12-01, the large-text walk: at the
        // phone's largest text five labels read "Discov" and "My"). The iPhone's
        // tab bar keeps its labels at their size and Google's own apps let the
        // bar grow a little; here up to 1.3 times, then it stays.
        val scale = androidx.compose.ui.platform.LocalDensity.current.fontScale
        FitText(title, fontSize = (12f * minOf(scale, 1.3f) / scale).sp,
            fontWeight = if (on) FontWeight.SemiBold else FontWeight.Medium, color = tint)
    }
}

/** TabBar.swift TreePlus: the tree, a disc with a plus bottom right cut out of its crown, the pair centred as one. */
@Composable
private fun TreePlus(tint: androidx.compose.ui.graphics.Color) {
    // The iPhone's numbers: a 28 tree, the cut 20 across and the plus 17, both 11 right and
    // 5 down of the tree's middle, the pair moved 3.6 left. Two under the slot's 26 at the edges.
    androidx.compose.foundation.layout.Box(Modifier.size(width = 35.dp, height = 26.dp)) {
        Icon(
            Sym.TreeFill, contentDescription = null, tint = tint,
            modifier = Modifier.offset(y = (-1).dp).requiredSize(28.dp)
                .graphicsLayer { compositingStrategy = androidx.compose.ui.graphics.CompositingStrategy.Offscreen }
                .drawWithContent {
                    drawContent()
                    drawCircle(
                        androidx.compose.ui.graphics.Color.Black, radius = 10.dp.toPx(),
                        center = androidx.compose.ui.geometry.Offset(25.dp.toPx(), 19.dp.toPx()),
                        blendMode = androidx.compose.ui.graphics.BlendMode.Clear,
                    )
                },
        )
        // Material's bold disc fills 22 of its 24: 19 draws the iPhone's 17.5.
        Icon(Sym.AddCircleBold, contentDescription = null, tint = tint,
            modifier = Modifier.offset(x = 15.5.dp, y = 8.5.dp).requiredSize(19.dp))
    }
}
