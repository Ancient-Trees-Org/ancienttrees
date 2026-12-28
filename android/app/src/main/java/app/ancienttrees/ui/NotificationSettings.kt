// Settings > Notifications (Screens/NotificationSettings.swift) and our one question
// before Android's (PushAsk in Kit/Push.swift).
//
// The phone's and the mail's on one page (Hidde, 2026-12-17), as komoot, Strava and Airbnb
// have them (CONVENTIONS.md "Asking for notifications, and which ones to send"). Off on the
// phone: one card on top with the way on, its switches dimmed, the mail's never.

package app.ancienttrees.ui

import app.ancienttrees.feed.PlaceShown
import android.content.Context
import android.content.Intent
import android.provider.Settings
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LifecycleEventEffect
import app.ancienttrees.R
import app.ancienttrees.account.Account
import app.ancienttrees.account.MailConsent
import app.ancienttrees.account.Measure
import app.ancienttrees.account.Push
import kotlinx.coroutines.launch

/** The language the app runs in, two letters, for the words our server sends. */
private fun pushLang(context: Context): String = context.resources.configuration.locales[0].language

/**
 * Android's question, or [onRefused] when Android will not ask: before Android 13
 * there is no question, and after a second no it answers by itself within milliseconds
 * (MainActivity's location question reads it the same way).
 */
@Composable
private fun rememberPushPermission(account: Account, why: Push.Why? = null, onRefused: () -> Unit): () -> Unit {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var askedAt by remember { mutableLongStateOf(0L) }
    val ask = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { yes ->
        val shown = System.currentTimeMillis() - askedAt > 400
        Push.look(context)
        if (yes || shown) Measure.event("push-allowed", mapOf("yes" to if (yes) "yes" else "no", "why" to (why?.id ?: "settings")))
        if (yes) scope.launch { Push.register(context, account, pushLang(context)) }
        else if (!shown) onRefused()
    }
    return {
        askedAt = System.currentTimeMillis()
        val p = Push.permission
        if (p != null && !Push.fakedDenied) ask.launch(p) else onRefused()
    }
}

internal fun openPushSettings(context: Context) {
    runCatching {
        context.startActivity(Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS)
            .putExtra(Settings.EXTRA_APP_PACKAGE, context.packageName).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
    }
}

@Composable
fun NotificationSettingsScreen(account: Account, onBack: () -> Unit) = PlainText {
    val brand = Brand.colors
    val scope = rememberCoroutineScope()
    var refused by remember { mutableStateOf(false) }
    val turnOn = rememberPushPermission(account) { refused = true }
    if (refused) PermissionRecovery(Permission.NOTIFICATIONS, onDismiss = { refused = false })
    val usable = Push.allowed && Push.on != null
    Column(Modifier.fillMaxSize().background(brand.ground).testTag("notifications")) {
        PushedBar(stringResource(R.string.push_title), onBack)
        Column(
            verticalArrangement = Arrangement.spacedBy(18.dp),
            modifier = Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(horizontal = 16.dp).padding(top = 6.dp),
        ) {
            // Only where notifications can arrive: the switch on and Firebase in the build.
            val context = LocalContext.current
            val phone = Push.open(context)
            if (phone && !Push.allowed) {
                Column(Modifier.fillMaxWidth().brandCard().padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Text(stringResource(R.string.push_off), fontFamily = BrandFace, fontWeight = FontWeight.Bold,
                        fontSize = 19.sp, color = brand.ink)
                    Text(promise(), fontSize = 16.sp, color = brand.inkSoft)
                    SheetButtonView(SheetButton(stringResource(R.string.push_turn_on), SheetKind.PRIMARY, tag = "push-turn-on") { turnOn() })
                }
            }
            if (phone) {
                val topics = Push.topics(context)
                Column(Modifier.fillMaxWidth().alpha(if (Push.allowed) 1f else 0.5f).brandCard()) {
                    for (t in topics) {
                        if (t != topics.first()) RowDivider(48.dp)
                        SwitchRow(glyph(t), stringResource(t.title), Push.isOn(t), "push-" + t.id, enabled = usable) { v ->
                            scope.launch { Push.set(context, account, t, v) }
                        }
                    }
                }
            }
            MailSwitches(account)
            Spacer(Modifier.navigationBarsPadding().height(24.dp))
        }
    }
}

