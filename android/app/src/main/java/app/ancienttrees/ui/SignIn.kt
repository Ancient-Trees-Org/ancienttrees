// The one sign-in surface, a sheet from wherever the moment happened: ported from
// ios Screens/SignIn.swift and GoogleButton.swift. The app's own icon, a title and
// one line, the sign-in pills of one size 10 apart, a red line when something went
// wrong, and the terms in one line. The cross in the corner closes it.
//
// Three pills on Android: Google's first and dark, then email, then Apple's
// (the iPhone puts Apple first). Apple and Google open in a Custom Tab and come
// back on ancienttrees://auth-callback (Account.kt), so no sign-in library is
// added; the iPhone's Apple sheet is Apple's own, which Android does not have.

package app.ancienttrees.ui

import androidx.compose.foundation.layout.requiredSize
import androidx.compose.foundation.interaction.MutableInteractionSource
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.isImeVisible
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.relocation.bringIntoViewRequester
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.offset
import androidx.compose.ui.layout.layout
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.LocalContentColor
import androidx.compose.runtime.CompositionLocalProvider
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
import androidx.compose.animation.animateContentSize
import androidx.compose.ui.draw.clip
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.focus.onFocusChanged
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathFillType
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.PathParser
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.autofill.ContentType
import androidx.compose.ui.semantics.contentType
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.ui.text.LinkAnnotation
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextLinkStyles
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.withLink
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import app.ancienttrees.account.Account
import app.ancienttrees.account.EmailSuggest
import app.ancienttrees.account.Measure
import app.ancienttrees.account.Problem
import app.ancienttrees.account.SignIn
import kotlinx.coroutines.launch

/** Why the sheet opened (Account.swift SignInReason): the headline and the line under it. */
sealed class SignInReason {
    data object General : SignInReason()
    data class KeepTree(val name: String) : SignInReason()
    data object Feedback : SignInReason()
    data object Ambassador : SignInReason()
    data class Follow(val name: String) : SignInReason()
    /** The add button: both ways in, camera and photos (2026-12-03). */
    data object AddTree : SignInReason()
}

/** The reason as one plain word for the events, never the name it may carry (SignIn.swift kind). */
fun SignInReason.kind(): String = when (this) {
    SignInReason.General -> "general"
    is SignInReason.KeepTree -> "keep_tree"
    SignInReason.Feedback -> "feedback"
    SignInReason.Ambassador -> "ambassador"
    is SignInReason.Follow -> "follow"
    SignInReason.AddTree -> "add_tree"
}

@Composable
private fun headline(r: SignInReason): String = when (r) {
    SignInReason.General -> stringResource(R.string.signin_title)
    is SignInReason.KeepTree -> stringResource(R.string.signin_keep)
    SignInReason.Feedback -> stringResource(R.string.signin_feedback)
    SignInReason.Ambassador -> stringResource(R.string.signin_ambassador)
    is SignInReason.Follow -> stringResource(R.string.signin_follow, r.name)
    SignInReason.AddTree -> stringResource(R.string.signin_add)
}

@Composable
private fun detail(r: SignInReason): String = when (r) {
    SignInReason.General, is SignInReason.KeepTree -> stringResource(R.string.signin_sub)
    SignInReason.Feedback -> stringResource(R.string.signin_feedback_sub)
    SignInReason.Ambassador -> stringResource(R.string.signin_ambassador_sub)
    is SignInReason.Follow -> stringResource(R.string.signin_follow_sub)
    SignInReason.AddTree -> stringResource(R.string.signin_add_sub)
}

@Composable
private fun problemText(p: Problem): String = if (p == Problem.CODE_SHORT) stringResource(R.string.problem_code_short, AppSwitches.codeLength)
else stringResource(
    when (p) {
        Problem.NOT_AN_EMAIL -> R.string.problem_not_email
        Problem.COULD_NOT_SEND, Problem.TOO_SOON, Problem.NO_SIGNAL -> R.string.problem_send
        Problem.NO_MAIL -> R.string.problem_no_mail
        Problem.LINK_USED -> R.string.problem_link
        Problem.GOOGLE_OFF -> R.string.problem_google
        Problem.APPLE_OFF -> R.string.problem_apple
        Problem.CODE_SHORT -> R.string.problem_code_short
        Problem.CODE_WRONG -> R.string.problem_code_wrong
    },
)

