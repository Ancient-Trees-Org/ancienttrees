package app.ancienttrees

import app.ancienttrees.feed.PlaceShown
import app.ancienttrees.feed.shownCity
import app.ancienttrees.ui.Sym

import android.Manifest
import android.annotation.SuppressLint
import android.location.LocationListener
import android.location.LocationManager
import android.app.Activity
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Bundle

import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.navigationBarsIgnoringVisibility
import androidx.compose.foundation.layout.statusBarsIgnoringVisibility
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.testTagsAsResourceId
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.sp
import androidx.compose.ui.unit.dp
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.testTag
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.ui.platform.LocalContext
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LifecycleEventEffect
import app.ancienttrees.account.Account
import app.ancienttrees.account.Collector
import app.ancienttrees.account.Saves
import app.ancienttrees.account.SignIn
import app.ancienttrees.feed.Catalogue
import app.ancienttrees.feed.CatalogueStore
import app.ancienttrees.feed.Geo
import app.ancienttrees.feed.Here
import app.ancienttrees.feed.Tree
import app.ancienttrees.feed.shownName
import app.ancienttrees.ui.AccountSheet
import app.ancienttrees.ui.AncientTreesTheme
import app.ancienttrees.ui.CollectFailedSheet
import app.ancienttrees.ui.DiscoverActions
import app.ancienttrees.ui.DiscoverScreen
import app.ancienttrees.ui.HeroCover
import app.ancienttrees.ui.SearchHit
import app.ancienttrees.ui.SignInSheet
import app.ancienttrees.ui.LocalTreeMarks
import app.ancienttrees.ui.MapLaunch
import app.ancienttrees.ui.MapTab
import app.ancienttrees.ui.TabBar
import app.ancienttrees.ui.glassSource
import app.ancienttrees.ui.TreeMarks
import app.ancienttrees.ui.TreeDetail
import app.ancienttrees.ui.TreePageActions
import app.ancienttrees.account.Measure
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch

class MainActivity : ComponentActivity() {
    /** A sign-in callback (ancienttrees://auth-callback) waiting to be read. */
    private var link by mutableStateOf<Uri?>(null)

    // LESS TO LOSE WHEN THE PHONE IS SHORT (2026-11-26, the build 6 exits were all
    // Android ending the app in the background for memory): the decoded photographs
    // go the moment the app is out of sight, as Android's "Manage your app's memory"
    // asks (onTrimMemory), so the system has less reason to pick us. They come back
    // from the disk cache when looked at again.
    private var updateGate: app.ancienttrees.account.UpdateGate? = null

    override fun onResume() {
        super.onResume()
        updateGate?.check()
        app.ancienttrees.account.HangWatch.resume()
    }

    override fun onPause() {
        app.ancienttrees.account.FrameWatch.pause()
        app.ancienttrees.account.HangWatch.pause()
        app.ancienttrees.account.TapWatch.pause()
        super.onPause()
    }

    override fun onTrimMemory(level: Int) {
        super.onTrimMemory(level)
        app.ancienttrees.ui.ImageStore.trim(level)
        // The two picture caches the 11-26 change missed (2026-12-08): your own
        // photographs (up to 64 MB) and the small map pictures (12 MB).
        app.ancienttrees.ui.OwnPhotoMemory.trim(level)
        app.ancienttrees.ui.MapInsetMemory.trim(level)
        // And the maps' tiles, once the app is out of sight or the phone runs short.
        if (level >= android.content.ComponentCallbacks2.TRIM_MEMORY_RUNNING_LOW) app.ancienttrees.map.LiveMaps.lowMemory()
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        // First, so a crash anywhere after this line is caught (account/CrashReporter.kt).
        app.ancienttrees.account.CrashReporter.start(this)
        // In front of it: a one-line note of where it crashed, kept for the next launch.
        app.ancienttrees.account.ExitWatch.install(this)
        // The words for a tree without a name, in the phone's language (account/Unnamed.kt).
        app.ancienttrees.account.Unnamed.load(this)
        // The system splash, then the app's theme (themes.xml Theme.AncientTrees.Starting).
        androidx.core.splashscreen.SplashScreen.Companion.run { installSplashScreen() }
            // Until the cover's photograph is unpacked, a second at most (CoverPhoto).
            .setKeepOnScreenCondition { app.ancienttrees.ui.CoverPhoto.holdsSplash() }
        super.onCreate(savedInstanceState)
        // A link opened inside the mail app's own window goes to the app that is already open.
        if (savedInstanceState == null && OneWindow.sendHome(this)) return
        enableEdgeToEdge()
        // Play's "update now" screen, only below the build the server names (account/UpdateGate.kt).
        updateGate = app.ancienttrees.account.UpdateGate(this, runCatching {
            androidx.core.content.pm.PackageInfoCompat.getLongVersionCode(packageManager.getPackageInfo(packageName, 0)).toInt()
        }.getOrDefault(0))
        // The catalogue starts reading now, not after the first frame (CataloguePreload).
        app.ancienttrees.feed.CataloguePreload.start(applicationContext)
        // Photographs on disk between launches (RemoteImage.kt, the iPhone's ImageStore.prepareCache).
        app.ancienttrees.ui.ImageStore.prepareCache(applicationContext)
        // Back after Android ended the app (savedInstanceState): the link that first
        // opened it was read then, and the restored stack already holds its page.
        link = if (savedInstanceState == null) intent?.data else null
        if (savedInstanceState == null) readPush(intent)
        launch = LaunchArgs.from(intent, applicationInfo)
        if ("-no-cover" !in launch.args) app.ancienttrees.ui.CoverPhoto.start(applicationContext)
        app.ancienttrees.map.MapPreload.start()
        app.ancienttrees.account.FrameWatch.watch(this)
        app.ancienttrees.ui.cameraRefusedForTest = "-camera-refused" in launch.args
        app.ancienttrees.ui.ContentTranslation.fake = "-fake-translate" in launch.args
        app.ancienttrees.account.DemoNames.on = "-demo-names" in launch.args
        app.ancienttrees.account.DemoNames.pick = launch.args.firstOrNull { it.startsWith("-demo-pick=") }
            ?.removePrefix("-demo-pick=")?.split("+")?.filter { it.isNotBlank() }.orEmpty()
        launch.locale?.let { java.util.Locale.setDefault(it) }
        // Kilometres or miles, for every distance on screen (Units.now), after the
        // launch's locale so the parity frames read km as the iPhone's do.
        app.ancienttrees.ui.Units.load(applicationContext)
        // Light, dark or the phone's, before the first frame (Settings.kt Appearance).
        app.ancienttrees.ui.Appearance.load(applicationContext)
        setContent {
            // A new set of launch arguments starts the screen afresh (debug builds only).
            androidx.compose.runtime.key(launch) {
                // Test tags as resource ids, so UI Automator names an element as
                // the iPhone's accessibilityIdentifier does (scripts/android_spacing.py).
                // And the insets this window lays out against, for the same script: read
                // from the system's dumps they varied between boots of one emulator
                // (a Pixel 6 status bar read 47.6 one run, 23.4 the next).
                val d = androidx.compose.ui.platform.LocalDensity.current
                // Ignoring visibility, as the iPhone's safe area does: a screen that hides
                // the status bar (the photo viewer) still lays out under where it was.
                @OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
                val insetTop = androidx.compose.foundation.layout.WindowInsets.statusBarsIgnoringVisibility.getTop(d)
                @OptIn(androidx.compose.foundation.layout.ExperimentalLayoutApi::class)
                val insetBottom = androidx.compose.foundation.layout.WindowInsets.navigationBarsIgnoringVisibility.getBottom(d)
                androidx.compose.runtime.LaunchedEffect(insetTop, insetBottom) {
                    android.util.Log.i("AncientTrees", "insets top=$insetTop bottom=$insetBottom density=${d.density}")
                }
                @OptIn(androidx.compose.ui.ExperimentalComposeUiApi::class)
                androidx.compose.foundation.layout.Box(
                    androidx.compose.ui.Modifier.semantics { testTagsAsResourceId = true },
                ) {
                    AncientTreesTheme { App(link, onLinkRead = { link = null }, launch = launch) }
                }
            }
        }
    }

    /** The parity script's arguments; a start that lands on a running copy brings them here. */
    private var launch by mutableStateOf(LaunchArgs.NONE)

    /** A tapped notification (account/PushService.kt): opened once the catalogue is there. */
    private fun readPush(intent: Intent?) {
        val to = intent?.getStringExtra(app.ancienttrees.account.Push.LINK) ?: return
        app.ancienttrees.account.Push.tapped = to
        app.ancienttrees.account.Measure.event("push-opened", 
            (app.ancienttrees.account.Push.ABOUT.associateWith { intent.getStringExtra("push_$it").orEmpty() } +
                ("kind" to intent.getStringExtra(app.ancienttrees.account.Push.KIND).orEmpty())).filterValues { it.isNotEmpty() })
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        link = intent.data
        readPush(intent)
        LaunchArgs.from(intent, applicationInfo).takeIf { it.args.isNotEmpty() }?.let {
            it.locale?.let { l -> java.util.Locale.setDefault(l) }
            launch = it
        }
    }
}

/** Dam square: where the map opens with no fix, as on the iPhone. */
private val DAM_SQUARE = Here(52.3731, 4.8922)
/** How long the loading screen waits, once the cover has gone, before it says it is slow. */
private const val SLOW_START_MS = 6000L

/** A tree's page with the share's own tag (Kit/ShareTo.swift Shared.page). */
private fun shareLink(t: Tree, from: String): String =
    "https://ancienttrees.app" + t.url + (if ('?' in t.url) "&" else "?") +
        "utm_source=share&utm_medium=app&utm_campaign=$from"

private fun share(context: Context, t: Tree, from: String = "map_card", message: String? = null) {
    if (t.url.isEmpty()) return
    app.ancienttrees.account.Measure.event("share_tapped", mapOf("where" to from))
    val link = shareLink(t, from)
    val send = Intent(Intent.ACTION_SEND).apply {
        type = "text/plain"
        putExtra(Intent.EXTRA_SUBJECT, t.name)
        putExtra(Intent.EXTRA_TEXT, if (message != null) "$message $link" else link)
    }
    context.startActivity(Intent.createChooser(send, null))
}

/**
 * The phone's position while the app is open, from the system's own location
 * service (no Play services): network and GPS, the newer fix wins. Held in
 * memory only ("device" rules, data/cross-device.json).
 */
@SuppressLint("MissingPermission")
@Composable
private fun rememberFix(on: Boolean): app.ancienttrees.feed.LiveFix? {
    val context = LocalContext.current
    var fix by remember { mutableStateOf<app.ancienttrees.feed.LiveFix?>(null) }
    // Registered again on every return to the app: a phone gets no fixes behind another
    // app, and one that then stands still would otherwise hear nothing new.
    var visit by remember { mutableStateOf(0) }
    androidx.lifecycle.compose.LifecycleEventEffect(androidx.lifecycle.Lifecycle.Event.ON_START) { visit++ }
    DisposableEffect(on, visit) {
        val lm = context.getSystemService(Context.LOCATION_SERVICE) as? LocationManager
        if (!on || lm == null) return@DisposableEffect onDispose { }
        // An object, never a SAM lambda: before Android 11 LocationListener's
        // other callbacks are abstract, and the system calls onProviderDisabled
        // (AbstractMethodError on Android 9, build 5, 2026-12-05 and 12-06).
        val listener = object : LocationListener {
            override fun onLocationChanged(l: android.location.Location) { fix = l.live() }
            @Deprecated("Needed below Android 10")
            override fun onStatusChanged(provider: String?, status: Int, extras: android.os.Bundle?) {}
            override fun onProviderEnabled(provider: String) {}
            override fun onProviderDisabled(provider: String) {}
        }
        // FUSED TOO, where the phone has it (Android 12+): with network location
        // off and GPS slow indoors, the two old providers alone left a phone
        // with location on and no fix, and the add flow opened on Dam square
        // (report 2026-11-28). The passive provider's last fix counts as a start.
        val wanted = buildList {
            if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.S) add(LocationManager.FUSED_PROVIDER)
            add(LocationManager.NETWORK_PROVIDER)
            add(LocationManager.GPS_PROVIDER)
        }
        val providers = wanted.filter { runCatching { lm.isProviderEnabled(it) }.getOrDefault(false) }
        (providers + LocationManager.PASSIVE_PROVIDER).mapNotNull { runCatching { lm.getLastKnownLocation(it) }.getOrNull() }
            .maxByOrNull { it.time }
            ?.let { fix = it.live() }
        for (p in providers) {
            runCatching { lm.requestLocationUpdates(p, 5_000L, 20f, listener, android.os.Looper.getMainLooper()) }
        }
        onDispose { runCatching { lm.removeUpdates(listener) } }
    }
    return fix
}

/** Its age counts from when it was measured, on the clock that never jumps. */
private fun android.location.Location.live() = app.ancienttrees.feed.LiveFix(
    Here(latitude, longitude),
    app.ancienttrees.feed.CollectRules.exact(
        if (hasAccuracy()) accuracy else null,
        (android.os.SystemClock.elapsedRealtimeNanos() - elapsedRealtimeNanos) / 1_000_000,
    ),
)

private val LOCATION = arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION)