/** EMAIL, two switches (NotificationSettings.swift emailCard; Hidde, 2026-12-08, "Ja,
 *  bouw het"), only once the server answered (account/MailConsent.kt). */
@Composable
private fun MailSwitches(account: Account) {
    val scope = rememberCoroutineScope()
    val weekly = MailConsent.weekly ?: return
    val product = MailConsent.product ?: return
    val weeklyWords = stringResource(R.string.mail_weekly)
    val productWords = stringResource(R.string.mail_product)
    Group(stringResource(R.string.settings_email)) {
        SwitchRow(Sym.Mail, weeklyWords, weekly, "profile-mail-weekly") { on ->
            scope.launch { MailConsent.set(account, weekly = on, where = "android-settings", words = weeklyWords) }
        }
        RowDivider(48.dp)
        SwitchRow(Sym.Campaign, productWords, product, "profile-mail-product") { on ->
            scope.launch { MailConsent.set(account, product = on, where = "android-settings", words = productWords) }
        }
    }
}

private fun glyph(t: Push.Topic) = when (t) {
    Push.Topic.YOURS -> Sym.Favorite
    Push.Topic.SAVED -> Sym.Bookmark
    Push.Topic.FOLLOWING -> Sym.Group
    Push.Topic.TREES -> Sym.Park
}

/** What a yes brings (Push.swift promise): only what this account gets. */
@Composable
private fun promise(): String =
    stringResource(if (Push.trees(LocalContext.current)) R.string.push_ask_message else R.string.push_ask_plain)

/**
 * At the root: the account's answer kept current, and our question once nothing else is
 * on screen. On a phone before Android 13 notifications are already on, so nothing is asked.
 */
@Composable
fun PushHost(account: Account, signedIn: Boolean, signedOut: Boolean, busy: Boolean, treeOpen: Boolean, args: List<String>, testSession: Boolean = false) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    if (!AppSwitches.push) return
    // Before anything is drawn: the question reads them.
    remember(args) {
        Push.faked = "-push" in args && "-signed-in" in args
        Push.fakedFirst = "-pushfirst" in args
        if (Push.faked && "-pushnew" in args) Push.arrived()
        Push.fakedDenied = "-pushdenied" in args
        Push.fakedTrees = "-push-trees" in args
        Push.muted = testSession
    }
    LaunchedEffect(signedIn, signedOut) {
        Push.look(context)
        if (signedIn) { Push.signedIn(); Push.refresh(context, account, pushLang(context)) }
        else if (signedOut) Push.signedOut(context)
    }
    LifecycleEventEffect(Lifecycle.Event.ON_RESUME) {
        Push.look(context)
        if (signedIn) scope.launch { Push.refresh(context, account, pushLang(context)) }
    }
    // -pushask=saved, -pushask=added: that question at once, for a picture of it (Push.swift shows).
    val shows = remember(args) {
        when {
            "-pushask=saved" in args -> Push.Pending(Push.Why.SAVED, "The Totteridge Yew", "London")
            "-pushask=added" in args -> Push.Pending(Push.Why.ADDED, "Plane in Amsterdam")
            else -> null
        }
    }
    var asking by remember { mutableStateOf("-pushask" in args || shows != null) }
    // Which of the three it is, and the tree it is about, kept while it is up.
    var now by remember { mutableStateOf(shows?.why ?: Push.Why.FIRST) }
    var about by remember { mutableStateOf(shows) }
    // The first tree page closed: now they know what they say yes to (PushAsk in Kit/Push.swift).
    var hadTree by remember { mutableStateOf(false) }
    LaunchedEffect(treeOpen) {
        if (treeOpen) hadTree = true else if (hadTree) { hadTree = false; Push.leftATree() }
    }
    // After a save it comes over the tree's page; the general one waits until that page is closed.
    val due = if (busy || !signedIn || !Push.open(context) || Push.allowed || Push.permission == null) null
        else Push.due(Push.mayAsk, Push.askedWhy, Push.pending?.why)?.takeIf { it != Push.Why.FIRST || (!treeOpen && Push.arrivedAt == null) }
    LaunchedEffect(due) {
        val why = due ?: return@LaunchedEffect
        if (asking) return@LaunchedEffect
        // Somebody who told Android no is not asked for another moment, as on the iPhone.
        if (why != Push.Why.FIRST && saidNo(context)) return@LaunchedEffect
        // The map, or the save itself, first; a sheet opened meanwhile cancels this (Kit/Push.swift PushAsk).
        kotlinx.coroutines.delay(1500)
        now = why
        about = Push.pending.takeIf { why != Push.Why.FIRST }
        asking = true
    }
    val allow = rememberPushPermission(account, now) {}
    if (!asking) return
    LaunchedEffect(Unit) { Push.asked(account, now) }
    BrandSheet(
        icon = Sym.Bell,
        title = stringResource(when (now) {
            Push.Why.FIRST -> R.string.push_ask_title
            Push.Why.SAVED -> R.string.push_ask_saved_title
            Push.Why.ADDED -> R.string.push_ask_added_title
        }),
        message = when {
            now == Push.Why.FIRST -> promise()
            now == Push.Why.SAVED && Push.trees(context) -> stringResource(R.string.push_ask_also_trees)
            else -> stringResource(R.string.push_ask_also_likes)
        },
        onDismiss = { asking = false },
        buttons = listOf(
            SheetButton(stringResource(if (now == Push.Why.FIRST) R.string.push_continue else R.string.push_notify_me), SheetKind.PRIMARY, tag = "push-yes") { asking = false; allow() },
        ),
    ) { PushSample(about) }
}