/** The older call: a tree's name means the person was keeping that tree. */
@Composable
fun SignInSheet(account: Account, treeName: String?, onDismiss: () -> Unit) =
    SignInSheet(account, if (treeName != null) SignInReason.KeepTree(treeName) else SignInReason.General, onDismiss)

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SignInSheet(account: Account, reason: SignInReason, onDismiss: () -> Unit) {
    val brand = Brand.colors
    // WHO MEETS THIS SHEET (Hidde, 2026-12-03; SignIn.swift onAppear): why and
    // from where, never who. MainActivity sends "signin_done" when it goes through.
    LaunchedEffect(Unit) {
        if (account.state !is SignIn.SignedIn) {
            val ask = mutableMapOf("reason" to reason.kind(), "from" to (Measure.signInFrom ?: Measure.tab))
            Measure.signInFrom = null
            Measure.signInAsk = ask
            Measure.event("signin_shown", ask.toMap())
        }
    }
    AppSheet(
        // Fitted, and a drag up grows it to the full height (BrandSheet.swift:193, SignIn.swift:148).
        grows = true,
        onDismissRequest = {
            if (account.state !is SignIn.SignedIn) Measure.signInStep("closed")
            account.dismissProblem(); onDismiss()
        },
        // SOLID, not glass, and the system's own ground (SignIn.swift presentationBackground).
        containerColor = brand.ground,
        modifier = Modifier.testTag("signin-sheet"),
    ) {
        // SignIn.swift: content 36 below the sheet's top (the handle drawn inside that
        // room), 28 above the sheet's foot (the iPhone's X 8 down). AppSheet's handle
        // keeps 48 (Sheet.kt), so the content comes 36 up; the icon sat 37 lower.
        // The box comes 24 and the scroll's own padding does the rest: lifted the
        // whole 36, the scroll area began over the grabber, and Compose leaves a
        // node covered by a later one out of the accessibility tree (the measurer
        // found no grabber, 2026-11-12). Nothing on screen moves.
        PlainText { Box(
            Modifier.layout { m, c ->
                val p = m.measure(c)
                val t = 24.dp.roundToPx()
                layout(p.width, (p.height - t).coerceAtLeast(0)) { p.place(0, -t) }
            },
        ) {
            Column(
                verticalArrangement = Arrangement.spacedBy(18.dp),
                modifier = Modifier
                    .fillMaxWidth()
                    .verticalScroll(rememberScrollState())
                    .padding(horizontal = 22.dp)
                    .padding(top = 12.dp, bottom = 28.dp)
                    .navigationBarsPadding()
                    .imePadding(),
            ) {
                when (val s = account.state) {
                    is SignIn.LinkSent -> CheckYourEmail(account, s.email)
                    is SignIn.SignedIn -> Box(Modifier.fillMaxWidth().padding(vertical = 30.dp), contentAlignment = Alignment.Center) {
                        CircularProgressIndicator(color = brand.inkSoft)
                    }
                    else -> Ask(account, reason)
                }
            }
            // No X on Android: the docked sheet closes by a swipe down, the system
            // back or the scrim (Sheet.kt, 2026-11-17); the iPhone keeps its X.
        } }
    }
}

