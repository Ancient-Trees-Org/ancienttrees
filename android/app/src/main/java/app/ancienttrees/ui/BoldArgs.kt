package app.ancienttrees.ui

import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.withStyle

/**
 * A translated sentence whose names stand in bold, the iPhone catalog's
 * "**%@** started following you." (Activity.swift): the template marks the bold
 * parts with **, each part is formatted with every argument (positional
 * %1$s, %2$d), so a language may put the names in any order.
 */
fun boldArgs(template: String, bold: SpanStyle, vararg args: Any): AnnotatedString = buildAnnotatedString {
    template.split("**").forEachIndexed { i, part ->
        if (part.isEmpty()) return@forEachIndexed
        val text = String.format(part, *args)
        if (i % 2 == 1) withStyle(bold) { append(text) } else append(text)
    }
}