private fun locationGranted(context: Context) = LOCATION.any {
    ContextCompat.checkSelfPermission(context, it) == PackageManager.PERMISSION_GRANTED
}

@Composable
private fun App(link: Uri?, onLinkRead: () -> Unit, launch: LaunchArgs = LaunchArgs.NONE) {
    val context = LocalContext.current
    val store = remember { CatalogueStore(context.applicationContext) }
    var catalogue by remember { mutableStateOf<Catalogue?>(null) }
    var catalogueBroken by remember { mutableStateOf(false) }
    // A place, species or tree a tree page sends to the map.
    var go by remember { mutableStateOf<Pair<Long, SearchHit>?>(null) }
    // THE TABS AND THEIR STACKS (Pages.kt, ContentView.swift's three paths).
    // Saveable: when Android ended the app in the background, the person comes back
    // to the tab and the pages they left (Pages.kt navSaver, 2026-12-07).
    val firstTab = if (launch.tab == 1 || launch.tab == 2 || launch.tab == app.ancienttrees.ui.Feed.TAB) launch.tab!! else 0
    val nav = androidx.compose.runtime.saveable.rememberSaveable(saver = app.ancienttrees.ui.navSaver(firstTab)) { app.ancienttrees.ui.Nav(firstTab) }
    fun openTree(t: Tree) = nav.push(app.ancienttrees.ui.Page.TreePage(t.id))
    // A pin's card grows into its tree's page on the map (ui/TreeRise.kt).
    val rise = remember { app.ancienttrees.ui.TreeRise() }
    /** A place on the map: the map's stack empties and the map tab shows (navigator.searchOnMap). */
    // A PLACE LINK ON A PAGE IN ANOTHER TAB goes to the map, and back comes home to
    // that page, as Android's back follows where you came from (the user walk,
    // 2026-11-17: a Discover tree's "Baarn", then back cleared Baarn and the next
    // back left the app).
    var cameFrom by remember { mutableStateOf<Int?>(null) }
    fun goOnMap(hit: SearchHit) {
        // From a tab's own root too (walk 1 on build 8: a city from Discover, then Back
        // twice left the app instead of coming home to Discover).
        cameFrom = if (nav.tab != 0) nav.tab else null
        nav.clear(0)
        nav.tab = 0
        go = System.nanoTime() to hit
    }
    var here by remember { mutableStateOf<Here?>(launch.at?.let { Here(it.first, it.second) }) }
    val scope = rememberCoroutineScope()
    val account = remember { Account(context.applicationContext) }
    val saves = remember { Saves(account) }
    // My trees' server half (account/MyTrees.kt): your own finds, tips and profile, memory only.
    val myTrees = remember { app.ancienttrees.account.MyTrees(account) }
    // What is on its way to the account (account/PhotoSends.kt): the payoff shows it, and it
    // tries again when the connection or the app comes back.
    val sends = app.ancienttrees.account.PhotoSends.shared
    val waitingText = androidx.compose.ui.res.stringResource(R.string.cf_waiting)
    androidx.compose.runtime.DisposableEffect(account) {
        app.ancienttrees.account.PhotoSends.account = account
        sends.landed = { scope.launch { myTrees.load(force = true) } }
        myTrees.onRemoved = { sends.removed(it) }
        val stop = app.ancienttrees.account.Connection.watch(context.applicationContext)
        onDispose { stop() }
    }
    val online = app.ancienttrees.account.Connection.back
    LaunchedEffect(online) { if (online > 0) sends.retry() }
    LaunchedEffect(account.state is SignIn.SignedOut) {
        if (account.state is SignIn.SignedOut) { sends.forget(); app.ancienttrees.account.LargePhotos.forget() }
    }
    LaunchedEffect(account.state is SignIn.SignedIn, app.ancienttrees.ui.AppSwitches.largePhotos, online) {
        app.ancienttrees.account.LargePhotos.refresh(context, account)
    }
    // Which of our trees this phone has, in the same frame as the catalogue itself:
    // a tree of yours goes from your pin to ours with no moment without either.
    val mappedIds = remember(catalogue) { catalogue?.byId?.keys }
    androidx.compose.runtime.SideEffect { if (myTrees.mapped !== mappedIds) myTrees.mapped = mappedIds }
    // The tree just saved, its card over your trees; each one opens them afresh, at full height.
    var savedTree by remember { mutableStateOf<Collector.Draft?>(null) }
    var savedRound by remember { mutableIntStateOf(0) }
    var myLane by remember { mutableStateOf(if (launch.laneWant) app.ancienttrees.ui.TreesLane.WANT else app.ancienttrees.ui.TreesLane.SEEN) }
    // The tree page's thumb and reports (WorthIt.swift): memory only.
    val votes = remember { app.ancienttrees.account.MyVotes() }
    val counts = remember { app.ancienttrees.account.VoteCounts() }
    // A species page (Species.swift), pushed on the stack you are on.
    // The pin map (PlacePin.swift) and the species chooser (SpeciesChooser.swift) over a tree page.
    var placing by remember { mutableStateOf<Tree?>(null) }
    var choosingSpeciesFor by remember { mutableStateOf<Tree?>(null) }
    fun openSpecies(name: String) = nav.push(app.ancienttrees.ui.Page.Species(name))
    // What somebody was doing when they were asked to sign in, finished when
    // they land ("device" in data/cross-device.json: a pending intent; held in
    // memory only here).
    var pendingHeart by remember { mutableStateOf<Tree?>(null) }
    var pendingAfterSignIn by remember { mutableStateOf<(() -> Unit)?>(null) }
    var asking by remember { mutableStateOf(false) }
    var showAccount by remember { mutableStateOf(false) }

    val signedIn = account.state is SignIn.SignedIn
    // SIGN-IN AND PROFILE (ProfilePages.kt): settings, people, a person, the editor.
    val profiles = remember { app.ancienttrees.account.Profiles(launch.args) }
    // The profile's country, so a pin map with no fix opens on it (ui/PinStart, 2026-11-29).
    LaunchedEffect(profiles.myCountry) { app.ancienttrees.ui.PinStart.profileCountry = profiles.myCountry }
    val moderation = remember { app.ancienttrees.ui.Moderation() }
    val routes = remember { app.ancienttrees.ui.ProfileRoutes(launch.args, nav) }
    routes.me = { account.session?.userId }
    var signInReason by remember { mutableStateOf<app.ancienttrees.ui.SignInReason?>(null) }
    var recovering by remember { mutableStateOf("-refused" in launch.args) }
    // THE REVIEW ASK (ui/ReviewAsk.kt): trees looked at, asked at a pause, drawn at the root.
    val review = remember { app.ancienttrees.ui.ReviewPrompt.on(context, launch.args) }
    var feedbackFromReview by remember { mutableStateOf(false) }
    var hadTreeOpen by remember { mutableStateOf(false) }
    // The early-adopter tag on My trees: the server's created_at against the feed's cutoff
    // (EarlyAdopter.swift); -earlyadopter and -earlyadoptersheet draw it for the sweep.
    var earlyAdopter by remember { mutableStateOf("-earlyadopter" in launch.args || "-earlyadoptersheet" in launch.args) }
    // The sweep's -signed-in stand-in draws the signed-in screens; nothing is sent without a real session.
    val shownSignedIn = signedIn || launch.signedIn
    val myId = account.session?.userId ?: if (launch.signedIn) "00000000-0000-0000-0000-000000000000" else null
    val myEmail = (account.state as? SignIn.SignedIn)?.email ?: if (launch.signedIn) "test@ancienttrees.app" else null
    // COLLECT: sign in before the camera, never after the photograph (the
    // iPhone's rule, 2026-10-12). The photograph is proof of presence, so the
    // camera is the only way in; where the phone stood goes with it.
    var pendingCollect by remember { mutableStateOf<Tree?>(null) }
    var collecting by remember { mutableStateOf<Tree?>(null) }
    var collectFailed by remember { mutableStateOf(false) }
    // THE COLLECT FLOW (CollectSheet.kt), and a tree only you have being added.
    var collectStart by remember { mutableStateOf<app.ancienttrees.ui.CollectStart?>(null) }
    var draft by remember { mutableStateOf<Collector.Draft?>(null) }
    val shot = remember { Collector.shotFile(context.cacheDir) }
    // The library: the flow reads the photograph's own place and date. EVERY gallery
    // pick goes through this one launcher, and what it is for is kept in Android's
    // saved state (PendingPick.kt, 2026-12-13): the gallery is another app, and a
    // photo chosen while Android ended ours was dropped, its sheet and its tree gone.
    var choosing by androidx.compose.runtime.saveable.rememberSaveable(stateSaver = app.ancienttrees.ui.PendingPick.saver) {
        mutableStateOf<app.ancienttrees.ui.PendingPick?>(null)
    }
    // The open add sheet that asked, when it is still there to take the photos.
    var sheetPick by remember { mutableStateOf<((List<android.net.Uri>) -> Unit)?>(null) }
    // My trees' empty state opens the camera or the library with no tree in mind
    // (Collect.swift openFlowWithPhoto, 2026-12-03).
    var addingAny by remember { mutableStateOf(false) }
    val library = app.ancienttrees.ui.rememberGalleryPick(1 + Collector.MAX_EXTRAS) { uris ->
        val pending = choosing
        val back = sheetPick
        choosing = null
        sheetPick = null
        if (uris.isEmpty() || pending == null) return@rememberGalleryPick
        if (back != null) {
            back(uris)
            return@rememberGalleryPick
        }
        scope.launch {
            val p = Collector.read(context, uris.first()) ?: return@launch
            // Each further one with the month its own file says (2026-11-20).
            val others = uris.drop(1).mapNotNull { Collector.read(context, it) }
            val more = others.mapNotNull { m -> Collector.downsized(m.raw)?.let { it to Collector.month(m.taken) } }
            collectStart = pending.start(Collector.placed(p, others), more.map { it.first }, more.map { it.second })
        }
    }
    // From a tree page's own collect sheet: the camera first, then the flow opens
    // at the photograph (TreeDetail.openFlowWithPhoto), the tree already known.
    // The camera inside the app (InAppCamera.kt), so Android never ends the app
    // behind it; "Choose a photo instead" from a refused camera goes to the library.
    val camera = app.ancienttrees.ui.rememberInAppCamera(
        onChooseInstead = {
            val t = collecting
            val any = addingAny
            collecting = null
            if (t != null || any) {
                addingAny = false
                choosing = app.ancienttrees.ui.PendingPick(about = t?.name, knownTree = t?.id)
                library()
            }
        },
    ) { ok ->
        val t = collecting
        val any = addingAny
        collecting = null
        addingAny = false
        if (!ok || (t == null && !any)) return@rememberInAppCamera
        scope.launch {
            val raw = runCatching { shot.readBytes() }.getOrNull()
            shot.delete()
            // A copy in the phone's gallery, as the iPhone keeps one in Photos (CameraRoll).
            raw?.let { app.ancienttrees.account.CameraRoll.keep(context, it) }
            val jpeg = raw?.let { Collector.downsized(it) } ?: return@launch
            collectStart = app.ancienttrees.ui.CollectStart(about = t?.name, knownTree = t?.id, shotIn = jpeg)
        }
    }
    // READ AT THE TAP, not captured: the tab bar is remembered movable content, so
    // a `signedIn` captured when it was made stayed false after the account signed
    // in, and the camera did nothing (found 2026-11-11 by the signed-in camera walk).
    fun signedInNow() = account.state is SignIn.SignedIn
    fun collectFromLibrary(t: Tree) {
        if (!signedInNow()) {
            pendingAfterSignIn = { collectFromLibrary(t) }
            asking = true
            return
        }
        choosing = app.ancienttrees.ui.PendingPick(about = t.name, knownTree = t.id)
        library()
    }
    val locationStep = app.ancienttrees.ui.rememberLocationStep()
    /** My trees' empty state: the camera or the library straight away, no tree in mind. */
    fun addAny(fromLibrary: Boolean) {
        if (!signedInNow()) {
            pendingAfterSignIn = { addAny(fromLibrary) }
            Measure.signInFrom = "my_trees"
            signInReason = app.ancienttrees.ui.SignInReason.AddTree
            asking = true
            return
        }
        if (fromLibrary) {
            choosing = app.ancienttrees.ui.PendingPick()
            library()
        } else {
            locationStep.before(launch.at != null) {
                addingAny = true
                runCatching { camera.launch(shot) }.onFailure { addingAny = false }
            }
        }
    }
    fun collect(t: Tree) {
        if (!signedInNow()) {
            pendingCollect = t
            asking = true
            return
        }
        collecting = t
        collectFailed = false
        runCatching { camera.launch(shot) }.onFailure { collecting = null }
    }

    // SIGN IN FIRST, THEN THE SHEET, and the sheet still opens after it (Hidde,
    // 2026-10-12: "first login than overlay"; ContentView.openCollect). Who is
    // signed in is the server's answer (account.state), never the phone's.
    fun openCollect(at: app.ancienttrees.feed.Here? = null) {
        if (signedInNow()) {
            collectStart = app.ancienttrees.ui.CollectStart(droppedAt = at)
        } else {
            pendingAfterSignIn = { collectStart = app.ancienttrees.ui.CollectStart(droppedAt = at) }
            Measure.signInFrom = "add_tree"
            signInReason = app.ancienttrees.ui.SignInReason.AddTree
            asking = true
        }
    }

    // THE ONE-LINE CONFIRMATION (SnackBar.kt, the iPhone's SaveHeart.swift).
    var snack by remember { mutableStateOf<app.ancienttrees.ui.Snack?>(null) }
    val addedText = androidx.compose.ui.res.stringResource(R.string.snack_added)
    val removedText = androidx.compose.ui.res.stringResource(R.string.snack_removed)
    val uncollectedText = androidx.compose.ui.res.stringResource(R.string.uncollected)
    val mergedText = androidx.compose.ui.res.stringResource(R.string.mg_done)
    val signedInText = androidx.compose.ui.res.stringResource(R.string.snack_signed_in)

    // THE THREE HAPTICS (Motion.kt): selection on a save, success on a collect.
    val view = androidx.compose.ui.platform.LocalView.current
    val notSaved = androidx.compose.ui.res.stringResource(R.string.note_failed)
    /** The server's answer is the record: a no says so, instead of leaving "Added" standing. */
    suspend fun toggleHeart(id: String) {
        // Without signal the bookmark went back by itself under "Added to Want to visit",
        // and the tree was kept nowhere (the small-phone walk on 16, 2026-12-16).
        if (!saves.toggle(id)) snack = app.ancienttrees.ui.Snack(notSaved, icon = app.ancienttrees.ui.Sym.Info)
    }
    fun heart(t: Tree) {
        if (signedInNow()) {
            app.ancienttrees.ui.Haptics.selection(view)
            val adding = t.id !in saves.hearts
            snack = if (adding) {
                app.ancienttrees.ui.Snack(addedText, onView = {
                    // A link to a tab's own list starts at its root (ContentView openWantToVisit).
                    nav.clear(2)
                    myLane = app.ancienttrees.ui.TreesLane.WANT
                    nav.tab = 2
                })
            } else {
                // A save you can put back is not a question: removed at once, with Undo.
                app.ancienttrees.ui.Snack(removedText, onUndo = {
                    if (t.id !in saves.hearts) app.ancienttrees.ui.Haptics.selection(view)
                    scope.launch { if (t.id !in saves.hearts) toggleHeart(t.id) }
                })
            }
            // The question about hearing of this tree (Push.Why), or none after all.
            if (adding) app.ancienttrees.account.Push.did(app.ancienttrees.account.Push.Why.SAVED, t.shownName, t.city)
            else app.ancienttrees.account.Push.undid(app.ancienttrees.account.Push.Why.SAVED)
            // After the snack, so a quick no replaces it and never the other way round.
            scope.launch { toggleHeart(t.id) }
        } else {
            pendingHeart = t
            asking = true
        }
    }
    LaunchedEffect(Unit) {
        // The test account's session from an instrumented test, debug builds only.
        when {
            launch.testSession?.let { account.useTestSession(it) } == true -> Unit
            // -signed-in acts signed in, as Account.swift:207 does (debug builds only).
            launch.signedIn -> account.useStandIn()
            else -> account.restore()
        }
    }
    LaunchedEffect(Unit) { app.ancienttrees.ui.AppSwitches.refresh(launch.args) }
    // What people do, to the iPhone's PostHog project (account/Measure.kt). The
    // queue goes first, so anything stranded by a wood with no signal is filed
    // before today adds to it (ContentView's launch).
    LaunchedEffect(Unit) {
        Measure.start(context, launch.args)
        Measure.flush()
        Measure.event("app_open")
        // Earlier runs that ended badly, as the iPhone's ExitWatch reports them.
        app.ancienttrees.account.ExitWatch.report(context)
    }
    // Whether an account is signed in, and which, beside every event (Measure.swift).
    LaunchedEffect(signedIn, account.session?.userId) {
        Measure.signedIn = signedIn
        Measure.account = if (signedIn) account.session?.userId else null
    }
    // A LINK INTO THE APP: the sign-in callback, or a page of the website the app
    // has a screen for (WebLink.kt, the iPhone's ContentView.open). Read once the
    // catalogue is there, so a tree's path can be told from a city's.
    var collectionLink by remember { mutableStateOf<Pair<Long, String>?>(null) }
    var plusFromMail by remember { mutableStateOf(false) }
    LaunchedEffect(link, catalogue != null) {
        val uri = link ?: return@LaunchedEffect
        // Read first, cleared after: clearing changes this effect's key and
        // would cancel the sign-in halfway.
        if (uri.scheme == "ancienttrees" || uri.path == "/auth") {
            account.handleCallback(uri)
            onLinkRead()
            return@LaunchedEffect
        }
        val cat = catalogue ?: return@LaunchedEffect
        val target = app.ancienttrees.feed.WebLink.parse(uri, app.ancienttrees.feed.WebLink.Lookup.of(cat))
        if (target != null) app.ancienttrees.feed.WebLink.mail(uri.queryParameterNames.associateWith { n -> uri.getQueryParameter(n).orEmpty() })
            ?.let { Measure.event("mail_open", it) }
        when (target) {
            // Pushed on the stack you are on, as navigator.push does.
            is app.ancienttrees.feed.LinkTarget.TreeAt -> cat.tree(target.id)?.let {
                app.ancienttrees.ui.TreeSource.mark("link"); openTree(it)
                // The weekly mail's heart (ContentView.heartFromMail): given, never taken
                // back; signed out it asks first, then gives.
                app.ancienttrees.feed.WebLink.like(uri.queryParameterNames.associateWith { n -> uri.getQueryParameter(n).orEmpty() })?.let { photo ->
                    val give = { app.ancienttrees.ui.PhotoLikes.giveAfterSignIn(photo) { account.fresh()?.accessToken } }
                    // A cold start is still asking the server who is signed in: wait for its
                    // answer before calling anybody signed out.
                    val known = androidx.compose.runtime.snapshotFlow { account.state }.first { it !is SignIn.Checking }
                    if (known is SignIn.SignedIn) give() else {
                        signInReason = app.ancienttrees.ui.SignInReason.General; pendingAfterSignIn = give; asking = true
                    }
                }
            }
            is app.ancienttrees.feed.LinkTarget.City -> cat.trees(target.slug).firstOrNull()?.let { t ->
                goOnMap(app.ancienttrees.ui.SearchHit.City(target.slug, t.city, t.lat, t.lng))
            }
            is app.ancienttrees.feed.LinkTarget.Country -> goOnMap(app.ancienttrees.ui.SearchHit.Country(target.name))
            is app.ancienttrees.feed.LinkTarget.SpeciesAt -> openSpecies(target.name)
            is app.ancienttrees.feed.LinkTarget.Collection -> { nav.tab = 1; collectionLink = System.nanoTime() to target.slug }
            is app.ancienttrees.feed.LinkTarget.Person -> routes.openPerson(target.id)
            is app.ancienttrees.feed.LinkTarget.Map -> { nav.clear(0); nav.tab = 0 }
            // The weekly mail's two buttons. Adding waits for the server's word on who is
            // signed in, as the heart above does, so nobody signed in is asked to sign in.
            is app.ancienttrees.feed.LinkTarget.Add -> {
                androidx.compose.runtime.snapshotFlow { account.state }.first { it !is SignIn.Checking }
                openCollect()
            }
            is app.ancienttrees.feed.LinkTarget.Plus -> if (app.ancienttrees.ui.AppSwitches.plusAsk) {
                Measure.event("plus-open", mapOf("from" to "mail"))
                plusFromMail = true
            }
            // A shared tree (Route.shared): your own opens as your tree, anybody
            // else's read only (SharedTreeView.swift).
            is app.ancienttrees.feed.LinkTarget.Shared ->
                nav.push(if (myTrees.byId(target.id) != null) app.ancienttrees.ui.Page.Mine(target.id) else app.ancienttrees.ui.Page.Shared(target.id))
            null ->
                runCatching {
                    context.startActivity(Intent(Intent.ACTION_VIEW, uri).apply {
                        addCategory(Intent.CATEGORY_BROWSABLE)
                        // A browser, never this app again.
                        selector = Intent(Intent.ACTION_VIEW, Uri.parse("https://"))
                    })
                }
        }
        onLinkRead()
    }
    // A TAPPED NOTIFICATION (ContentView's PushTap). A tree that went live after this
    // phone's last look asks for the new list first; one it still cannot find lands on Activity.
    LaunchedEffect(app.ancienttrees.account.Push.tapped, catalogue != null) {
        val to = app.ancienttrees.account.Push.tapped ?: return@LaunchedEffect
        var cat = catalogue ?: return@LaunchedEffect
        fun at() = app.ancienttrees.account.Push.route(to, app.ancienttrees.feed.WebLink.Lookup.of(cat))
            .takeIf { it !is app.ancienttrees.account.Push.To.TreeAt || cat.tree(it.id) != null }
        var found = at()
        if (found == null) store.refresh(cat.version)?.let { cat = it; catalogue = it; found = at() }
        when (val f = found) {
            is app.ancienttrees.account.Push.To.TreeAt -> cat.tree(f.id)?.let { app.ancienttrees.ui.TreeSource.mark("push"); openTree(it) }
            is app.ancienttrees.account.Push.To.CityAt -> cat.trees(f.slug).first().let { t ->
                goOnMap(app.ancienttrees.ui.SearchHit.City(f.slug, t.city, t.lat, t.lng))
            }
            app.ancienttrees.account.Push.To.Add -> openCollect()
            app.ancienttrees.account.Push.To.Visitors -> nav.push(app.ancienttrees.ui.Page.Discover(app.ancienttrees.ui.DiscoverPage.Visitors))
            else -> app.ancienttrees.ui.Page.Discover(app.ancienttrees.ui.DiscoverPage.Activity).let {
                // Already open: the same page with its news, never a second one (ContentView.swift).
                if (nav.top == it) app.ancienttrees.ui.ActivityStore.show { account.fresh()?.accessToken } else nav.push(it)
            }
        }
        app.ancienttrees.account.Push.tapped = null
    }
    // "You are signed in", after the person signed in on the sheet (not after a
    // quiet restore at launch): ContentView's onChange(of: isSignedIn).
    LaunchedEffect(signedIn) {
        if (signedIn && (asking || Measure.signInAsk?.get("from") == "wall")) {
            // NOT AFTER THE WALL (Hidde, 2026-12-10, ContentView.swift): the wall
            // going away is the confirmation; the sheet's sign-in still says so.
            if (Measure.signInAsk?.get("from") != "wall")
                snack = app.ancienttrees.ui.Snack(signedInText, icon = app.ancienttrees.ui.SignedInIcon)
            // The sheet's ask, closed (SignIn.kt "signin_shown"; SignIn.swift finishIfSignedIn).
            Measure.signInAsk?.let { Measure.event("signin_done", it.toMap() + ("method" to (it["method"] ?: "?"))) }
            Measure.signInAsk = null
        }
    }
    LaunchedEffect(signedIn) {
        if (!signedIn) {
            saves.forget()
            myTrees.forget()
            app.ancienttrees.account.MailConsent.forget()
            if (!launch.signedIn) profiles.forgetLocally()
            return@LaunchedEffect
        }
        scope.launch {
            // A tick in the mail box by an account that already existed (MailConsent.kt).
            app.ancienttrees.account.MailConsent.recordPending(account)
            val t = account.fresh()?.accessToken
            profiles.load(account.session?.userId, t)
            moderation.load(account.session?.userId, t)
            if (t != null) app.ancienttrees.account.EarlyAdopter.status(t)?.let { st ->
                earlyAdopter = st.hasBadge
                if (st.hasBadge && !st.seenSheet) routes.earlyAdopterSheet = true
            }
        }
        asking = false
        saves.load()
        myTrees.load()
        pendingAfterSignIn?.let { f ->
            pendingAfterSignIn = null
            f()
        }
        pendingHeart?.let { t ->
            pendingHeart = null
            if (t.id !in saves.hearts) {
                app.ancienttrees.ui.Haptics.selection(view)
                toggleHeart(t.id)
            }
        }
        pendingCollect?.let { t ->
            pendingCollect = null
            collecting = t
            runCatching { camera.launch(shot) }.onFailure { collecting = null }
        }
    }

    // LOCATION, ASKED ON THE FIRST OPEN with no screen of ours in front of it
    // (CONVENTIONS.md, "When the location question is asked", 2026-10-14). Android
    // itself stops asking after a second no, so nothing is remembered here.
    var granted by remember { mutableStateOf(locationGranted(context)) }
    var refused by remember { mutableStateOf(false) }
    var askedAt by remember { mutableLongStateOf(0L) }
    // Android's location question is up: our notifications question waits (ui/PushHost).
    var locating by remember { mutableStateOf(false) }
    // Asked from a button (the add flow's locate arrow): an answer Android gave
    // without showing anything, after an earlier "Don't allow", opens the way to
    // Settings instead of a button that does nothing (report 2026-11-28).
    var askedFromButton by remember { mutableStateOf(false) }
    // THE FIRST TREE (feed/FirstTree.kt; ContentView.firstTree): offered on an answer to
    // the first open's own question, or on a yes given later from the map.
    val firstTree = remember { app.ancienttrees.feed.FirstTree() }
    var firstAsk by remember { mutableStateOf(false) }
    var answered by remember { mutableStateOf<Boolean?>(launch.first) }
    val ask = rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { result ->
        locating = false
        // The answer to the system's question, the moment it is given (ContentView's
        // locationManagerDidChangeAuthorization). Only an answer a person gave: after
        // a second no Android refuses without showing anything, within a few
        // milliseconds, and counting that on every launch would invent refusals.
        val yes = result.values.any { it }
        val shown = System.currentTimeMillis() - askedAt > 400
        if ((yes && !granted) || (!yes && result.isNotEmpty() && shown)) {
            Measure.event("location", mapOf("answer" to if (yes) "allowed" else "denied"))
            if (!askedFromButton && (yes || firstAsk)) answered = yes
        }
        firstAsk = false
        granted = result.values.any { it }
        val activity = context as? Activity
        refused = !granted && activity != null &&
            !ActivityCompat.shouldShowRequestPermissionRationale(activity, Manifest.permission.ACCESS_FINE_LOCATION)
        if (askedFromButton && !granted && !shown) recovering = true
        askedFromButton = false
    }
    fun askLocation() {
        locating = true
        askedAt = System.currentTimeMillis()
        ask.launch(LOCATION)
    }
    // THE COVER (HeroCover.swift, ContentView.swift): 2.4 seconds or a tap, cold
    // start only; the location question comes half a second after it has gone.
    var showingCover by remember { mutableStateOf("-no-cover" !in launch.args) }
    // THE SIGN-IN WALL (ContentView.swift `walled`, Hidde 2026-12-08): no account
    // and the switch on, nothing but the wall. -wall holds it for the sweep, -no-wall
    // lets the walks test the app behind it. Not while the stored token is still
    // being checked, so a signed-in phone never sees it flash.
    val walled = ("-wall" in launch.args || ("-no-wall" !in launch.args && app.ancienttrees.ui.AppSwitches.signInWall)) &&
        account.state !is SignIn.SignedIn && account.state !is SignIn.Checking
    // NO MAP UNDER THE WALL (2026-12-23): somebody new saw the cover and the wall while the
    // map was built underneath, out of sight, and that held the screen longer than anything
    // else in the start. It is built once they are through; a phone with a stored session
    // still gets it under the cover. Once there it stays, also when somebody signs out.
    var mapWanted by remember { mutableStateOf(account.remembered || launch.signedIn) }
    val pastWall = !walled && account.state !is SignIn.Checking
    androidx.compose.runtime.SideEffect {
        if (pastWall) mapWanted = true
        app.ancienttrees.account.FrameWatch.over = if (showingCover) "cover" else if (walled) "wall" else null
    }
    LaunchedEffect(Unit) {
        if (showingCover) kotlinx.coroutines.delay(2400)
        showingCover = false
    }
    // THE COVER'S PHOTOGRAPH RUNS TO EVERY EDGE (Hidde on his Samsung, 2026-11-17: "het
    // splashscreen van ons met de boomfoto" is not full screen): enableEdgeToEdge's
    // default lays a light scrim behind three-button navigation for contrast; over the
    // photograph both bars go clear with white icons, as full-bleed media does, and
    // the app's own bar style comes back with the map.
    // THE THEME CHANGES IN PLACE (configChanges="uiMode"): the app no longer restarts
    // on the Map tab when the phone goes dark at sunset (the user walk, 2026-11-17), so
    // the system bars' icons are set again here for the new theme.
    val darkNow = androidx.compose.foundation.isSystemInDarkTheme()
    var themeSeen by remember { mutableStateOf(darkNow) }
    // The app's own choice (Settings, Appearance), which may differ from the phone's.
    val appDark by androidx.compose.runtime.rememberUpdatedState(app.ancienttrees.ui.Brand.dark)
    LaunchedEffect(darkNow) {
        if (darkNow == themeSeen) return@LaunchedEffect
        themeSeen = darkNow
        (context as? androidx.activity.ComponentActivity)?.let {
            it.enableEdgeToEdge()
            app.ancienttrees.ui.systemBarIcons(it.window, appDark)
        }
    }
    LaunchedEffect(nav.tab) { if (nav.tab != 0) cameFrom = null }
    androidx.activity.compose.BackHandler(enabled = nav.tab == 0 && cameFrom != null && nav.stacks[0].isEmpty()) {
        val back = cameFrom ?: 0
        cameFrom = null
        nav.tab = back
    }
    // Over the photograph both bars go clear with white icons; afterwards the window
    // gets back EXACTLY what it had (re-running enableEdgeToEdge left the bottom bar
    // looking different, Hidde 2026-11-17: "de twee menus lopen door elkaar").
    DisposableEffect(showingCover) {
        val activity = context as? android.app.Activity
        val window = activity?.window
        if (!showingCover || window == null) return@DisposableEffect onDispose { }
        val bars = androidx.core.view.WindowCompat.getInsetsController(window, window.decorView)
        @Suppress("DEPRECATION") val navColor = window.navigationBarColor
        @Suppress("DEPRECATION") val statusColor = window.statusBarColor
        val contrast = if (android.os.Build.VERSION.SDK_INT >= 29) window.isNavigationBarContrastEnforced else false
        @Suppress("DEPRECATION") run {
            window.navigationBarColor = android.graphics.Color.TRANSPARENT
            window.statusBarColor = android.graphics.Color.TRANSPARENT
        }
        if (android.os.Build.VERSION.SDK_INT >= 29) window.isNavigationBarContrastEnforced = false
        bars.isAppearanceLightNavigationBars = false
        bars.isAppearanceLightStatusBars = false
        onDispose {
            @Suppress("DEPRECATION") run {
                window.navigationBarColor = navColor
                window.statusBarColor = statusColor
            }
            if (android.os.Build.VERSION.SDK_INT >= 29) window.isNavigationBarContrastEnforced = contrast
            // Not what was there before: that was read ahead of the theme's own answer and
            // was the phone's, so Dark in the app on a light phone kept a black clock on a
            // dark screen until the next theme change (the user walk on 16, 2026-12-16).
            app.ancienttrees.ui.systemBarIcons(window, appDark)
        }
    }
    LaunchedEffect(showingCover, walled) {
        // Behind the wall the map is not on screen: asked on the way through.
        if (showingCover || walled) return@LaunchedEffect
        kotlinx.coroutines.delay(500)
        // ASKED ONCE, as the iPhone asks only while the answer is .notDetermined: after
        // a "Don't allow" every cold start asked again (round 3, 2026-11-17). The
        // recovery sheet in Settings is the way back. A device setting, not a person's.
        val prefs = context.getSharedPreferences("device", android.content.Context.MODE_PRIVATE)
        if (!granted && launch.at == null && "-no-location-ask" !in launch.args && !prefs.getBoolean("location_asked", false)) {
            prefs.edit().putBoolean("location_asked", true).apply()
            firstAsk = true
            askLocation()
        }
    }
    // Back from Settings with location turned on.
    LifecycleEventEffect(Lifecycle.Event.ON_RESUME) { granted = locationGranted(context) }
    // COMING BACK ASKS AGAIN, as ContentView's scenePhase .active does: the server's
    // switches, a profile that never arrived, and the catalogue's version (the Tangier
    // fig, 2026-10-21: a phone keeps the app in memory for days). The launch does all
    // three already, so the first resume is skipped; refreshing guards a second ask.
    var resumedOnce by remember { mutableStateOf(false) }
    var refreshing by remember { mutableStateOf(false) }
    LifecycleEventEffect(Lifecycle.Event.ON_RESUME) {
        if (!resumedOnce) { resumedOnce = true; return@LifecycleEventEffect }
        sends.retry()
        scope.launch {
            app.ancienttrees.ui.AppSwitches.refresh(launch.args)
            app.ancienttrees.account.LargePhotos.refresh(context, account)
        }
        if (account.session != null && !profiles.meLoaded) {
            scope.launch { profiles.load(account.session?.userId, account.fresh()?.accessToken) }
        }
        val current = catalogue
        if (current != null && !refreshing) {
            refreshing = true
            scope.launch {
                try {
                    store.refresh(current.version)?.let {
                        catalogue = it
                    }
                } finally {
                    refreshing = false
                }
            }
        }
    }

    // The parity script's launch arguments: the iPhone's own (LaunchArgs.kt).
    val fixedAt = launch.at
    // Once, on the first catalogue: a refresh's newer one must not open it all again.
    // Saveable, so a restore after Android ended the app does not open them a second time.
    var launched by androidx.compose.runtime.saveable.rememberSaveable { mutableStateOf(false) }
    LaunchedEffect(catalogue != null) {
        val c = catalogue ?: return@LaunchedEffect
        if (launched) return@LaunchedEffect
        launched = true
        launch.openTree?.let { id -> c.tree(id)?.let { openTree(it) } }
        launch.openTree?.let { id -> c.tree(id) }?.let { t ->
            if (launch.placePin) placing = t
            if (launch.speciesPick) choosingSpeciesFor = t
        }
        // A city lands on the map the way a search does (ContentView: navigator.searchOnMap).
        launch.openCity?.let { slug ->
            val t = c.trees(slug).firstOrNull()
            go = System.nanoTime() to SearchHit.City(slug, t?.city ?: slug, t?.lat ?: 0.0, t?.lng ?: 0.0)
        }
        launch.openSpecies?.let { openSpecies(it) }
        launch.openCollection?.let { nav.push(app.ancienttrees.ui.Page.Discover(app.ancienttrees.ui.DiscoverPage.Collection(it))) }
        if (launch.openVisitors) nav.push(app.ancienttrees.ui.Page.Discover(app.ancienttrees.ui.DiscoverPage.Visitors))
        if (launch.signIn) {
            // The sweep's -signin is the keep-a-tree sheet, as on the iPhone.
            signInReason = app.ancienttrees.ui.SignInReason.KeepTree("")
            asking = true
        }
        if (launch.collectOpen) collectStart = app.ancienttrees.ui.CollectStart()
        // The sweep's stand-ins for an account (debug builds only, nothing sent).
        if (launch.mineDemo) myTrees.seedDemo(launch.at?.first ?: DAM_SQUARE.lat, launch.at?.second ?: DAM_SQUARE.lng, status = launch.mineStatus, of = launch.mineOf, here = launch.mineHere)
        if (launch.collectedIds.isNotEmpty() || launch.savedIds.isNotEmpty()) saves.seed(launch.collectedIds, launch.savedIds)
        launch.args.firstOrNull { it.startsWith("-approved=") }?.let { arg ->
            myTrees.demoApproved(arg.removePrefix("-approved=").split(",").filter { it.isNotEmpty() }.toSet())
        }
        launch.openMine?.let { nav.push(app.ancienttrees.ui.Page.Mine(it)) }
    }
    LaunchedEffect(Unit) {
        val started = android.os.SystemClock.elapsedRealtime()
        catalogue = app.ancienttrees.feed.CataloguePreload.await(context)
        android.util.Log.i("AncientTrees", "catalogue ${catalogue?.trees?.size} trees in ${android.os.SystemClock.elapsedRealtime() - started} ms")
        store.refresh(catalogue?.version)?.let {
            catalogue = it
        }
        // Neither the copy on the phone nor the server's: say so (ContentView's loadError).
        if (catalogue == null) catalogueBroken = true
    }

    // A tree page opened counts as seen; closing it is the pause where the review ask may come.
    val topTreeId = (nav.top as? app.ancienttrees.ui.Page.TreePage)?.id
    LaunchedEffect(topTreeId) {
        val t = topTreeId
        if (t != null) {
            review.saw(t)
            hadTreeOpen = true
        } else if (hadTreeOpen && nav.stack.none { it.page is app.ancienttrees.ui.Page.TreePage }) {
            // Only once no tree page is left under you: a species page pushed from a
            // tree is moving forward, not the pause (the user walk, 2026-11-17).
            hadTreeOpen = false
            review.consider()
        }
    }
    // -directions: the which-maps-app sheet without a finger (Directions.swift).
    LaunchedEffect(Unit) {
        if ("-directions" in launch.args) app.ancienttrees.ui.DirectionsAsk.pending = app.ancienttrees.ui.DirectionsAsk.Pending(52.3676, 4.9041, null)
    }

    // WHERE YOU ARE: a live fix, kept up to date while the app is open, else
    // Dam square, the iPhone's first-launch-anywhere default (ContentView.origin).
    val live = rememberFix(granted && fixedAt == null)
    val fix = live?.here
    LaunchedEffect(fix) { fix?.let { here = it } }
    LaunchedEffect(granted, fix?.let { app.ancienttrees.account.Push.rough(it.lat, it.lng) }) {
        app.ancienttrees.account.Push.here(context, account, granted, fix?.let { it.lat to it.lng })
    }
    // A TREE OPENED (TreeDetail.swift's .task): `near` is within 25 km of the last
    // fix, yes, no or unknown, never the fix itself; a tree of your own is "own".
    fun nearOf(lat: Double, lng: Double): String =
        fix?.let { if (app.ancienttrees.feed.Geo.km(it.lat, it.lng, lat, lng) <= 25) "yes" else "no" } ?: "unknown"
    LaunchedEffect(nav.top) {
        // `from`: the page or row it was opened from (ui/TreeSource.kt, 2026-11-27).
        fun from(): String = app.ancienttrees.ui.TreeSource.take(
            app.ancienttrees.ui.TreeSource.page(nav.tab, nav.stack.map { it.page }),
        )
        when (val p = nav.top) {
            is app.ancienttrees.ui.Page.TreePage -> catalogue?.tree(p.id)?.let { t ->
                Measure.event("tree_opened", mapOf("tree" to t.id, "near" to nearOf(t.lat, t.lng), "from" to from()))
            }
            is app.ancienttrees.ui.Page.Mine -> {
                val m = myTrees.byId(p.id)
                Measure.event("tree_opened", mapOf("tree" to "own", "near" to (m?.let { nearOf(it.lat, it.lng) } ?: "unknown"), "from" to from()))
            }
            else -> Unit
        }
    }
    // The page that grew out of a pin's card counts as opened once it stands.
    LaunchedEffect(rise.standing) {
        val t = rise.tree
        if (rise.standing && t != null) {
            Measure.event("tree_opened", mapOf("tree" to t.id, "near" to nearOf(t.lat, t.lng),
                "from" to app.ancienttrees.ui.TreeSource.take(app.ancienttrees.ui.TreeSource.page(0, emptyList()))))
        }
    }
    val appLanguage = context.resources.configuration.locales[0].language
    LaunchedEffect(catalogue?.version, granted) {
        val c = catalogue ?: return@LaunchedEffect
        // While the question still has to be asked, or was refused and the map has nowhere to open.
        if (!granted || launch.first != null) firstTree.load(c, appLanguage, launch.firstFile)
    }
    LaunchedEffect(answered, catalogue != null) {
        val allowed = answered ?: return@LaunchedEffect
        val c = catalogue ?: return@LaunchedEffect
        if (launch.first != null) kotlinx.coroutines.delay(2000)
        firstTree.begin(allowed, c, appLanguage, launch.firstFile) { here }
    }
    // The country the phone's clock stands in, else Dam square.
    val origin = here ?: firstTree.home ?: DAM_SQUARE
    val located = here != null
    // THE PHOTOGRAPH ANDROID KILLED US OVER (Collector.rescueShot; report 1686,
    // "Not able to add trees"). Once per start, after the camera's own callback
    // has had its moment: a shot still in the cache was never taken in, so the
    // add flow opens with it, as if the app had never gone. It waits for the
    // server's sign-in (the camera was only open signed in) and briefly for a
    // fix, so the tree is filed where the phone stands rather than asked for.
    LaunchedEffect(Unit) {
        kotlinx.coroutines.delay(1500)
        if (!shot.exists()) return@LaunchedEffect
        kotlinx.coroutines.withTimeoutOrNull(20_000) {
            androidx.compose.runtime.snapshotFlow { signedInNow() }.first { it }
        } ?: return@LaunchedEffect
        kotlinx.coroutines.withTimeoutOrNull(8_000) {
            androidx.compose.runtime.snapshotFlow { here }.first { it != null }
        }
        if (collectStart != null || collecting != null || draft != null) return@LaunchedEffect
        val raw = Collector.rescueShot(shot) ?: return@LaunchedEffect
        app.ancienttrees.account.CameraRoll.keep(context, raw)
        val jpeg = Collector.downsized(raw) ?: return@LaunchedEffect
        collectStart = app.ancienttrees.ui.CollectStart(shotIn = jpeg)
    }
    // THE NEAR-A-TREE BANNER (NearbyBanner.kt, ContentView.checkNearby): asked about
    // every ten metres or so, never over a sheet, each tree once a session.
    var nearby by remember { mutableStateOf<app.ancienttrees.ui.Nearby?>(null) }
    var announced by remember { mutableStateOf(setOf<String>()) }
    val rootSheet = collectStart != null || asking
    val nearKey = "${(origin.lat * 10_000).toInt()}|${(origin.lng * 10_000).toInt()}|${catalogue?.version}"
    LaunchedEffect(nearKey) {
        val c = catalogue ?: return@LaunchedEffect
        if (!located || rootSheet || nearby != null) return@LaunchedEffect
        val hit = app.ancienttrees.ui.nearbyTree(c, origin, saves.collected, announced) ?: return@LaunchedEffect
        announced = announced + hit.tree.id
        nearby = hit
        // .sensoryFeedback(.impact(weight: .light), trigger: nearby?.tree.id)
        app.ancienttrees.ui.Haptics.light(view)
    }
    // Gone after eight seconds, or as soon as a sheet comes up.
    LaunchedEffect(nearby?.tree?.id) {
        if (nearby == null) return@LaunchedEffect
        kotlinx.coroutines.delay(8000)
        nearby = null
    }
    LaunchedEffect(rootSheet) { if (rootSheet) nearby = null }
    var raise by remember { mutableIntStateOf(0) }
    var searching by remember { mutableStateOf(false) }
    val trees = catalogue?.trees.orEmpty()
    // The tabs: Map, Discover (Home.swift), and My trees (Collect.swift).
    // Tapping Discover while on Discover scrolls back up (navigator.scrollToTop).
    var discoverTop by remember { mutableIntStateOf(0) }
    // And Map back to where you are, My trees back up (2026-11-22, "3 makes sense").
    var mapTop by remember { mutableIntStateOf(0) }
    var mineTop by remember { mutableIntStateOf(0) }
    var feedTop by remember { mutableIntStateOf(0) }
    var discoverSearching by remember { mutableStateOf(false) }
    // Android's back on another tab's root goes to the map (a forced difference: the iPhone has no back there).
    BackHandler(enabled = nav.tab != 0 && nav.stack.isEmpty()) { nav.tab = 0 }

    val discoverActions = DiscoverActions(
            openTree = { openTree(it) },
            openPlace = { hit -> goOnMap(hit) },
            // A species tile opens its page, as Home.swift's NavigationLink(Route.species).
            openSpecies = { name -> openSpecies(name) },
            openPerson = { id -> routes.openPerson(id) },
            showMap = { nav.tab = 0 },
            // New from visitors' See all is the Feed tab's root (2026-11-26).
            openFeed = { nav.clear(app.ancienttrees.ui.Feed.TAB); nav.tab = app.ancienttrees.ui.Feed.TAB },
            openWantToVisit = {
                nav.clear(2)
                myLane = app.ancienttrees.ui.TreesLane.WANT
                nav.tab = 2
            },
            addTree = { openCollect() },
            signIn = { then ->
                pendingAfterSignIn = then
                asking = true
            },
            searching = { discoverSearching = it },
            openPage = { nav.push(app.ancienttrees.ui.Page.Discover(it)) },
            signedIn = { account.state is SignIn.SignedIn },
            token = { account.fresh()?.accessToken },
            follow = { id, on ->
                val me = account.session?.userId
                val t = account.fresh()?.accessToken
                me != null && t != null && (if (on) profiles.follow(id, me, t) else profiles.unfollow(id, me, t))
            },
        )

    val settingsHost = app.ancienttrees.ui.SettingsHost(
        account = account,
        profiles = profiles,
        signedIn = shownSignedIn,
        email = myEmail,
        locationAllowed = granted,
        locationRefused = refused,
        askLocation = { askLocation() },
        signIn = { asking = true },
        editProfile = { routes.editProfile = true },
        openPrivacy = { routes.openPrivacy() },
        openNotifications = { routes.openNotifications() },
        signedOut = {
            routes.clear()
            // Behind the wall nothing stays open: the next account starts on the map
            // (ContentView.swift; Hidde, 2026-12-30: it landed in Settings again).
            if ("-wall" in launch.args || ("-no-wall" !in launch.args && app.ancienttrees.ui.AppSwitches.signInWall)) nav.startOver()
        },
        signInForFeedback = { signInReason = app.ancienttrees.ui.SignInReason.Feedback; asking = true },
        args = launch.args,
                )

    val peopleHost = app.ancienttrees.ui.PeopleHost(
        account = account,
        profiles = profiles,
        moderation = moderation,
        catalogue = catalogue,
        yourTrees = (saves.hearts + saves.collected).toList(),
        userId = myId,
        args = launch.args,
        signIn = { r -> signInReason = r; asking = true },
        editName = { routes.editProfile = true },
        openPerson = { routes.openPerson(it) },
        openFollowList = { id, followers -> routes.openPeople(if (followers) app.ancienttrees.ui.PeopleSource.FOLLOWERS else app.ancienttrees.ui.PeopleSource.FOLLOWING, id) },
        openStats = { id, name -> routes.openStats(id, name) },
        findPeople = { routes.openPeople(app.ancienttrees.ui.PeopleSource.SEARCH) },
        openTree = { openTree(it) },
        openPlace = { slug, name ->
            val t = catalogue?.trees(slug)?.firstOrNull()
            goOnMap(SearchHit.City(slug, name, t?.lat ?: 0.0, t?.lng ?: 0.0))
        },
        // A reader's tree on a profile opens IN THE APP, never the website (Hidde,
        // 2026-11-17: "je moet nooit naar de website sturen"): yours as your tree,
        // anybody else's read only, as a shared link does (SharedTreeView.swift).
        openShared = { id ->
            nav.push(if (myTrees.byId(id) != null) app.ancienttrees.ui.Page.Mine(id) else app.ancienttrees.ui.Page.Shared(id))
        },
        here = here,
        collected = saves.collected.toSet(),
        openSpecies = { openSpecies(it) },
        showOnMap = { goOnMap(SearchHit.OneTree(it)) },
                )

    // A TREE PAGE on any stack.
    @Composable
    fun TreePage(tree: Tree, onBack: () -> Unit = { nav.pop() }) {
        TreeDetail(
            tree = tree,
            account = account,
            signedIn = signedIn,
            fix = if (located) here else null,
            hearted = tree.id in saves.hearts,
            collected = tree.id in saves.collected,
            votes = votes,
            counts = counts,
            openPhotoAtStart = launch.photo,
            openCollectAtStart = "-collectsheet" in launch.args,
            actions = TreePageActions(
                onBack = onBack,
                onHeart = { heart(tree) },
                onCollect = { collect(tree) },
                onShare = { share(context, tree, "tree", "${tree.name}, ${tree.shownCity}.") },
                onSharePhoto = { share(context, tree, "photo", "${tree.name}, ${tree.shownCity}.") },
                onGo = { hit -> goOnMap(hit) },
                onOpenTree = { openTree(it) },
                onNeedsSignIn = { then ->
                    pendingAfterSignIn = then
                    asking = true
                },
                onCollectFromLibrary = { collectFromLibrary(tree) },
                onSpecies = { name -> openSpecies(name) },
                onFullMap = { nav.push(app.ancienttrees.ui.Page.TreeMap(tree.id)) },
                onPlacePin = { placing = tree },
                onOpenPerson = { id -> routes.openPerson(id) },
                // Your own photographs of this tree (TreeDetail.yourShots), newest first.
                ownShots = myTrees.all.filter { it.treeId == tree.id && it.photo != null },
                myTrees = myTrees,
                // Your photograph as a card beside the link (ShareCard.kt, 2026-12-18).
                onShareOwn = { shot, text ->
                    app.ancienttrees.account.Measure.event("share_tapped", mapOf("where" to "your_photo"))
                    scope.launch {
                        app.ancienttrees.ui.ShareCard.send(
                            context, shot.photo?.let { myTrees.photoBytes(it) }, tree.shownName,
                            app.ancienttrees.ui.ShareCard.place(tree.city, tree.country),
                            words = "$text ${shareLink(tree, "your_photo")}",
                        )
                    }
                },
                onDeleteOwn = { id ->
                    scope.launch { myTrees.remove(id) }
                    snack = app.ancienttrees.ui.Snack(context.getString(R.string.photo_deleted), icon = Sym.Delete)
                },
                catalogue = catalogue,
                onSuggested = { snack = app.ancienttrees.ui.Snack(context.getString(R.string.et_suggest_thanks), icon = Sym.CheckCircleFill) },
                onNoteDeleted = { undo -> snack = app.ancienttrees.ui.Snack(context.getString(R.string.note_deleted), icon = Sym.Delete, onUndo = undo, onlyWayBack = true) },
                collectedAt = saves.collectedAt[tree.id],
                // REMOVED AT ONCE, WITH UNDO (TreeDetail.uncollectWithUndo): the
                // photographs stay, Undo puts the tick back on its first day.
                onUncollect = {
                    val at = saves.collectedAt[tree.id] ?: System.currentTimeMillis()
                    scope.launch { saves.uncollect(tree.id) }
                    snack = app.ancienttrees.ui.Snack(
                        uncollectedText,
                        icon = Sym.Verified,
                        onlyWayBack = true,
                        onUndo = {
                                if (tree.id !in saves.collected) app.ancienttrees.ui.Haptics.success(view)
                                scope.launch { if (tree.id !in saves.collected) saves.recollect(tree.id, at) }
                            },
                    )
                },
                onAddPhoto = {
                    if (signedIn) {
                        collectStart = app.ancienttrees.ui.CollectStart(about = tree.name, addsPhoto = true, knownTree = tree.id)
                    } else {
                        pendingAfterSignIn = { collectStart = app.ancienttrees.ui.CollectStart(about = tree.name, addsPhoto = true, knownTree = tree.id) }
                        asking = true
                    }
                },
            ),
        )
    }

    // ONE PAGE OF ANY STACK (ContentView.destination): looked up by id at drawing time.
    @Composable
    fun PageFor(p: app.ancienttrees.ui.Page) {
        val cat = catalogue ?: return
        CompositionLocalProvider(
            LocalTreeMarks provides TreeMarks(saves.hearts, saves.collected, onSave = { heart(it) },
                signedIn = signedIn, token = { account.fresh()?.accessToken },
                signIn = { signInReason = app.ancienttrees.ui.SignInReason.General; asking = true },
                signInThen = { then -> signInReason = app.ancienttrees.ui.SignInReason.General; pendingAfterSignIn = then; asking = true }, openPerson = { routes.openPerson(it) }, myId = { account.fresh()?.userId }),
        ) {
            when (p) {
                is app.ancienttrees.ui.Page.TreePage -> cat.tree(p.id)?.let { tree -> TreePage(tree) }
                // Known by now (a newer catalogue): the full page; else the post's own.
                is app.ancienttrees.ui.Page.FeedTree -> TreePage(p.post.treeId?.let { cat.tree(it) } ?: app.ancienttrees.account.FeedPosts.stub(p.post))
                // FOLDED INTO ONE OF OURS (ContentView .mine, Sightings.fold): the page
                // becomes that tree's own page where it stands, rather than a copy of it.
                is app.ancienttrees.ui.Page.Mine -> myTrees.byId(p.id)?.treeId?.let { cat.tree(it) }?.let { TreePage(it) }
                    ?: app.ancienttrees.ui.OwnTree(
                    id = p.id,
                    mine = myTrees,
                    catalogue = cat,
                    onBack = { nav.pop() },
                    onCity = { slug, name ->
                        val t = cat.trees(slug).firstOrNull()
                        goOnMap(SearchHit.City(slug, name, t?.lat ?: 0.0, t?.lng ?: 0.0))
                    },
                    account = account.takeIf { signedIn },
                    onMerged = { t ->
                        if (t.id !in saves.collected) app.ancienttrees.ui.Haptics.success(view)
                        saves.noteCollected(t.id)
                        snack = app.ancienttrees.ui.Snack(mergedText, icon = Sym.Verified)
                    },
                )
                is app.ancienttrees.ui.Page.Species -> app.ancienttrees.ui.SpeciesScreen(
                    commonName = p.name,
                    catalogue = cat,
                    origin = origin,
                    onBack = { nav.pop() },
                    onOpen = { openTree(it) },
                )
                is app.ancienttrees.ui.Page.TreeMap -> cat.tree(p.id)?.let { tree ->
                    app.ancienttrees.ui.TreeMapPage(tree, cat, onBack = { nav.pop() }, onOpen = { openTree(it) })
                }
                is app.ancienttrees.ui.Page.Discover -> app.ancienttrees.ui.DiscoverPageScreen(p.page, cat, discoverActions, onBack = { nav.pop() })
                is app.ancienttrees.ui.Page.Shared -> app.ancienttrees.ui.SharedTreeScreen(p.id, onBack = { nav.pop() }, onFindNear = { nav.clear(0); nav.tab = 0 })
                else -> if (p.isProfile) app.ancienttrees.ui.ProfilePageScreen(p, routes, settingsHost, peopleHost)
            }
        }
    }

    // Where the map's list stands: at its count bar the map takes the screen and
    // the tab bar steps away (Navigator.mapTakesScreen, build 42).
    var mapStop by remember { mutableStateOf(app.ancienttrees.ui.SheetHeight.PEEK) }
    // The layer each tab's root draws into, for the tab bar's glass (Glass.kt).
    // MY TREES IS READ AGAIN EVERY TIME IT OPENS (Hidde, 2026-11-17: a tree he removed
    // stayed in the overview; the account was read at sign-in and at most every ten
    // minutes after). The tab is where you look at what you have, so it asks the
    // server each time it comes to the front.
    suspend fun readMine() {
        saves.load()
        myTrees.load(force = true)
        // Collect.swift's task: a profile that never arrived is asked for again,
        // and the early-adopter badge is read with the rest.
        if (!profiles.meLoaded) profiles.load(account.session?.userId, account.fresh()?.accessToken)
    }
    LaunchedEffect(nav.tab) {
        if (nav.tab == 2 && account.session != null) {
            readMine()
            // NO SIGNAL WHEN IT OPENED: asked again while you look at it, so the trees
            // come by themselves when the signal does (the walk on 16, 2026-12-16).
            while ((myTrees.missed || saves.missed) && account.session != null) {
                kotlinx.coroutines.delay(8_000)
                val onScreen = (context as? androidx.activity.ComponentActivity)?.lifecycle?.currentState?.isAtLeast(androidx.lifecycle.Lifecycle.State.STARTED) ?: true
                if (onScreen) readMine()
            }
            val t = account.fresh()?.accessToken
            if (t != null && "-earlyadopter" !in launch.args && "-earlyadoptersheet" !in launch.args) {
                app.ancienttrees.account.EarlyAdopter.status(t)?.let { st -> earlyAdopter = st.hasBadge }
            }
        }
    }
    val barGlass = dev.chrisbanes.haze.rememberHazeState()
    // THE BAR, drawn on the root of the tab on screen, so a pushed page slides
    // over it. Movable, so moving it from one tab's root to the next keeps its
    // pill sliding between them (TabBar.swift).
    val bar = remember {
        androidx.compose.runtime.movableContentOf {
            // A search hides the bar only on its own tab: Discover's search stays open
            // behind a place it sent to the map, and the map was left with no menu
            // (Hidde on his Samsung, 2026-11-17: "opeens geen menu meer").
            if (placing == null && !(searching && nav.tab == 0) && !(discoverSearching && nav.tab == 1) && draft == null) {
                Box(Modifier.fillMaxSize(), contentAlignment = Alignment.BottomCenter) {
                    // .transition(.move(edge: .bottom).combined(with: .opacity)), .spring(duration: 0.28)
                    androidx.compose.animation.AnimatedVisibility(
                        visible = !(nav.tab == 0 && mapStop == app.ancienttrees.ui.SheetHeight.BAR),
                        enter = androidx.compose.animation.slideInVertically(androidx.compose.animation.core.spring(1f, 503f)) { it } +
                            androidx.compose.animation.fadeIn(androidx.compose.animation.core.spring(1f, 503f)),
                        exit = androidx.compose.animation.slideOutVertically(androidx.compose.animation.core.spring(1f, 503f)) { it } +
                            androidx.compose.animation.fadeOut(androidx.compose.animation.core.spring(1f, 503f)),
                    ) {
                    CompositionLocalProvider(app.ancienttrees.ui.LocalBarGlass provides barGlass) {
                    TabBar(
                        selected = nav.tab,
                        select = { i ->
                            if (i in 0..2 || i == app.ancienttrees.ui.Feed.TAB) {
                                // ONLY A REAL SWITCH: tapping the tab you are on is another action (ContentView).
                                if (i != nav.tab) {
                                    Measure.tab = mapOf(0 to "Map", 1 to "Discover", 2 to "My trees", app.ancienttrees.ui.Feed.TAB to "Feed")[i] ?: "$i"
                                    Measure.event("tab", mapOf("tab" to Measure.tab))
                                }
                                if (i == nav.tab) {
                                    // The tab you are on: back to its root, and on the root, to the
                                    // top (ContentView.tabSelection).
                                    if (nav.stack.isNotEmpty()) nav.clear(i) else if (i == 1) discoverTop++ else if (i == 0) mapTop++ else if (i == 2) mineTop++ else if (i == app.ancienttrees.ui.Feed.TAB) feedTop++
                                } else {
                                    nav.tab = i
                                }
                            }
                        },
                        collect = { openCollect() },
                    )
                    }
                    }
                }
            }
        }
    }
    @Composable
    fun Bar() = bar()

    // A tab is composed from the first time it is shown, and stays (TabView keeps its tabs).
    var visited by remember { mutableStateOf(setOf(nav.tab)) }
    LaunchedEffect(nav.tab) { visited = visited + nav.tab }
    // THE TAB ON SCREEN IS COMPOSED IN THE FRAME IT IS CHOSEN (Hidde's Samsung,
    // 2026-12-13: switching tabs just after signing in, while the app still loads,
    // the bottom menu flickered away). `visited` grows one frame late, after the
    // effect above; a tab opened for the first time had no root that frame, so the
    // bar, which lives on the root of the tab on screen, was nowhere until the next
    // one, a long beat on a phone busy loading. Each root below also asks nav.tab,
    // and `rooted` (tabs whose root has been laid out) says where the bar may stand.
    var rooted by remember { mutableStateOf(setOf(0)) }

    Box(Modifier.fillMaxSize()) {
        val cat = catalogue
        // NOTHING BEHIND THE WALL FOR TALKBACK EITHER (2026-12-09): the wall takes every
        // touch, but what it covers stayed in the accessibility tree, so TalkBack offered
        // the tabs and the map behind it (ContentView.swift .accessibilityHidden, the same).
        // SignInWallWalk checks it on every release check. Not reindented, to keep the diff readable.
        Box(Modifier.fillMaxSize().then(if (walled && !showingCover) Modifier.clearAndSetSemantics {} else Modifier)) {
        // THE MAP TAB: always drawn underneath, its pages only while it is the tab on screen.
        app.ancienttrees.ui.BackOnlyWhen(nav.tab == 0) {
            app.ancienttrees.ui.PageStack(
                entries = nav.stacks[0],
                active = nav.tab == 0,
                rootPlaced = true,
                onPop = { nav.pop() },
                page = { PageFor(it) },
                root = {
                    // What the floating tab bar frosts (Glass.kt).
                    Box(Modifier.fillMaxSize().glassSource(barGlass)) {
                    CompositionLocalProvider(
                        LocalTreeMarks provides TreeMarks(saves.hearts, saves.collected, onSave = { heart(it) },
                signedIn = signedIn, token = { account.fresh()?.accessToken },
                signIn = { signInReason = app.ancienttrees.ui.SignInReason.General; asking = true },
                signInThen = { then -> signInReason = app.ancienttrees.ui.SignInReason.General; pendingAfterSignIn = then; asking = true }, openPerson = { routes.openPerson(it) }, myId = { account.fresh()?.userId }),
                        app.ancienttrees.ui.LocalSearchAccount provides app.ancienttrees.ui.SearchAccount(
                            signedIn = signedIn,
                            token = { account.fresh()?.accessToken },
                            recentDemo = "-recentdemo" in launch.args,
                            peopleDemo = "-peopledemo" in launch.args,
                            addTree = { openCollect() },
                            searchPeople = { q -> profiles.searchPublic(q, account.fresh()?.accessToken) },
                            myId = { account.fresh()?.userId },
                            openPerson = { routes.openPerson(it) },
                        ),
                        app.ancienttrees.ui.LocalPlaceHost provides app.ancienttrees.ui.PlaceHost(
                            signedIn = signedIn,
                            email = (account.state as? SignIn.SignedIn)?.email,
                            // Asked at the moment of use: a sheet opened before signing in still gets the new session.
                            token = { account.fresh()?.accessToken },
                            signIn = { reason, then ->
                                signInReason = reason
                                pendingAfterSignIn = then
                                asking = true
                            },
                            openPerson = { routes.openPerson(it) },
                            myPlaces = profiles.myPlaces.map { it.placeName },
                        ),
                    ) {
                        if (mapWanted || pastWall) MapTab(
                            catalogue = catalogue,
                            // Another tab in front covers it too: the map stays alive behind it.
                            covered = nav.tab != 0 || nav.stacks[0].isNotEmpty() || cameFrom != null,
                            origin = origin,
                            located = located,
                            granted = granted,
                            locationRefused = refused,
                            signedIn = signedIn,
                            launch = MapLaunch(sheet = launch.sheet, select = launch.select, search = launch.search),
                            showDot = granted && fixedAt == null,
                            // After a no, the recovery sheet first (PermissionRecovery.swift), then Settings.
                            onUseMyLocation = { if (refused) recovering = true else askLocation() },
                            first = firstTree.offer,
                            atHome = here == null && firstTree.home != null,
                            inFront = nav.tab == 0 && nav.stacks[0].isEmpty() && cameFrom == null && !rootSheet && !walled && !showingCover,
                            onNeedsSignIn = { then ->
                                pendingAfterSignIn = then
                                asking = true
                            },
                            onOpen = { openTree(it) },
                            mine = if (signedIn || launch.signedIn) myTrees.yoursOnly else emptyList(),
                            minePhoto = { path -> myTrees.photoBytes(path) },
                            onMine = { id -> nav.push(app.ancienttrees.ui.Page.Mine(id)) },
                            myTrees = myTrees,
                            onCollect = { collect(it) },
                            // The deed itself, as EmptyPlace.swift's card asks for it
                            // (navigator.collectNearby); it only cleared the map before.
                            onAddTree = { openCollect() },
                            onAddTreeAt = { lat, lng -> openCollect(app.ancienttrees.feed.Here(lat, lng)) },
                            retap = mapTop,
                            onShare = { t -> share(context, t) },
                            onSearching = { searching = it },
                            onSheetStop = { mapStop = it },
                            snackShowing = snack != null,
                            raise = raise,
                            go = go,
                            rise = rise,
                        )
                        // The page a pin's card grows into, over the map and its chrome.
                        app.ancienttrees.ui.TreeRiseLayer(rise, backEnabled = nav.tab == 0 && nav.stacks[0].isEmpty()) { tree, close -> TreePage(tree, onBack = close) }
                    }
                    // Also while the catalogue loads: the other tabs' roots wait for it.
                    }
                    // The tab bar steps away while the page covers the map, and is back as it falls.
                    if ((nav.tab == 0 || catalogue == null) && !rise.covers) Bar()
                },
            )
        }
        // DISCOVER (Home.swift).
        if ((1 in visited || nav.tab == 1) && cat != null) {
            app.ancienttrees.ui.BackOnlyWhen(nav.tab == 1) {
                app.ancienttrees.ui.PageStack(
                    entries = nav.stacks[1],
                    active = nav.tab == 1,
                    onPop = { nav.pop() },
                    page = { PageFor(it) },
                    root = {
                        // What the floating tab bar frosts (Glass.kt).
                        Box(Modifier.fillMaxSize().glassSource(barGlass)) {
                        // Discover's tiles carry the bookmark and the photo heart too: without
                        // this provider they fell back to TreeMarks()'s do-nothing default and
                        // every Save on Discover was dead (ButtonWalk, 2026-11-20 to 11-22).
                        CompositionLocalProvider(
                            LocalTreeMarks provides TreeMarks(saves.hearts, saves.collected, onSave = { heart(it) },
                                signedIn = signedIn, token = { account.fresh()?.accessToken },
                                signIn = { signInReason = app.ancienttrees.ui.SignInReason.General; asking = true },
                signInThen = { then -> signInReason = app.ancienttrees.ui.SignInReason.General; pendingAfterSignIn = then; asking = true }, openPerson = { routes.openPerson(it) }, myId = { account.fresh()?.userId }),
                            // Discover's search is the map's search (Home.swift): the same
                            // account, so recent searches and people answer here too.
                            app.ancienttrees.ui.LocalSearchAccount provides app.ancienttrees.ui.SearchAccount(
                                signedIn = signedIn,
                                token = { account.fresh()?.accessToken },
                                recentDemo = "-recentdemo" in launch.args,
                            peopleDemo = "-peopledemo" in launch.args,
                                addTree = { openCollect() },
                                searchPeople = { q -> profiles.searchPublic(q, account.fresh()?.accessToken) },
                                myId = { account.fresh()?.userId },
                                openPerson = { routes.openPerson(it) },
                            ),
                        ) {
                        DiscoverScreen(
                            holdLoading = launch.discoverLoading,
                            catalogue = cat,
                            origin = origin,
                            located = located,
                            signedIn = signedIn,
                            email = (account.state as? SignIn.SignedIn)?.email,
                            wantToVisit = saves.hearts,
                            // Asked at the moment of use: a sheet opened before signing in still gets the new session.
                            token = { account.fresh()?.accessToken },
                            refresh = { store.refresh(catalogue?.version)?.let { catalogue = it } },
                            scrollToTop = discoverTop,
                            discoverTo = launch.args.firstOrNull { it.startsWith("-discoverto=") }?.removePrefix("-discoverto="),
                            openCollection = collectionLink,
                            // No ambassador row for a place you already look after (Home.swift).
                            myPlaces = profiles.myPlaces.map { it.placeName },
                            covered = nav.stacks[1].isNotEmpty(),
                            act = discoverActions,
                        )
                        }
                        }
                        SideEffect { if (1 !in rooted) rooted = rooted + 1 }
                        if (nav.tab == 1 && 1 in rooted) Bar()
                    },
                )
            }
        }
        // MY TREES (Collect.swift). The gear opens Settings, your face the profile
        // editor, the person-with-a-plus Find people, the counts the follow lists.
        if ((2 in visited || nav.tab == 2) && cat != null) {
            val mtSignedIn = signedIn || launch.signedIn
            app.ancienttrees.ui.BackOnlyWhen(nav.tab == 2) {
                app.ancienttrees.ui.PageStack(
                    entries = nav.stacks[2],
                    active = nav.tab == 2,
                    onPop = { nav.pop() },
                    page = { PageFor(it) },
                    root = {
                        // What the floating tab bar frosts (Glass.kt).
                        Box(Modifier.fillMaxSize().glassSource(barGlass)) {
                        CompositionLocalProvider(
                            LocalTreeMarks provides TreeMarks(saves.hearts, saves.collected, onSave = { heart(it) },
                signedIn = signedIn, token = { account.fresh()?.accessToken },
                signIn = { signInReason = app.ancienttrees.ui.SignInReason.General; asking = true },
                signInThen = { then -> signInReason = app.ancienttrees.ui.SignInReason.General; pendingAfterSignIn = then; asking = true }, openPerson = { routes.openPerson(it) }, myId = { account.fresh()?.userId }),
                            app.ancienttrees.ui.LocalMyHeader provides app.ancienttrees.ui.MyHeader(
                                profiles = profiles,
                                earlyAdopter = earlyAdopter,
                                openPlace = { slug, name ->
                                    val t = cat.trees(slug).firstOrNull()
                                    goOnMap(SearchHit.City(slug, name, t?.lat ?: 0.0, t?.lng ?: 0.0))
                                },
                            ),
                        ) {
                            androidx.compose.runtime.key(myLane, savedRound) {
                                app.ancienttrees.ui.MyTreesScreen(
                                    scrollTop = mineTop,
                                    catalogue = cat,
                                    origin = origin,
                                    located = located,
                                    granted = granted,
                                    signedIn = mtSignedIn,
                                    email = myEmail,
                                    saves = saves,
                                    mine = myTrees,
                                    initialSheet = if (launch.sheetFull || (savedRound > 0 && myLane == app.ancienttrees.ui.TreesLane.SEEN)) app.ancienttrees.ui.SheetHeight.FULL else app.ancienttrees.ui.SheetHeight.HALF,
                                    initialLane = myLane,
                                    onUseMyLocation = { if (refused) recovering = true else askLocation() },
                                    active = nav.tab == 2,
                                    covered = nav.tab != 2 || nav.stacks[2].isNotEmpty(),
                                    actions = app.ancienttrees.ui.MyTreesActions(
                                        openTree = { openTree(it) },
                                        openMine = { nav.push(app.ancienttrees.ui.Page.Mine(it)) },
                                        signIn = { asking = true },
                                        settings = { routes.openSettings() },
                                        editProfile = { if (mtSignedIn) routes.editProfile = true else asking = true },
                                        findPeople = { routes.openPeople(app.ancienttrees.ui.PeopleSource.SEARCH) },
                                        followList = { f -> routes.openPeople(if (f) app.ancienttrees.ui.PeopleSource.FOLLOWERS else app.ancienttrees.ui.PeopleSource.FOLLOWING) },
                                        showMap = { nav.tab = 0 },
                                        addPhoto = { lib -> addAny(lib) },
                                        addTree = { openCollect() },
                                        reload = { scope.launch { readMine() } },
                                        stats = { myId?.let { app.ancienttrees.ui.StatsRow(peopleHost, it, "") } },
                                        bell = {
                                            if (mtSignedIn) app.ancienttrees.ui.ActivityBell({ account.fresh()?.accessToken }) {
                                                nav.push(app.ancienttrees.ui.Page.Discover(app.ancienttrees.ui.DiscoverPage.Activity))
                                            }
                                        },
                                    ),
                                )
                            }
                        }
                        }
                        SideEffect { if (2 !in rooted) rooted = rooted + 2 }
                        if (nav.tab == 2 && 2 in rooted) Bar()
                    },
                )
            }
        }
        // THE FEED (Feed.swift, 2026-11-26): every post from the server's feed().
        if ((app.ancienttrees.ui.Feed.TAB in visited || nav.tab == app.ancienttrees.ui.Feed.TAB) && cat != null) {
            val feedTab = app.ancienttrees.ui.Feed.TAB
            app.ancienttrees.ui.BackOnlyWhen(nav.tab == feedTab) {
                app.ancienttrees.ui.PageStack(
                    entries = nav.stacks[feedTab],
                    active = nav.tab == feedTab,
                    onPop = { nav.pop() },
                    page = { PageFor(it) },
                    root = {
                        Box(Modifier.fillMaxSize().glassSource(barGlass)) {
                        CompositionLocalProvider(
                            LocalTreeMarks provides TreeMarks(saves.hearts, saves.collected, onSave = { heart(it) },
                                signedIn = signedIn, token = { account.fresh()?.accessToken },
                                signIn = { signInReason = app.ancienttrees.ui.SignInReason.General; asking = true },
                signInThen = { then -> signInReason = app.ancienttrees.ui.SignInReason.General; pendingAfterSignIn = then; asking = true }, openPerson = { routes.openPerson(it) }),
                        ) {
                            app.ancienttrees.ui.FeedScreen(
                                catalogue = cat,
                                origin = origin.lat to origin.lng,
                                located = located,
                                signedIn = signedIn,
                                scrollTop = feedTop,
                                feedTo = launch.args.firstOrNull { it.startsWith("-feedto=") }?.removePrefix("-feedto=")?.toIntOrNull(),
                                startBig = "-feedbig" in launch.args,
                                host = app.ancienttrees.ui.FeedHost(
                                    signedIn = { account.state is SignIn.SignedIn },
                                    token = { account.fresh()?.accessToken },
                                    myId = { account.session?.userId },
                                    followingIds = { me, t -> profiles.followingIds(me, t) },
                                    signIn = { then ->
                                        pendingAfterSignIn = then
                                        asking = true
                                    },
                                    openPerson = { routes.openPerson(it) },
                                    openTree = { openTree(it) },
                                    openPost = { nav.push(app.ancienttrees.ui.Page.FeedTree(it)) },
                                    openShared = { nav.push(app.ancienttrees.ui.Page.Shared(it)) },
                                    findPeople = { routes.openPeople(app.ancienttrees.ui.PeopleSource.SEARCH) },
                                    bell = {
                                        app.ancienttrees.ui.ActivityBell({ account.fresh()?.accessToken }) {
                                            nav.push(app.ancienttrees.ui.Page.Discover(app.ancienttrees.ui.DiscoverPage.Activity))
                                        }
                                    },
                                    // People you may know (FeedPeople.swift): Find people's own
                                    // suggestions, the most active public photographers, nobody you follow.
                                    // Skip stays empty (2026-12-14): the server leaves out whom you follow
                                    // itself and answers nothing once skip holds 30 (FeedPeople.swift warm).
                                    suggestions = { following ->
                                        val me = account.session?.userId
                                        if (me == null) emptyList()
                                        else if (app.ancienttrees.account.DemoPeople.on(launch.args)) app.ancienttrees.account.DemoPeople.suggestions.map {
                                            it.profile to (if (it.ambassador) context.getString(R.string.people_ambassador_of, PlaceShown.name(it.place))
                                                else context.getString(R.string.people_photographed_n, it.count ?: 0, PlaceShown.name(it.place)))
                                        }
                                        else profiles.morePhotographers(emptyList(), 12,account.fresh()?.accessToken).orEmpty()
                                            .filter { it.userId != me && it.displayName.isNotEmpty() && it.userId.lowercase() !in following }
                                            .map { app.ancienttrees.account.Profiles.Profile(it.userId, it.displayName, it.avatarUrl) to
                                                (if (it.trees == 1) context.getString(R.string.people_photographed_any_1)
                                                 else context.getString(R.string.people_photographed_any_n, it.trees)) }
                                    },
                                    follow = { id, on ->
                                        val me = account.session?.userId
                                        val t = account.fresh()?.accessToken
                                        if (app.ancienttrees.account.DemoPeople.on(launch.args)) true
                                        else me != null && t != null && (if (on) profiles.follow(id, me, t) else profiles.unfollow(id, me, t))
                                    },
                                    share = { t -> share(context, t, from = "feed") },
                                    askLocation = { if (refused) recovering = true else askLocation() },
                                ),
                            )
                        }
                        }
                        SideEffect { if (feedTab !in rooted) rooted = rooted + feedTab }
                        if (nav.tab == feedTab && feedTab in rooted) Bar()
                    },
                )
            }
        }
        // The frame a tab's root is first laid out, the bar stands here instead: that
        // root is measured in its own pass (PageStack's BoxWithConstraints), so the bar
        // could not move into it in the same frame and was on no tab at all.
        if (cat != null && nav.tab != 0 && nav.tab !in rooted) Bar()
        app.ancienttrees.ui.ProfileSheets(
            routes = routes,
            settings = settingsHost,
            onEarlyAdopterSeen = {
                scope.launch { account.fresh()?.accessToken?.let { app.ancienttrees.account.EarlyAdopter.markSeen(it) } }
            },
        )
        placing?.let { t ->
            app.ancienttrees.ui.PlacePin(
                tree = t,
                account = account,
                signedIn = signedIn,
                onNeedsSignIn = { then ->
                    signInReason = app.ancienttrees.ui.SignInReason.Feedback
                    pendingAfterSignIn = then
                    asking = true
                },
                onDismiss = { placing = null },
            )
        }
        choosingSpeciesFor?.let { t ->
            if (cat != null) {
                // Only your own tree takes a name from it (OwnTree.kt); here it is the sweep's look.
                val near = remember(t.id) {
                    cat.trees.filter { app.ancienttrees.feed.Geo.km(t.lat, t.lng, it.lat, it.lng) < 3 && it.commonName.isNotEmpty() }
                        .map { it.commonName }.distinct()
                }
                app.ancienttrees.ui.SpeciesChooser(
                    catalogue = cat,
                    nearby = near,
                    current = t.commonName,
                    onPick = { },
                    onClose = { choosingSpeciesFor = null },
                )
            }
        }
        // Every root sheet slides down when its state goes, however it goes (Sheet.kt Lingering).
        app.ancienttrees.ui.LingeringIf(recovering) {
            app.ancienttrees.ui.PermissionRecovery(app.ancienttrees.ui.Permission.LOCATION, onDismiss = { recovering = false })
        }
        app.ancienttrees.ui.LingeringIf(asking && !signedIn) {
            SignInSheet(
                account,
                reason = signInReason ?: (pendingHeart ?: pendingCollect)?.name?.let { app.ancienttrees.ui.SignInReason.KeepTree(it) }
                    ?: app.ancienttrees.ui.SignInReason.General,
                onDismiss = { asking = false; signInReason = null; pendingHeart = null; pendingCollect = null; pendingAfterSignIn = null },
            )
        }
        run {
            val n = nearby
            val onItsPage = n != null && nav.top == app.ancienttrees.ui.Page.TreePage(n.tree.id)
            app.ancienttrees.ui.NearbyBanner(
                shown = n,
                onItsPage = onItsPage,
                open = {
                    nearby = null
                    if (n != null) {
                        // Already reading it: the tap is the page's own Collect, not the page again.
                        if (onItsPage) {
                            val start = app.ancienttrees.ui.CollectStart(about = n.tree.name, addsPhoto = true, knownTree = n.tree.id)
                            if (signedIn) collectStart = start else { pendingAfterSignIn = { collectStart = start }; asking = true }
                        } else {
                            app.ancienttrees.ui.TreeSource.mark("nearby")
                            openTree(n.tree)
                        }
                    }
                },
                dismiss = { nearby = null },
                modifier = Modifier.align(Alignment.TopCenter),
            )
        }
        app.ancienttrees.ui.SnackBar(
            snack = snack,
            // Above the floating bar on a tab's root, just above the action bar on a tree page.
            lift = when {
                nav.top is app.ancienttrees.ui.Page.TreePage -> androidx.compose.ui.unit.Dp(96f)
                // Where the Map pill stood (RootSnackLift).
                nav.tab == 0 && nav.stack.isEmpty() && mapStop == app.ancienttrees.ui.SheetHeight.FULL -> androidx.compose.ui.unit.Dp(70f)
                // The page grown out of a pin's card has a tree page's action bar.
                nav.tab == 0 && nav.stack.isEmpty() && rise.covers -> androidx.compose.ui.unit.Dp(96f)
                // Above a tapped pin's card (RootSnackLift.above).
                nav.stack.isEmpty() && app.ancienttrees.ui.pinCardHeight[nav.tab] != null -> with(androidx.compose.ui.platform.LocalDensity.current) {
                    app.ancienttrees.ui.snackLiftAbove(
                        app.ancienttrees.ui.pinCardHeight.getValue(nav.tab).toDp(),
                        under = androidx.compose.ui.unit.Dp(if (nav.tab == 0) 9f else 0f),
                    )
                }
                // 8 above the bottom bar, whose top stands 54 above the system bar
                // (measured 2026-11-30; 92 left the line floating 38 up, Hidde: "seems
                // placed weird"). Material 3: just above the navigation.
                else -> androidx.compose.ui.unit.Dp(62f)
            },
            viewLabel = androidx.compose.ui.res.stringResource(R.string.snack_view),
            undoLabel = androidx.compose.ui.res.stringResource(R.string.snack_undo),
            dismiss = { snack = null },
            modifier = Modifier.align(Alignment.BottomCenter).windowInsetsPadding(androidx.compose.foundation.layout.WindowInsets.navigationBars),
        )
        } // the app under the wall
        // THE LAUNCH LOADING SCREEN (ContentView.swift:869-895): until the catalogue is
        // read, the mark and a spinner on the app's own ground, never a bare map; after
        // six seconds a line saying it is taking too long.
        if (catalogue == null && catalogueBroken) {
            androidx.compose.foundation.layout.Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = androidx.compose.foundation.layout.Arrangement.spacedBy(10.dp, Alignment.CenterVertically),
                modifier = Modifier
                    .fillMaxSize()
                    .background(app.ancienttrees.ui.Brand.colors.ground)
                    .padding(horizontal = 40.dp)
                    .testTag("catalogue-broken"),
            ) {
                androidx.compose.material3.Icon(app.ancienttrees.ui.Sym.Info, null, tint = app.ancienttrees.ui.Brand.colors.inkSoft, modifier = Modifier.size(40.dp))
                app.ancienttrees.ui.Text(
                    androidx.compose.ui.res.stringResource(R.string.catalogue_broken),
                    fontSize = 17.sp,
                    fontWeight = androidx.compose.ui.text.font.FontWeight.SemiBold,
                    color = app.ancienttrees.ui.Brand.colors.ink,
                    textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                )
                app.ancienttrees.ui.Text(
                    androidx.compose.ui.res.stringResource(R.string.catalogue_broken_sub),
                    fontSize = 13.sp,
                    color = app.ancienttrees.ui.Brand.colors.inkSoft,
                    textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                )
            }
        } else if (catalogue == null) {
            var slowStart by remember { mutableStateOf(false) }
            // SIX SECONDS ON THIS SCREEN, not since launch (walk 1 on build 8, 2026-11-29):
            // counted from the start, the cover's 2.4 s used them up and every cold
            // start showed "This is taking longer than it should" the moment it left.
            LaunchedEffect(showingCover) {
                if (!showingCover) { kotlinx.coroutines.delay(SLOW_START_MS); slowStart = true }
            }
            androidx.compose.foundation.layout.Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = androidx.compose.foundation.layout.Arrangement.spacedBy(14.dp, Alignment.CenterVertically),
                modifier = Modifier
                    .fillMaxSize()
                    .background(app.ancienttrees.ui.Brand.colors.ground)
                    // A page restored under it (Settings, after Android ended the app) is
                    // already there: a touch on this screen is not a touch on that one.
                    .pointerInput(Unit) { awaitPointerEventScope { while (true) awaitPointerEvent().changes.forEach { it.consume() } } }
                    .testTag("launch-loading"),
            ) {
                app.ancienttrees.ui.SpeciesMark("Pedunculate Oak", app.ancienttrees.ui.Brand.colors.moss, Modifier.size(54.dp))
                // Android's own spinner shape (Airbnb's line).
                androidx.compose.material3.CircularProgressIndicator(color = app.ancienttrees.ui.Brand.colors.inkSoft, strokeWidth = 2.dp, modifier = Modifier.size(22.dp))
                if (slowStart) {
                    app.ancienttrees.ui.Text(
                        androidx.compose.ui.res.stringResource(R.string.slow_start),
                        fontSize = 13.sp,
                        color = app.ancienttrees.ui.Brand.colors.inkSoft,
                        textAlign = androidx.compose.ui.text.style.TextAlign.Center,
                        modifier = Modifier.padding(horizontal = 40.dp),
                    )
                }
            }
        }
        androidx.compose.animation.AnimatedVisibility(
            visible = showingCover,
            enter = androidx.compose.animation.EnterTransition.None,
            exit = androidx.compose.animation.fadeOut(androidx.compose.animation.core.tween(400)),
        ) { HeroCover { showingCover = false } }
        androidx.compose.animation.AnimatedVisibility(
            visible = walled && !showingCover,
            enter = androidx.compose.animation.fadeIn(androidx.compose.animation.core.tween(350)),
            exit = androidx.compose.animation.fadeOut(androidx.compose.animation.core.tween(350)),
        ) { app.ancienttrees.ui.SignInWall(account) }
        // The root's two questions (ContentView.swift): which maps app, and the review ask.
        app.ancienttrees.ui.DirectionsAskHost()
        app.ancienttrees.ui.PushHost(
            account, signedIn,
            signedOut = account.state !is SignIn.SignedIn && account.state !is SignIn.Checking,
            busy = collectStart != null || asking || walled || showingCover || locating,
            // A tree page is up, also under a page opened from it (ContentView.treeOpen).
            treeOpen = (nav.tab == 0 && rise.standing) || nav.stack.any {
                it.page is app.ancienttrees.ui.Page.TreePage || it.page is app.ancienttrees.ui.Page.Mine || it.page is app.ancienttrees.ui.Page.Shared
            },
            args = launch.args,
            testSession = launch.testSession != null,
        )
        app.ancienttrees.ui.ReviewAskHost(review, launch.args) { feedbackFromReview = true }
        app.ancienttrees.ui.LingeringIf(feedbackFromReview) {
            app.ancienttrees.ui.ContributeSheet(
                account, signedIn,
                onNeedsSignIn = { signInReason = app.ancienttrees.ui.SignInReason.Feedback; asking = true },
                onDismiss = { feedbackFromReview = false },
                feedbackMode = true,
            )
        }
        // "Tell us" in the weekly mail (ContentView's RootSheet.plus).
        if (plusFromMail) CompositionLocalProvider(
            app.ancienttrees.ui.LocalPlaceHost provides app.ancienttrees.ui.PlaceHost(
                signedIn = signedIn,
                email = (account.state as? SignIn.SignedIn)?.email,
                token = { account.fresh()?.accessToken },
                signIn = { reason, then ->
                    signInReason = reason
                    pendingAfterSignIn = then
                    asking = true
                },
                openPerson = { },
                myPlaces = emptyList(),
            ),
        ) {
            app.ancienttrees.ui.PlusQuestionSheet(city = "", openedFrom = "mail") { plusFromMail = false }
        }
        app.ancienttrees.ui.Lingering(collectStart) { start ->
            if (cat != null) {
                app.ancienttrees.ui.CollectSheet(
                    catalogue = cat,
                    origin = origin,
                    located = located,
                    exact = fixedAt != null || live?.exact == true,
                    host = app.ancienttrees.ui.CollectHost(
                        account = account,
                        // Your own trees within 30 m lead the list (CollectSheet.swift).
                        mine = myTrees,
                        openMine = { nav.push(app.ancienttrees.ui.Page.Mine(it)) },
                        signedIn = signedIn || launch.signedIn,
                        collected = saves.collected,
                        votes = votes,
                        counts = counts,
                        needsSignIn = { then -> pendingAfterSignIn = then; asking = true },
                        askLocation = { if (refused) recovering = true else { askedFromButton = true; askLocation() } },
                        send = { job -> scope.launch { if (!job()) collectFailed = true else myTrees.load(force = true) } },
                        sends = sends,
                        // The payoff says it itself while it is up.
                        waits = { if (collectStart == null) snack = app.ancienttrees.ui.Snack(waitingText, icon = Sym.ScheduleSemibold) },
                        ticked = { id ->
                            // A new tick is a tree seen, the strongest kind; the ask waits two
                            // seconds so the payoff card lands first (CollectSheet.swift).
                            val isNew = id !in saves.collected
                            saves.noteCollected(id)
                            if (isNew) {
                                app.ancienttrees.ui.Haptics.success(view)
                                review.saw(id)
                                scope.launch { kotlinx.coroutines.delay(2000); review.consider() }
                            }
                        },
                        openDraft = { draft = it },
                        share = { t -> share(context, t, "collect", "${t.name}, ${t.shownCity}.") },
                        pickPhotos = { pending, back ->
                            choosing = pending
                            sheetPick = back
                            library()
                        },
                    ),
                    start = start,
                    launch = launch.collect,
                    onDismiss = { collectStart = null },
                )
            }
        }
        draft?.let { d ->
            if (cat != null) androidx.compose.runtime.key(d.id) {
                app.ancienttrees.ui.DraftTree(
                    initial = d,
                    catalogue = cat,
                    onSave = { saved, city ->
                        draft = null
                        scope.launch { if (!Collector.saveDraft(account, saved, city)) collectFailed = true else myTrees.load(force = true) }
                    },
                    onDiscard = { draft = null },
                    account = account,
                    mine = myTrees,
                    // You land among your trees, the card to share over them (SavedTree.kt;
                    // ContentView savedTree).
                    onSaved = { d ->
                        draft = null
                        nav.clear(2)
                        myLane = app.ancienttrees.ui.TreesLane.SEEN
                        savedRound++
                        nav.tab = 2
                        savedTree = d
                    },
                    onCity = { slug, name ->
                        val t = cat.trees(slug).firstOrNull()
                        draft = null
                        goOnMap(SearchHit.City(slug, name, t?.lat ?: 0.0, t?.lng ?: 0.0))
                    },
                )
            }
        }
        if (cat != null) savedTree?.let { d ->
            app.ancienttrees.ui.SavedTreeSheet(d, cat, onDone = { savedTree = null }, onShare = {
                scope.launch { if (!app.ancienttrees.ui.shareSaved(context, d, myTrees, cat)) collectFailed = true }
            })
        }
        app.ancienttrees.ui.LingeringIf(collectFailed) { CollectFailedSheet(onDismiss = { collectFailed = false }) }
        app.ancienttrees.ui.LingeringIf(showAccount && signedIn) {
            val byId = remember(trees) { trees.associateBy { it.id } }
            AccountSheet(
                account,
                hearted = saves.hearts.mapNotNull { byId[it] }.sortedBy { it.name },
                collected = saves.collected.mapNotNull { byId[it] }.sortedBy { it.name },
                onOpen = { showAccount = false; openTree(it) },
                onDismiss = { showAccount = false },
            )
        }
    }
}