/** AllTrails' and Airbnb's sheet: the icon, a title and a line, the pills, the terms. */
@Composable
internal fun Ask(
    account: Account, reason: SignInReason, wall: Boolean = false,
    // The wall holds this and draws the back arrow top left of the whole screen
    // (SignInWall.kt; Hidde, 2026-12-10: "links boven het totale scherm").
    wallEmail: androidx.compose.runtime.MutableState<Boolean>? = null,
) {
    val context = LocalContext.current
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    // "Use a different address" brings the field back open with the address in it.
    val toFix = account.addressToFix
    val ownEmail = remember { mutableStateOf(toFix != null) }
    var emailOpen by (wallEmail ?: ownEmail)
    var address by remember { mutableStateOf(toFix ?: "") }
    LaunchedEffect(toFix) { if (toFix != null) { emailOpen = true; account.addressToFix = null } }
    // The address a "Did you mean ...?" was held for on a Send (EmailSuggest.kt):
    // the first Send with a suggestion holds once, the second goes out as typed.
    var heldFor by remember { mutableStateOf<String?>(null) }
    var fieldFocused by remember { mutableStateOf(false) }
    // The mail box above the terms (MailConsent.kt), unticked; only while the server
    // keeps it (AppSwitches.mailConsent).
    var mailYes by remember { mutableStateOf(false) }
    val mailWords = stringResource(R.string.mail_box)
    val mailShown = AppSwitches.mailConsent
    // The tick as this try leaves, whichever way in, held in memory until the session
    // is stored (MailConsent.recordPending). Null when unticked: a tick taken off
    // again is not a yes.
    fun holdMailYes() {
        app.ancienttrees.account.MailConsent.pending = if (mailShown && mailYes) "android-signup" to mailWords else null
    }
    val working = account.state is SignIn.Working
    val focus = remember { FocusRequester() }
    val focusManager = androidx.compose.ui.platform.LocalFocusManager.current
    val keyboard = androidx.compose.ui.platform.LocalSoftwareKeyboardController.current

    Column(verticalArrangement = Arrangement.spacedBy(24.dp)) {
        // In the wall (SignInWall.kt) the wall's own headline stands above.
        // THE HEADER: the app's own icon, the brand face at 26, centred.
        if (!wall) Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(8.dp),
            modifier = Modifier.fillMaxWidth().padding(horizontal = 22.dp).padding(top = 6.dp, bottom = 4.dp),
        ) {
            AppIconTile()
            Spacer(Modifier.height(8.dp))
            Text(
                headline(reason), fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 26.sp,
                lineHeight = 31.sp, color = brand.ink, textAlign = TextAlign.Center, style = headlineStyle(),
            )
            Text(detail(reason), fontSize = 15.sp, color = brand.inkSoft, textAlign = TextAlign.Center)
        }
        // 10 apart, where Hidde stopped complaining (SignIn.swift, 2026-10-09).
        // The email field opens with .snappy (SignIn.swift:224): the sheet grows to it.
        Column(verticalArrangement = Arrangement.spacedBy(10.dp), modifier = Modifier.animateContentSize(Motion.snappy())) {
            // GOOGLE FIRST ON ANDROID (Hidde, 2026-11-17, "fix them all"): nearly every
            // Android phone is signed in to Google, and Sign in with Apple is rare there,
            // so Google takes the loud first pill (Google's dark button: #131314 fill,
            // the full-colour G, developers.google.com/identity/branding-guidelines)
            // then email, and Apple LAST, as Android apps that offer it place it (Airbnb);
            // it stays for accounts made with Apple on an iPhone, often behind Apple's
            // hidden address. Once email is chosen, the pills under it go. The iPhone
            // keeps Apple first.
            // ONCE EMAIL IS CHOSEN, EMAIL ALONE (SignIn.swift; Hidde, 2026-12-09, AllTrails):
            // Google and Apple step aside, a back arrow and the system back bring them back.
            // No X on Android, so the arrow stands at the head of the group.
            androidx.activity.compose.BackHandler(enabled = emailOpen) { Measure.signInStep("email_back"); focusManager.clearFocus(); emailOpen = false }
            if (emailOpen) {
                if (wallEmail == null) Box(
                    Modifier.size(44.dp).clip(CircleShape)
                        .clickable(role = Role.Button) { Measure.signInStep("email_back"); focusManager.clearFocus(); emailOpen = false }
                        .semantics { contentDescription = context.getString(R.string.back) }
                        .testTag("signin-email-back"),
                    contentAlignment = Alignment.Center,
                ) {
                    Box(Modifier.size(30.dp).background(brand.surfaceMuted, CircleShape), contentAlignment = Alignment.Center) {
                        Icon(Sym.ArrowBack, null, tint = brand.inkSoft, modifier = Modifier.size(16.dp))
                    }
                }
            } else {
                SignInPill(stringResource(R.string.signin_google), loud = true, enabled = !working, tag = "signin-google",
                    mark = { Image(GoogleG, null, Modifier.size(18.dp)) }) { Measure.signInAsk?.put("method", "google"); holdMailYes(); account.openGoogle(context) }
            }
            if (!emailOpen) {
                SignInPill(stringResource(R.string.signin_email), loud = false, enabled = true, tag = "signin-email") {
                    Measure.signInStep("email_chosen")
                    emailOpen = true
                }
            } else {
                // focus = .email brings the keyboard up on the iPhone; inside a sheet
                // requestFocus alone left it down on the Samsung, so ask for it too.
                LaunchedEffect(Unit) { runCatching { focus.requestFocus() }; keyboard?.show() }
                val suggestion = EmailSuggest.suggestion(address)
                val send = {
                    // Both ways the field lets go and the keyboard goes down
                    // (SignIn.swift send(): focus = nil before the hold and the send).
                    focusManager.clearFocus()
                    if (suggestion != null && heldFor != address.trim()) {
                        heldFor = address.trim()
                    } else {
                        Measure.signInAsk?.put("method", "email")
                        // A tick goes two ways (MailConsent.kt): in the request, for a new
                        // account, and held in memory for one that already exists.
                        val mail = if (mailShown && mailYes) app.ancienttrees.account.MailConsent.signupData(mailWords) else null
                        holdMailYes()
                        scope.launch { account.sendLink(address, mail) }
                    }
                    Unit
                }
                BasicTextField(
                    value = address,
                    onValueChange = { address = it },
                    singleLine = true,
                    textStyle = sfStyle(fontSize = 17.sp, color = brand.ink),
                    cursorBrush = SolidColor(brand.moss),
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Email, imeAction = ImeAction.Go, autoCorrectEnabled = false),
                    keyboardActions = KeyboardActions(onGo = { send() }),
                    // The phone offers its saved addresses above the keyboard
                    // (Android autofill, the iPhone's textContentType .emailAddress;
                    // drafts/convention-gaps-2026-12-13.md #4).
                    modifier = Modifier.fillMaxWidth().focusRequester(focus)
                        .semantics { contentType = ContentType.EmailAddress }
                        .onFocusChanged { fieldFocused = it.isFocused }.testTag("signin-email-field"),
                    decorationBox = { inner ->
                        Box(
                            Modifier.fillMaxWidth().height(52.dp).background(brand.surfaceMuted, RoundedCornerShape(50)).padding(horizontal = 18.dp),
                            contentAlignment = Alignment.CenterStart,
                        ) {
                            if (address.isEmpty()) Text(stringResource(R.string.signin_placeholder), fontSize = 17.sp, color = brand.inkSoft.copy(alpha = 0.7f))
                            inner()
                        }
                    },
                )
                // "Did you mean ...?" (SignIn.swift): once the person leaves the
                // field or presses Send, never mid-typing; the address is the tap.
                if (suggestion != null && (!fieldFocused || heldFor == address.trim())) {
                    val words = stringResource(R.string.signin_suggest, suggestion)
                    val at = words.indexOf(suggestion)
                    val styled = buildAnnotatedString {
                        append(words)
                        if (at >= 0) addStyle(
                            SpanStyle(fontWeight = FontWeight.Bold, textDecoration = androidx.compose.ui.text.style.TextDecoration.Underline),
                            at, at + suggestion.length,
                        )
                    }
                    Text(
                        styled, fontSize = 13.sp, color = brand.inkSoft, textAlign = TextAlign.Center,
                        modifier = Modifier.fillMaxWidth()
                            .clickable(role = Role.Button) { address = suggestion; heldFor = null }
                            .testTag("signin-email-suggest"),
                    )
                }
                val can = !working && '@' in address
                Box(
                    Modifier.fillMaxWidth().height(52.dp).clip(RoundedCornerShape(50)).background(brand.moss.copy(alpha = if (can) 1f else 0.5f))
                        .clickable(enabled = can, role = Role.Button) { send() }.testTag("signin-email-send"),
                    contentAlignment = Alignment.Center,
                ) {
                    if (working) CircularProgressIndicator(color = Color.White, strokeWidth = 2.dp, modifier = Modifier.size(18.dp))
                    else Text(stringResource(R.string.signin_send), color = brand.onMoss, fontSize = 17.sp, fontWeight = FontWeight.SemiBold)
                }
            }
            if (!emailOpen) {
                SignInPill(stringResource(R.string.signin_apple), loud = false, enabled = !working, tag = "signin-apple",
                    mark = { Icon(AppleLogo, null, Modifier.size(22.dp), tint = LocalContentColor.current) }) { Measure.signInAsk?.put("method", "apple"); holdMailYes(); account.openApple(context) }
            }
        }
        // WEEKLY TREE MAIL AND PRODUCT UPDATES (SignIn.swift mailBox; Hidde, 2026-12-08):
        // unticked, above the terms, where AllTrails puts it. Under every way in since
        // 2026-12-17: Google and Apple never saw it.
        if (mailShown) {
            // ALLTRAILS' OWN TICK ROW (SignIn.swift mailBox; Hidde, 2026-12-23, "doe
            // maar precies deze na"): a small square on the buttons' left edge, one
            // line of small grey words about as long as theirs, no frame.
            Row(
                horizontalArrangement = Arrangement.spacedBy(13.dp),
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.fillMaxWidth().heightIn(min = 48.dp)
                    .toggleable(
                        value = mailYes, role = Role.Checkbox,
                        interactionSource = remember { MutableInteractionSource() }, indication = null,
                    ) { mailYes = it }
                    .testTag("signin-mail"),
            ) {
                // The glyph has an eighth of air round it: drawn larger, so its square is 22 and on the edge.
                Box(Modifier.size(22.dp), contentAlignment = Alignment.Center) {
                    Icon(
                        if (mailYes) Sym.CheckBox else Sym.CheckBoxBlank, null,
                        tint = if (mailYes) brand.moss else brand.inkSoft.copy(alpha = 0.7f), modifier = Modifier.requiredSize(29.dp),
                    )
                }
                Text(mailWords, fontSize = 13.sp, lineHeight = 18.sp, color = brand.inkSoft, modifier = Modifier.weight(1f))
            }
        }
        account.problem?.let { Text(problemText(it), fontSize = 13.sp, color = Color(0xFFFF3B30)) }
        // THE LEGAL LINE STAYS ABOVE THE KEYBOARD (review 2026-11-11: the email
        // field's keyboard covered it; on the iPhone the sheet rises with the
        // keyboard and the line stays in sight). Once the keyboard is up, the
        // sheet scrolls the line into view.
        val terms = remember { androidx.compose.foundation.relocation.BringIntoViewRequester() }
        @OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
        val ime = WindowInsets.isImeVisible
        LaunchedEffect(emailOpen, ime) {
            if (emailOpen && ime) {
                kotlinx.coroutines.delay(250)
                terms.bringIntoView()
            }
        }
        Box(Modifier.bringIntoViewRequester(terms)) { Terms() }
    }
}

