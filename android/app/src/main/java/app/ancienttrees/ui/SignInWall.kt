package app.ancienttrees.ui

// THE FIRST START ASKS FOR AN ACCOUNT (Screens/SignInWall.swift, Hidde 2026-12-08:
// "Bouw maar de harde paywall"; CONVENTIONS.md "Signing in at the first start of
// the app": komoot, Polarsteps, Wikiloc and Outdooractive let nobody in without
// one). The cover's photograph and two lines, which now stay, over a white card
// holding the sign-in sheet's own steps (SignIn.kt Ask, wall mode). No close and
// nothing behind it; the system back leaves the app, as on any first screen.
// Off without a release: data/app-switches.json "signin_wall": false.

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
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Text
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
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.account.Account
import app.ancienttrees.account.Measure
import app.ancienttrees.account.SignIn

@Composable
fun SignInWall(account: Account) {
    val context = LocalContext.current
    val i = remember { Heroes.pick(context) }
    val brand = Brand.colors
    val shadow = Shadow(Color.Black.copy(alpha = 0.4f), Offset(0f, 2f), 20f)
    // WHO MEETS THE WALL (SignIn.swift setUp, origin "wall"); MainActivity sends
    // "signin_done" when it goes through.
    LaunchedEffect(Unit) {
        val ask = mutableMapOf("reason" to SignInReason.General.kind(), "from" to "wall")
        Measure.signInFrom = null
        Measure.signInAsk = ask
        Measure.event("signin_shown", ask.toMap())
    }
    Box(
        Modifier
            .fillMaxSize()
            .background(Color.Black)
            // Nothing behind it takes a touch.
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {}
            .testTag("signin-wall"),
    ) {
        Image(painterResource(Heroes.image(i)), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
        // Darkest where the words stand, just above the card (SignInWall.swift).
        Box(
            Modifier.fillMaxSize().background(
                Brush.verticalGradient(0.3f to Color.Transparent, 0.6f to Color.Black.copy(alpha = 0.5f), 0.7f to Color.Black.copy(alpha = 0.6f)),
            ),
        )
        Column(Modifier.align(Alignment.BottomStart).fillMaxWidth().statusBarsPadding()) {
            Column(
                verticalArrangement = Arrangement.spacedBy(2.dp),
                modifier = Modifier.fillMaxWidth().padding(start = 24.dp, end = 24.dp, bottom = 24.dp).semantics { heading() },
            ) {
                Text(stringResource(R.string.discover_hero_1), style = TextStyle(shadow = shadow), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, color = Color.White)
                Text(stringResource(R.string.discover_hero_2), style = TextStyle(shadow = shadow), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 30.sp, color = brand.gold)
            }
            PlainText {
                Column(
                    verticalArrangement = Arrangement.spacedBy(18.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(brand.ground, RoundedCornerShape(topStart = 28.dp, topEnd = 28.dp))
                        .padding(horizontal = 24.dp)
                        .padding(top = 24.dp, bottom = 12.dp)
                        .navigationBarsPadding()
                        .imePadding(),
                ) {
                    when (val s = account.state) {
                        is SignIn.LinkSent -> CheckYourEmail(account, s.email)
                        is SignIn.SignedIn -> Box(Modifier.fillMaxWidth().padding(vertical = 30.dp), contentAlignment = Alignment.Center) {
                            CircularProgressIndicator(color = brand.inkSoft)
                        }
                        else -> Ask(account, SignInReason.General, wall = true)
                    }
                }
            }
        }
    }
}
