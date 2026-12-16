package app.ancienttrees

// THE CLOCK STAYS READABLE AFTER THE COVER (the user walk on 16, 2026-12-16). With
// Appearance on Dark in our Settings and the phone on light, the cover handed the
// window back with the phone's icons: a black clock on a dark screen. Both ways round.

import android.content.Context
import android.content.Intent
import android.content.res.Configuration
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.window.DialogWindowProvider
import androidx.core.view.WindowCompat
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.ui.AncientTreesTheme
import app.ancienttrees.ui.AppSheet
import app.ancienttrees.ui.Appearance
import app.ancienttrees.ui.Text
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BarIconsWalk {
    @get:Rule val rule = createComposeRule()

    /** A sheet is a window of its own and starts with the phone's icons. */
    @Test
    @OptIn(ExperimentalMaterial3Api::class)
    fun a_sheets_clock_follows_the_apps_own_appearance() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        val phoneDark = context.resources.configuration.uiMode and
            Configuration.UI_MODE_NIGHT_MASK == Configuration.UI_MODE_NIGHT_YES
        val before = Appearance.now
        var view: android.view.View? = null
        try {
            Appearance.now = if (phoneDark) Appearance.LIGHT else Appearance.DARK
            rule.setContent {
                AncientTreesTheme {
                    AppSheet(onDismissRequest = {}, floating = false) { view = LocalView.current; Text("sheet") }
                }
            }
            rule.waitForIdle()
            Thread.sleep(1000)
            rule.runOnIdle {
                val window = generateSequence(view!!.parent) { it.parent }
                    .firstNotNullOf { (it as? DialogWindowProvider)?.window }
                assertEquals("dark icons on the sheet's status bar", phoneDark,
                    WindowCompat.getInsetsController(window, window.decorView).isAppearanceLightStatusBars)
            }
        } finally {
            Appearance.now = before
        }
    }

    @Test
    fun the_clock_follows_the_apps_own_appearance_after_the_cover() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        val prefs = context.getSharedPreferences("settings", Context.MODE_PRIVATE)
        val before = prefs.getString("appearance", null)
        val phoneDark = context.resources.configuration.uiMode and
            Configuration.UI_MODE_NIGHT_MASK == Configuration.UI_MODE_NIGHT_YES
        try {
            // The opposite of the phone's is the one that went wrong.
            prefs.edit().putString("appearance", if (phoneDark) "light" else "dark").commit()
            val intent = Intent(context, MainActivity::class.java).putExtra("args", arrayOf("-no-wall", "-at=52.37,4.89"))
            ActivityScenario.launch<MainActivity>(intent).use { scenario ->
                Thread.sleep(6000) // the cover stands 2.4 seconds and fades
                scenario.onActivity { a ->
                    val bars = WindowCompat.getInsetsController(a.window, a.window.decorView)
                    assertEquals("dark icons on the status bar", phoneDark, bars.isAppearanceLightStatusBars)
                    assertEquals("dark icons on the navigation bar", phoneDark, bars.isAppearanceLightNavigationBars)
                }
            }
        } finally {
            prefs.edit().apply { if (before == null) remove("appearance") else putString("appearance", before) }.commit()
        }
    }
}