/** The privacy line is part of the offer: one line, links inline, centred. */
@Composable
private fun Terms() {
    val brand = Brand.colors
    val links = TextLinkStyles(SpanStyle(color = brand.moss))
    val text = buildAnnotatedString {
        append(stringResource(R.string.signin_terms_1))
        withLink(LinkAnnotation.Url("https://ancienttrees.app/terms", links)) { append(stringResource(R.string.signin_terms_link)) }
        append(stringResource(R.string.signin_terms_2))
        withLink(LinkAnnotation.Url("https://ancienttrees.app/privacy", links)) { append(stringResource(R.string.signin_privacy_link)) }
        append(stringResource(R.string.signin_terms_3))
    }
    // 18 between its lines, the iPhone's .footnote (measured 2026-12-31: Inter's own line gave 15.6).
    Text(text, fontSize = 13.sp, lineHeight = 18.sp, color = secondaryText(), textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth())
}

/**
 * "Check your email": the same header as the first step, then the code from the
 * mail, Sign in, and Send another code (SignIn.swift codeEntry with
 * Launch.emailCode on). The mail carries the code and the link both; the link
 * still signs in when the phone hands it back, the code works when it does not
 * (two readers on launch day, 2026-12-12, stuck here with the code in hand).
 */
@Composable
internal fun CheckYourEmail(account: Account, to: String) {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    var code by remember(to) { mutableStateOf("") }
    // "Use the code instead" was tapped: the code's own step (SignIn.swift codeOpen).
    var codeOpen by remember(to) { mutableStateOf(false) }
    val codeFocus = remember { androidx.compose.ui.focus.FocusRequester() }
    var checking by remember { mutableStateOf(false) }
    val context = androidx.compose.ui.platform.LocalContext.current
    val mail = remember(to) { mailApp(context, to) }
    val submit = {
        if (!checking) {
            checking = true
            Measure.signInAsk?.put("method", "email")
            val tried = code
            scope.launch {
                account.verify(tried, to)
                // A REFUSED CODE LEAVES THE FIELD EMPTY (2026-12-17, PostHog: it stayed,
                // so every digit typed after it sent the same wrong code again, nine
                // times in twenty seconds on one phone). A short one stays, to be finished.
                if (account.problem == Problem.CODE_WRONG && code == tried) code = ""
                checking = false
            }
        }
        Unit
    }
    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(8.dp),
        modifier = Modifier.fillMaxWidth().padding(horizontal = 22.dp).padding(top = 6.dp),
    ) {
        SheetIconTile(Sym.MailFill)
        Spacer(Modifier.height(8.dp))
        Text(
            stringResource(if (codeOpen) R.string.signin_code_title else R.string.signin_check_title), fontFamily = BrandFace, fontWeight = FontWeight.Bold,
            fontSize = 26.sp, lineHeight = 31.sp, color = brand.ink, textAlign = TextAlign.Center, style = headlineStyle(),
        )
        // THE WHOLE ADDRESS (SignIn.swift, 2026-11-16): a typo before the @
        // only the person can catch, if the step names where the link went.
        val sentTo = stringResource(
            if (codeOpen) R.string.signin_code_sub else if (account.mailedAgain(to)) R.string.signin_check_sent_again else R.string.signin_check_sent_to, to)
        val at = sentTo.indexOf(to)
        Text(
            buildAnnotatedString {
                append(sentTo)
                if (at >= 0) addStyle(SpanStyle(fontWeight = FontWeight.Bold), at, at + to.length)
            },
            fontSize = 15.sp, color = brand.inkSoft, textAlign = TextAlign.Center,
        )
    }
    // ONE WAY IN AT A TIME (SignIn.swift; Hidde, 2026-12-30): the way to the mail stands
    // alone, and the code opens its own step from a line of text.
    if (codeOpen) {
        LaunchedEffect(Unit) { runCatching { codeFocus.requestFocus() } }
        // The eight digits, centred and large (SignIn.swift: title2, monospaced
        // digits, semibold, a capsule on the muted surface); the eighth digit sends.
        BasicTextField(
            value = code,
            onValueChange = { new ->
                val digits = new.filter(Char::isDigit).take(AppSwitches.codeLength)
                // A ninth digit changes nothing, so it sends nothing.
                val changed = digits != code
                if (!checking) code = digits
                if (changed && digits.length == AppSwitches.codeLength) submit()
            },
            singleLine = true,
            textStyle = sfStyle(fontSize = 22.sp, color = brand.ink).copy(
                fontWeight = FontWeight.SemiBold, textAlign = TextAlign.Center,
                fontFeatureSettings = "tnum", letterSpacing = 2.sp,
            ),
            cursorBrush = SolidColor(brand.moss),
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.NumberPassword, imeAction = ImeAction.Go, autoCorrectEnabled = false),
            keyboardActions = KeyboardActions(onGo = { submit() }),
            modifier = Modifier.fillMaxWidth().focusRequester(codeFocus).testTag("signin-code-field"),
            decorationBox = { inner ->
                Box(
                    Modifier.fillMaxWidth().height(56.dp).background(brand.surfaceMuted, RoundedCornerShape(50)).padding(horizontal = 18.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    if (code.isEmpty()) Text(
                        "12345678".take(AppSwitches.codeLength), fontSize = 22.sp, fontWeight = FontWeight.SemiBold,
                        color = brand.inkSoft.copy(alpha = 0.5f), textAlign = TextAlign.Center,
                    )
                    inner()
                }
            },
        )
        // Only once there is something to send: one loud button at a time.
        if (code.isNotEmpty()) Box(
            Modifier.fillMaxWidth().height(52.dp).clip(RoundedCornerShape(50)).background(brand.moss.copy(alpha = if (checking) 0.5f else 1f))
                .clickable(enabled = !checking, role = Role.Button) { submit() }.testTag("signin-code-send"),
            contentAlignment = Alignment.Center,
        ) {
            if (checking) CircularProgressIndicator(color = Color.White, strokeWidth = 2.dp, modifier = Modifier.size(18.dp))
            else Text(stringResource(R.string.signin_code_go), color = brand.onMoss, fontSize = 17.sp, fontWeight = FontWeight.SemiBold)
        }
    } else mail?.let { (label, open) ->
        Box(Modifier.testTag("signin-open-mail")) {
            SheetButtonView(SheetButton(stringResource(label), SheetKind.PRIMARY) {
                Measure.signInStep("open_mail")
                open()
            })
        }
    }
    account.problem?.let { Text(problemText(it), fontSize = 13.sp, color = Color(0xFFFF3B30), textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth()) }
    Text(
        stringResource(if (codeOpen) R.string.signin_use_link else R.string.signin_use_code), fontSize = 15.sp, fontWeight = FontWeight.SemiBold,
        color = brand.moss, textAlign = TextAlign.Center,
        modifier = Modifier.fillMaxWidth().clickable(role = Role.Button) {
            Measure.signInStep(if (codeOpen) "link_instead" else "code_instead")
            code = ""
            codeOpen = !codeOpen
        }.padding(vertical = 13.dp).testTag("signin-use-code"),
    )
    // For when nothing came: quiet, and together at the foot.
    Column(Modifier.fillMaxWidth().padding(top = 20.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        // Where a link that is not in the inbox usually is (Hidde, 2026-11-20).
        Text(stringResource(R.string.signin_check_spam), fontSize = 13.sp, color = brand.inkSoft, textAlign = TextAlign.Center, modifier = Modifier.padding(bottom = 4.dp))
        FootLink(stringResource(R.string.signin_again)) {
            code = ""
            codeOpen = false
            Measure.signInStep("mail_again")
            scope.launch { account.sendLink(to) }
        }
        // Back to the field, the address still in it (SignIn.swift "Use a different address").
        FootLink(stringResource(R.string.signin_change), Modifier.testTag("signin-change-address")) { account.useDifferentAddress() }
    }
}

