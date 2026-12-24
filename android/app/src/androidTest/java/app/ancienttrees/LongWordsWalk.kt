package app.ancienttrees

// A LONG WORD IS SMALLER, NEVER CUT (the walk in Dutch and German on 16, 2026-12-16):
// at 1.3 text on a 360 wide phone the tabs read "Ontdekk" and "Verzamel", "Sammeln"
// lost its end, and "Breng me erheen" pushed its arrow out of the button.

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.width
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalResources
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.semantics.getOrNull
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.text.TextLayoutResult
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.dp
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.ui.AncientTreesTheme
import app.ancienttrees.ui.BigButton
import app.ancienttrees.ui.Sym
import app.ancienttrees.ui.TabBar
import java.util.Locale
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class LongWordsWalk {
    @get:Rule val rule = createComposeRule()

    private fun cut(text: String): Boolean {
        val node = rule.onAllNodes(hasText(text), useUnmergedTree = true).onFirst().fetchSemanticsNode()
        val out = mutableListOf<TextLayoutResult>()
        node.config.getOrNull(SemanticsActions.GetTextLayoutResult)?.action?.invoke(out)
        return out.single().hasVisualOverflow
    }

    private fun wordsIn(language: String): List<String> {
        var words = emptyList<String>()
        rule.setContent {
            val config = android.content.res.Configuration(LocalConfiguration.current).apply { setLocale(Locale.forLanguageTag(language)) }
            val context = LocalContext.current.createConfigurationContext(config)
            words = listOf(R.string.tab_map, R.string.tab_discover, R.string.tab_collect, R.string.take_me_there).map { context.getString(it) }
            CompositionLocalProvider(
                LocalDensity provides Density(LocalDensity.current.density, 1.3f),
                LocalContext provides context,
                LocalConfiguration provides config,
                LocalResources provides context.resources,
            ) {
                AncientTreesTheme {
                    Column(Modifier.width(360.dp)) {
                        TabBar(selected = 1, select = {}, collect = {})
                        // The bar's button on a 360 phone: 20 at the sides, two discs of 52, 10 between.
                        Box { BigButton(context.getString(R.string.take_me_there), Sym.TurnUpRightSemibold, Modifier.width(196.dp)) {} }
                    }
                }
            }
        }
        rule.waitForIdle()
        return words
    }

    private fun nothingCut(language: String) {
        val words = wordsIn(language)
        assertEquals("cut in $language", emptyList<String>(), words.filter { cut(it) })
    }

    @Test fun dutch() = nothingCut("nl")
    @Test fun german() = nothingCut("de")
    @Test fun portuguese() = nothingCut("pt")
    @Test fun french() = nothingCut("fr")
    @Test fun spanish() = nothingCut("es")
    @Test fun italian() = nothingCut("it")
    @Test fun korean() = nothingCut("ko")
}
