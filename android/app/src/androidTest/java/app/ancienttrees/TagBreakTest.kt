// THE TILE TAG NEVER SPLITS A DISTANCE (2026-12-14): at 320 dp Discover's tag
// read "Cadiz · 1.3 k / m" and "Hilversum · 2 / 1 km". Text()'s push-out took
// "1.3 km" for a lone word and tied the tag's only break, so Android split the
// distance mid-word. Every width a tile tag can get, every tag shape: a line may
// end after the dot, never inside the place or the distance.

package app.ancienttrees

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onAllNodesWithTag
import androidx.compose.ui.text.TextLayoutResult
import androidx.compose.ui.unit.dp
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.ui.TagPill
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class TagBreakTest {
    @get:Rule val rule = createComposeRule()

    // tagFor() in Discover.kt: the place, a no-break space, the dot, a space, the distance tied.
    private fun tag(place: String, distance: String) = "$place · " + distance.replace(' ', ' ')

    @Test fun aDistanceStaysWhole() {
        val tags = listOf(tag("Cadiz", "1.3 km"), tag("Hilversum", "21 km"), tag("Amsterdam", "1.3 km"), tag("Baarn", "800 m"), tag("Leamington Spa", "0.4 mi"),
            tag("Santiago de Compostela", "12 km"), tag("Royal Tunbridge Wells", "800 m"))
        // A tile is 110 to 170 dp wide on phones from 320 dp up; the tag sits 6 in from its edge.
        val cases = tags.flatMap { t -> (100..180 step 2).map { t to it } }
        rule.setContent {
            Column(Modifier.verticalScroll(rememberScrollState())) {
                for ((t, w) in cases) Box(Modifier.width(w.dp)) {
                    TagPill(t, Modifier.align(Alignment.BottomStart).padding(6.dp).testTag("tag"))
                }
            }
        }
        rule.waitForIdle()
        val nodes = rule.onAllNodesWithTag("tag", useUnmergedTree = true).fetchSemanticsNodes()
        assertTrue("every tag laid out", nodes.size == cases.size)
        val wrong = mutableListOf<String>()
        nodes.forEachIndexed { i, n ->
            val (t, w) = cases[i]
            val got = mutableListOf<TextLayoutResult>()
            n.config[SemanticsActions.GetTextLayoutResult].action?.invoke(got)
            val r = got.first()
            // A long place takes a third line rather than cutting the distance ("Compostela · 1…").
            if (r.isLineEllipsized(r.lineCount - 1)) wrong.add("w=$w cut: " + t.substring(0, r.getLineEnd(r.lineCount - 1, visibleEnd = true)))
            for (line in 0 until r.lineCount - 1) {
                val end = r.getLineEnd(line)
                // Only a plain space breaks: after the dot, or inside a place of two words.
                if (t[end - 1] != ' ') wrong.add("w=$w " + (0 until r.lineCount).joinToString(" / ") { t.substring(r.getLineStart(it), r.getLineEnd(it)).trim() })
            }
        }
        assertTrue("a tag broke inside its place or distance:\n" + wrong.joinToString("\n"), wrong.isEmpty())
    }
}