@Composable
private fun FootLink(text: String, modifier: Modifier = Modifier, go: () -> Unit) {
    Text(
        text, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, color = Brand.colors.inkSoft, textAlign = TextAlign.Center,
        textDecoration = androidx.compose.ui.text.style.TextDecoration.Underline,
        modifier = modifier.fillMaxWidth().clickable(role = Role.Button, onClick = go).padding(vertical = 14.dp),
    )
}

/**
 * The mail app to open from "Check your email", by the ADDRESS (Hidde, 2026-10-14): a Gmail
 * address opens Gmail, anything else the phone's mail app. Null when nothing opens mail.
 */
private fun mailApp(context: android.content.Context, address: String): Pair<Int, () -> Unit>? {
    val pm = context.packageManager
    val a = address.lowercase()
    if (a.endsWith("@gmail.com") || a.endsWith("@googlemail.com")) {
        pm.getLaunchIntentForPackage("com.google.android.gm")?.let { i ->
            return R.string.signin_open_gmail to { runCatching { context.startActivity(i) } }
        }
    }
    val mail = android.content.Intent.makeMainSelectorActivity(android.content.Intent.ACTION_MAIN, android.content.Intent.CATEGORY_APP_EMAIL)
        .addFlags(android.content.Intent.FLAG_ACTIVITY_NEW_TASK)
    if (mail.resolveActivity(pm) != null) return R.string.signin_open_mail to { runCatching { context.startActivity(mail) } }
    return null
}

