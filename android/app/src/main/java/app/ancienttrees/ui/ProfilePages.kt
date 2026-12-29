// Where the profile screens open: Settings, Privacy settings, Find people and
// the follow lists, a person's profile, and the sheets over them (the profile
// editor, the early-adopter sheet). One small stack, as the iPhone's Navigator
// pushes Route.settings, .findPeople, .followList and .person.
//
// My trees (Collect.swift, its own session) opens these from its header: the
// gear -> openSettings(), your face -> editProfile = true, the person-with-a-plus
// -> openPeople(SEARCH), the follow counts -> openPeople(FOLLOWERS/FOLLOWING).
// The launch arguments are the sweep's (SweepFrames.swift): -settings, -privacy,
// -signoutask, -people, -profile-edit, -earlyadoptersheet.

package app.ancienttrees.ui

import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue

class ProfileRoutes(args: List<String>, private val nav: Nav) {
    var editProfile by mutableStateOf("-profile-edit" in args)
    var earlyAdopterSheet by mutableStateOf("-earlyadoptersheet" in args)
    /** -avatar-crop: the editor opens on Move and Scale, over one of our own photographs (AvatarCropWalk). */
    val avatarCrop = "-avatar-crop" in args
    /** -signoutask: Settings opens with its sign-out question up. */
    val askSignOut = "-signoutask" in args

    init {
        if ("-settings" in args) nav.push(Page.Settings)
        if ("-privacy" in args) {
            if (nav.top != Page.Settings) nav.push(Page.Settings)
            nav.push(Page.Privacy)
        }
        if ("-notifications" in args) {
            if (nav.top != Page.Settings) nav.push(Page.Settings)
            nav.push(Page.Notifications)
        }
        if ("-people" in args) nav.push(Page.People(PeopleSource.SEARCH))
        // Your own two lists with their search field (2026-11-30; ContentView's -open=following:me).
        if ("-open=following:me" in args) nav.push(Page.People(PeopleSource.FOLLOWING))
        if ("-open=followers:me" in args) nav.push(Page.People(PeopleSource.FOLLOWERS))
        // -open=person:<id>: somebody's profile (ContentView's -open=person:, the sweep's Marieke).
        args.firstOrNull { it.startsWith("-open=person:") }?.let { nav.push(Page.Person(it.removePrefix("-open=person:"))) }
    }

    init {
        // -open=stats:<id>: the numbers behind a profile's row (ContentView's -open=stats:).
        args.firstOrNull { it.startsWith("-open=stats:") }?.removePrefix("-open=stats:")?.let { id ->
            nav.push(Page.Stats(id, app.ancienttrees.account.DemoPeople.all.firstOrNull { it.userId == id }?.displayName.orEmpty()))
        }
    }

    val showing: Boolean get() = nav.top?.isProfile == true
    fun openSettings() = nav.push(Page.Settings)
    fun openPrivacy() = nav.push(Page.Privacy)
    fun openNotifications() = nav.push(Page.Notifications)
    fun openPeople(source: PeopleSource, owner: String? = null) = nav.push(Page.People(source, owner))
    /** Who is signed in, the server's session (set by MainActivity). */
    var me: () -> String? = { null }
    /**
     * YOUR OWN NAME OPENS YOUR OWN PROFILE (Hidde, 2026-11-22), the one you can
     * edit: My trees, as ContentView.swift's onChange of push does, from a tree's
     * note or photo, Activity or a list.
     */
    fun openPerson(userId: String) {
        val mine = me()
        if (mine != null && mine.equals(userId, ignoreCase = true)) { nav.clear(2); nav.tab = 2; return }
        nav.push(Page.Person(userId))
    }
    /** Your own profile as others see it: Privacy settings' "See your public profile" only. */
    fun openPersonAsOthers(userId: String) = nav.push(Page.Person(userId))
    fun openStats(userId: String, name: String) = nav.push(Page.Stats(userId, name))
    fun back() = nav.pop()
    /** Signed out: no profile page stays open on any tab. */
    fun clear() = nav.removeAll { it.isProfile }
}

/** One profile page on a stack (Pages.kt). */
@Composable
fun ProfilePageScreen(page: Page, routes: ProfileRoutes, settings: SettingsHost, people: PeopleHost) {
    when (page) {
        Page.Settings -> SettingsScreen(settings, onBack = { routes.back() }, askSignOut = routes.askSignOut)
        Page.Privacy -> PrivacySettingsScreen(
            settings.account, settings.profiles, people.userId,
            onBack = { routes.back() },
            editName = { routes.editProfile = true },
            openPerson = { routes.openPersonAsOthers(it) },
        )
        Page.Notifications -> NotificationSettingsScreen(settings.account, onBack = { routes.back() })
        is Page.People -> FindPeopleScreen(people, page.source, page.owner, onBack = { routes.back() })
        is Page.Person -> PersonProfileScreen(people, page.userId, onBack = { routes.back() })
        is Page.Stats -> ProfileStatsScreen(people, page.userId, page.name, onBack = { routes.back() })
        else -> Unit
    }
}

/** The sheets that ride over any page: the profile editor, the early-adopter sheet. */
@Composable
fun ProfileSheets(
    routes: ProfileRoutes,
    settings: SettingsHost,
    onEarlyAdopterSeen: () -> Unit,
) {
    if (routes.editProfile) ProfileEditorSheet(settings.account, settings.profiles, cropDemo = routes.avatarCrop) { routes.editProfile = false }
    // Every way out counts as seen: Done, the cross, a swipe.
    if (routes.earlyAdopterSheet) EarlyAdopterSheet { routes.earlyAdopterSheet = false; onEarlyAdopterSeen() }
}
