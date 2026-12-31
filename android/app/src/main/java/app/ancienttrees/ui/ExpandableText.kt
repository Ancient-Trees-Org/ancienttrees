// The App Store's "more", ported from ios Screens/ExpandableText.swift: the text
// folded to a number of lines, and where it was cut a moss "more" at the end of
// the last line behind a short fade. A tap anywhere on the text opens it in
// place; a text that fits gets no button at all.

package app.ancienttrees.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.IntrinsicSize
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.layout.layout
import androidx.compose.ui.unit.dp
import app.ancienttrees.R

/** When a tree's story folds (ios StoryFold): past 150 words, to five lines; at
 *  150 or fewer it stands whole (Hidde, 2026-12-22). The numbers live in
 *  data/story-fold.json; qa holds all three surfaces to them. */
object StoryFold {
    const val WORDS = 150
    const val LINES = 5

    /** By word boundaries, so Japanese, which has no spaces, counts like the rest. */
    fun wordCount(text: String): Int {
        val it = java.text.BreakIterator.getWordInstance()
        it.setText(text)
        var n = 0
        var start = it.first()
        var end = it.next()
        while (end != java.text.BreakIterator.DONE) {
            if ((start until end).any { i -> text[i].isLetterOrDigit() }) n++
            start = end
            end = it.next()
        }
        return n
    }

    /** The line limit for this story; no limit when it stands whole. */
    fun limit(story: String): Int = if (wordCount(story) > WORDS) LINES else Int.MAX_VALUE
}

@Composable
fun ExpandableText(text: AnnotatedString, lines: Int, style: TextStyle, modifier: Modifier = Modifier, ground: Color = Brand.colors.ground) {
    val brand = Brand.colors
    var expanded by remember(text) { mutableStateOf(false) }
    var cut by remember(text) { mutableStateOf(false) }
    // SwiftUI puts no leading after the last line. Text.kt's trim only knows the
    // text's real last line, which a fold hides, so the folded block takes it off
    // here (Inter's line is 1.21 of its size; the story measured 2.9 too tall).
    val density = androidx.compose.ui.platform.LocalDensity.current
    val foldTrim = if (cut && !expanded && style.lineHeight.isSp && style.fontSize.isSp) {
        with(density) { (style.lineHeight.toPx() - style.fontSize.toPx() * 1.21f).coerceAtLeast(0f).toInt() }
    } else {
        0
    }
    Box(
        modifier
            .fillMaxWidth()
            // The trim outside the tap: inside it, the bottom of the last line, where
            // "more" sits, fell outside the tappable area (Hidde on his Samsung,
            // 2026-11-17: "drie keer op more klikken").
            .layout { m, c ->
                val p = m.measure(c)
                layout(p.width, p.height - foldTrim) { p.place(0, 0) }
            }
            .clickable(
                enabled = cut && !expanded,
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
            ) { expanded = true },
    ) {
        Text(
            text,
            style = style,
            maxLines = if (expanded) Int.MAX_VALUE else lines,
            onTextLayout = { if (!expanded) cut = it.hasVisualOverflow },
            modifier = Modifier.fillMaxWidth(),
        )
        if (cut && !expanded) {
            Row(Modifier.align(Alignment.BottomEnd).height(IntrinsicSize.Min)) {
                Box(
                    Modifier
                        .width(44.dp)
                        .fillMaxHeight()
                        .background(Brush.horizontalGradient(listOf(ground.copy(alpha = 0f), ground))),
                )
                Text(
                    stringResource(R.string.more),
                    style = style.copy(fontWeight = FontWeight.SemiBold, color = brand.moss),
                    modifier = Modifier.background(ground).padding(start = 2.dp),
                )
            }
        }
    }
}

@Composable
fun ExpandableText(text: String, lines: Int, style: TextStyle, modifier: Modifier = Modifier, ground: Color = Brand.colors.ground) =
    ExpandableText(AnnotatedString(text), lines, style, modifier, ground)
