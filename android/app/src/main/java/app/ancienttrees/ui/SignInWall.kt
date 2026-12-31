package app.ancienttrees.ui

// THE FIRST START ASKS FOR AN ACCOUNT (Screens/SignInWall.swift, Hidde 2026-12-08:
// "Bouw maar de harde paywall"; CONVENTIONS.md "Signing in at the first start of
// the app": komoot, Polarsteps, Wikiloc and Outdooractive let nobody in without
// one). Option B of drafts/design-2026-12-08-first-launch/ontwerp.html (Hidde:
// "optie B rustig voor nu"): the icon and the promise in the middle of the ground,
// the sign-in sheet's own steps (SignIn.kt Ask, wall mode) at the foot. No close
// and nothing behind it; the system back leaves the app, as on any first screen.
// Off without a release: data/app-switches.json "signin_wall": false.

import androidx.compose.ui.text.style.TextAlign
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.union
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.draw.clip
import androidx.compose.foundation.layout.size
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.account.Account
import app.ancienttrees.account.Measure
import app.ancienttrees.account.SignIn

/** In memory only: the sheet is offered once per start of the app, never kept on the device. */
private var sheetOffered = false

@Composable
fun SignInWall(account: Account) {
    val brand = Brand.colors
    // WHO MEETS THE WALL (SignIn.swift setUp, origin "wall"); MainActivity sends
    // "signin_done" when it goes through.
    LaunchedEffect(Unit) {
        val ask = mutableMapOf("reason" to SignInReason.General.kind(), "from" to "wall")
        Measure.signInFrom = null
        Measure.signInAsk = ask
        Measure.event("signin_shown", ask.toMap())
    }
    // Google's account sheet rises over the wall, once per start of the app
    // (GoogleOneTap.offer; Hidde 2026-12-13). Closed, the wall is there as before.
    val context = LocalContext.current
    LaunchedEffect(Unit) {
        if (!sheetOffered) { sheetOffered = true; account.offerGoogle(context) }
    }
    // THE IPHONE'S BALANCE ON A TALL PHONE (Hidde, 2026-12-31: "de uitlijning en balans van het
    // loginscherm op ios is beter"): there the top 62 and the foot 34 are never drawn on, here only
    // some 24 each, so the promise stood higher and the terms nearer the edge. A short phone keeps
    // its own bars, as the iPhone SE does.
    val tall = androidx.compose.ui.platform.LocalConfiguration.current.screenHeightDp >= 780
    val edges = if (tall) 62.dp to 34.dp else 0.dp to 0.dp
    val emailOpen = remember { androidx.compose.runtime.mutableStateOf(false) }
    PlainText { Box(Modifier.fillMaxSize()) {
        Column(
            Modifier
                .fillMaxSize()
                .background(brand.ground)
                // Nothing behind it takes a touch.
                .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {}
                .windowInsetsPadding(WindowInsets.statusBars.union(WindowInsets(top = edges.first)))
                .windowInsetsPadding(WindowInsets.navigationBars.union(WindowInsets(bottom = edges.second)))
                .imePadding()
                .testTag("signin-wall"),
        ) {
            // The sign-in part is measured first; the top gets what is left, centred in it, and shows
            // the most that fits (SignInWall.swift ViewThatFits): icon, promise and line, icon and
            // promise, the promise alone, or nothing. The terms fell off a small phone at large text.
            FirstThatFits(
                Modifier.weight(1f).fillMaxWidth().padding(horizontal = 28.dp).testTag("wall-room"),
                { WallTop(icon = true, line = true) }, { WallTop(icon = true, line = false) }, { WallTop(icon = false, line = false) },
            )
            Column(
                verticalArrangement = Arrangement.spacedBy(18.dp),
                modifier = Modifier.fillMaxWidth().padding(horizontal = 24.dp).padding(top = 24.dp, bottom = 12.dp),
            ) {
                when (val s = account.state) {
                    is SignIn.LinkSent -> CheckYourEmail(account, s.email)
                    is SignIn.SignedIn -> Box(Modifier.fillMaxWidth().padding(vertical = 30.dp), contentAlignment = Alignment.Center) {
                        CircularProgressIndicator(color = brand.inkSoft)
                    }
                    else -> Ask(account, SignInReason.General, wall = true, wallEmail = emailOpen)
                }
            }
        }
        // THE EMAIL STEP'S WAY BACK, top left of the whole screen, where a
        // full screen keeps its back (SignInWall.swift). System back does the same (Ask).
        val onAsk = account.state !is SignIn.LinkSent && account.state !is SignIn.SignedIn
        if (emailOpen.value && onAsk) {
            val focusManager = androidx.compose.ui.platform.LocalFocusManager.current
            val back = stringResource(R.string.back)
            Box(
                Modifier.statusBarsPadding().padding(start = 4.dp, top = 4.dp).size(48.dp)
                    .clip(androidx.compose.foundation.shape.CircleShape)
                    .clickable(role = androidx.compose.ui.semantics.Role.Button) { Measure.signInStep("email_back"); focusManager.clearFocus(); emailOpen.value = false }
                    .semantics { contentDescription = back }
                    .testTag("signin-email-back"),
                contentAlignment = Alignment.Center,
            ) {
                androidx.compose.material3.Icon(Sym.ArrowBack, null, tint = brand.ink, modifier = Modifier.size(24.dp))
            }
        }
    } }
}

@Composable
private fun WallTop(icon: Boolean, line: Boolean) {
    val brand = Brand.colors
    Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(26.dp)) {
        if (icon) Box(Modifier.testTag("wall-icon")) { AppIconTile(size = 64.dp, radius = 15.dp) }
        // The promise and its line are one group, 12 apart, as on the iPhone. The line was pulled up
        // with an offset, which left its 14 under the group, so the whole top stood 7 too high.
        Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(2.dp),
                modifier = Modifier.semantics(mergeDescendants = true) { heading() },
            ) {
                Text(stringResource(R.string.discover_hero_1), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, color = brand.ink, textAlign = TextAlign.Center)
                Text(stringResource(R.string.discover_hero_2), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, color = brand.moss, textAlign = TextAlign.Center)
            }
            // What it is for, adding included (SignInWall.swift, 2026-12-22).
            if (line) Text(stringResource(R.string.signin_wall_line), fontSize = 16.sp, color = brand.inkSoft, textAlign = TextAlign.Center,
                modifier = Modifier.testTag("wall-line"))
        }
    }
}

/** SwiftUI's ViewThatFits, vertically: the first of these no taller than the room, centred; nothing when none is. */
@Composable
private fun FirstThatFits(modifier: Modifier, vararg choices: @Composable () -> Unit) {
    androidx.compose.ui.layout.SubcomposeLayout(modifier) { c ->
        val free = c.copy(minWidth = 0, minHeight = 0, maxHeight = androidx.compose.ui.unit.Constraints.Infinity)
        val fits = choices.indices.firstNotNullOfOrNull { i ->
            subcompose(i, choices[i]).firstOrNull()?.measure(free)?.takeIf { it.height <= c.maxHeight }
        }
        layout(c.maxWidth, c.maxHeight) { fits?.let { it.place((c.maxWidth - it.width) / 2, (c.maxHeight - it.height) / 2) } }
    }
}
