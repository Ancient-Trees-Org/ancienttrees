package app.ancienttrees.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.ancienttrees.R
import java.util.Locale

/** Countries with how many trees each, most first. */
fun countriesOf(names: List<String>): List<Pair<String, Int>> =
    names.groupingBy { it }.eachCount().toList().sortedWith(compareByDescending<Pair<String, Int>> { it.second }.thenBy { it.first })

/** The country in the phone's language. */
private fun shown(name: String): String =
    PinStart.code(name)?.let { Locale("", it).getDisplayCountry(Locale.getDefault()) }?.takeIf { it.isNotEmpty() } ?: name

/**
 * The countries behind one icon at the end of the tabs (CountryFilter.swift; Hidde, 2026-12-23:
 * "dat de landen selectie niet altijd open staat maakt het ook wat rustiger"). With a country
 * chosen the icon is filled and the name stands beside it, in ink. One country: nothing to choose.
 */
@Composable
fun CountryFilter(countries: List<Pair<String, Int>>, total: Int, country: String?, modifier: Modifier = Modifier, onCountry: (String?) -> Unit) {
    if (countries.size < 2) return
    val brand = Brand.colors
    var choosing by remember { mutableStateOf(false) }
    val label = stringResource(R.string.editor_country) + (country?.let { ", " + shown(it) } ?: "")
    Row(
        modifier.testTag("country-filter").clickable(role = Role.Button) { choosing = true }.heightIn(min = 44.dp).widthIn(min = 44.dp)
            .clearAndSetSemantics { contentDescription = label },
        horizontalArrangement = Arrangement.spacedBy(6.dp, Alignment.End), verticalAlignment = Alignment.CenterVertically,
    ) {
        if (country == null) {
            Icon(Sym.FilterList, null, tint = brand.ink, modifier = Modifier.size(24.dp))
        } else {
            Text(shown(country), fontSize = 14.sp, fontWeight = FontWeight.SemiBold, color = brand.ink, maxLines = 1,
                overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
            Box(Modifier.size(26.dp).background(brand.ink, CircleShape), contentAlignment = Alignment.Center) {
                Icon(Sym.FilterList, null, tint = brand.surface, modifier = Modifier.size(18.dp))
            }
        }
    }
    if (choosing) {
        BrandSheet(title = stringResource(R.string.editor_country), onDismiss = { choosing = false }, buttons = emptyList()) {
            val slide = LocalSheetClose.current
            CountryRow(null, stringResource(R.string.mt_all_countries), total, country == null) { slide { choosing = false; onCountry(null) } }
            for ((name, n) in countries) {
                HorizontalDivider(thickness = 1.dp, color = brand.hairline)
                CountryRow(name, shown(name), n, country == name) { slide { choosing = false; onCountry(name) } }
            }
        }
    }
}

@Composable
private fun CountryRow(name: String?, label: String, count: Int, on: Boolean, onClick: () -> Unit) {
    val brand = Brand.colors
    Row(
        Modifier.fillMaxWidth().clickable(role = Role.Button, onClick = onClick).heightIn(min = 52.dp)
            .semantics(mergeDescendants = true) { selected = on }.testTag("country-${name ?: "all"}"),
        horizontalArrangement = Arrangement.spacedBy(12.dp), verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.size(28.dp).clearAndSetSemantics { }, contentAlignment = Alignment.Center) {
            if (name == null) Icon(Sym.Public, null, tint = brand.ink, modifier = Modifier.size(24.dp)) else CountryFlag(PinStart.code(name), 28)
        }
        Text(label, fontSize = 17.sp, fontWeight = if (on) FontWeight.SemiBold else FontWeight.Normal, color = brand.ink, modifier = Modifier.weight(1f))
        Text("$count", fontSize = 15.sp, color = brand.inkSoft)
        Box(Modifier.size(20.dp)) { if (on) Icon(Sym.CheckSemibold, null, tint = brand.ink, modifier = Modifier.size(20.dp)) }
    }
}