/** The icon the home screen shows, 56 with radius 14 and a hairline, never a lookalike. */
@Composable
fun AppIconTile(size: androidx.compose.ui.unit.Dp = 56.dp, radius: androidx.compose.ui.unit.Dp = 14.dp) {
    val brand = Brand.colors
    val shape = RoundedCornerShape(radius)
    Image(
        painterResource(R.drawable.app_icon), null,
        Modifier.size(size).clip(shape).border(1.dp, brand.ink.copy(alpha = 0.1f), shape),
    )
}

/**
 * GoogleButton.swift's SignInPill: 48 tall, the mark 18 wide at the leading edge
 * 22 in, the words centred on the whole pill in the brand face. Loud is the
 * website's dark pill; quiet is cream.
 */
@Composable
fun SignInPill(
    title: String,
    loud: Boolean,
    enabled: Boolean,
    tag: String,
    mark: (@Composable () -> Unit)? = null,
    onClick: () -> Unit,
) {
    val brand = Brand.colors
    val dark = brand.ground != LightBrand.ground
    val bg = if (loud) (if (dark) Color.White else Color(0xFF1B2416)) else brand.creamDark
    val fg = if (loud) (if (dark) Color.Black else Color.White) else brand.ink
    Box(
        Modifier
            .fillMaxWidth()
            .heightIn(min = 48.dp)
            .clip(RoundedCornerShape(50))
            .background(bg)
            .clickable(enabled = enabled, role = Role.Button, onClick = onClick)
            .testTag(tag),
        contentAlignment = Alignment.Center,
    ) {
        // Shrinks before it is cut: at the largest text all three read "Continue with" (2026-12-22).
        androidx.compose.foundation.text.BasicText(
            title, maxLines = 1, modifier = Modifier.padding(horizontal = 50.dp),
            style = androidx.compose.ui.text.TextStyle(fontFamily = BrandFace, fontWeight = FontWeight.Bold, fontSize = 17.sp, color = fg),
            autoSize = androidx.compose.foundation.text.TextAutoSize.StepBased(minFontSize = 9.sp, maxFontSize = 17.sp, stepSize = 0.5.sp),
        )
        if (mark != null) Box(Modifier.align(Alignment.CenterStart).padding(start = 22.dp).size(18.dp)) {
            CompositionLocalProvider(LocalContentColor provides fg) { mark() }
        }
    }
}