/** Android's own question got a no: it says so itself until the second one. */
private fun saidNo(context: Context): Boolean {
    var c: Context? = context
    while (c is android.content.ContextWrapper && c !is android.app.Activity) c = c.baseContext
    val p = Push.permission ?: return false
    return (c as? android.app.Activity)?.shouldShowRequestPermissionRationale(p) == true
}

/** What one looks like (Kit/Push.swift PushSample); push_send.py's "near" and "near_by".
 *  [about]: the tree just saved or added, or null for the general question. */
@Composable
private fun PushSample(about: Push.Pending?) {
    val brand = Brand.colors
    val trees = Push.trees(LocalContext.current)
    Row(
        horizontalArrangement = Arrangement.spacedBy(12.dp),
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier.fillMaxWidth().padding(top = 18.dp)
            .background(brand.creamDark, RoundedCornerShape(18.dp)).padding(12.dp)
            .semantics(mergeDescendants = true) {}.testTag("push-sample"),
    ) {
        Image(painterResource(R.drawable.app_icon), null, Modifier.size(38.dp).clip(RoundedCornerShape(9.dp)))
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            Row {
                Text(stringResource(when {
                    about?.why == Push.Why.SAVED -> R.string.push_sample_saved_title
                    about != null || !trees -> R.string.push_sample_own_title
                    else -> R.string.push_sample_title
                }), fontSize = 15.sp, fontWeight = FontWeight.SemiBold,
                    color = brand.ink, modifier = Modifier.weight(1f).alignByBaseline())
                Text(stringResource(R.string.push_sample_now), fontSize = 12.sp, color = brand.inkSoft,
                    modifier = Modifier.padding(start = 8.dp).alignByBaseline())
            }
            Text(about?.let { if (it.place.isEmpty()) it.tree else "${it.tree}, ${PlaceShown.name(it.place)}" }
                ?: stringResource(if (trees) R.string.push_sample_body else R.string.push_sample_own_body), fontSize = 14.sp, color = brand.ink)
        }
    }
}