/** Apple's logo, the same paths the website's Apple button draws (SignInPanel.astro), on a 24 grid. */
private val AppleLogo: ImageVector by lazy {
    fun p(d: String) = PathParser().parsePathString(d).toNodes()
    ImageVector.Builder("AppleLogo", 18.dp, 18.dp, 24f, 24f).apply {
        addPath(p("M17.05 12.04c-.02-2.4 1.96-3.55 2.05-3.6-1.12-1.64-2.86-1.86-3.48-1.89-1.48-.15-2.89.87-3.64.87-.75 0-1.91-.85-3.14-.83-1.61.02-3.1.94-3.93 2.38-1.68 2.91-.43 7.22 1.2 9.58.8 1.16 1.75 2.46 3 2.41 1.21-.05 1.66-.78 3.12-.78 1.46 0 1.87.78 3.14.76 1.3-.02 2.12-1.18 2.91-2.34.92-1.34 1.3-2.64 1.32-2.71-.03-.01-2.53-.97-2.55-3.85z"),
            fill = SolidColor(Color.Black))
        addPath(p("M14.72 4.7c.66-.8 1.11-1.92.99-3.03-.95.04-2.11.63-2.8 1.43-.61.71-1.15 1.85-1.01 2.94 1.07.08 2.15-.54 2.82-1.34z"),
            fill = SolidColor(Color.Black))
    }.build()
}

/** The four-colour G, Google's own asset geometry (GoogleButton.swift), in an 18 x 18 box. */
private val GoogleG: ImageVector by lazy {
    fun p(d: String) = PathParser().parsePathString(d).toNodes()
    ImageVector.Builder("GoogleG", 18.dp, 18.dp, 18f, 18f).apply {
        addPath(p("M17.64 9.2045c0-.6381-.0573-1.2518-.1636-1.8409H9v3.4814h4.8436c-.2086 1.125-.8427 2.0782-1.7959 2.7164v2.2581h2.9087c1.7018-1.5668 2.6836-3.874 2.6836-6.615z"),
            fill = SolidColor(Color(0xFF4285F4)), pathFillType = PathFillType.NonZero)
        addPath(p("M9 18c2.43 0 4.4673-.806 5.9564-2.1805l-2.9087-2.2581c-.8059.54-1.8368.859-3.0477.859-2.344 0-4.3282-1.5831-5.036-3.7104H.9574v2.3318C2.4382 15.9832 5.4818 18 9 18z"),
            fill = SolidColor(Color(0xFF34A853)))
        addPath(p("M3.964 10.71c-.18-.54-.2822-1.1168-.2822-1.71s.1023-1.17.2823-1.71V4.9582H.9573A8.9965 8.9965 0 0 0 0 9c0 1.4523.3477 2.8268.9573 4.0418L3.964 10.71z"),
            fill = SolidColor(Color(0xFFFBBC05)))
        addPath(p("M9 3.5795c1.3214 0 2.5077.4541 3.4405 1.346l2.5813-2.5814C13.4632.8918 11.426 0 9 0 5.4818 0 2.4382 2.0168.9573 4.9582L3.964 7.29C4.6718 5.1627 6.656 3.5795 9 3.5795z"),
            fill = SolidColor(Color(0xFFEA4335)))
    }.build()
}

/** For a link in plain text elsewhere (Settings' rows): open in the browser. */
/**
 * A page of ours (privacy, terms) in a Custom Tab, the browser window inside the app
 * that Android apps use for such pages and the sign-in already uses (Account.kt);
 * the separate browser only when no browser offers tabs (Hidde, 2026-11-17).
 */
fun openWeb(context: Context, url: String) {
    val uri = Uri.parse(url)
    val tab = runCatching {
        androidx.browser.customtabs.CustomTabsIntent.Builder().setShowTitle(true).build().launchUrl(context, uri)
    }
    if (tab.isFailure) runCatching { context.startActivity(Intent(Intent.ACTION_VIEW, uri)) }
}
