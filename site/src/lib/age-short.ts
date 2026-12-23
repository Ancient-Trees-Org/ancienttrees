// THE AGE ON A CARD, short (Hidde, 2026-10-04: "ik zie vaak lange titels over
// de age long established blabla, kunnen we niet voor de simpelheid op deze
// drukke pagina een paar korte varianten bedenken").
//
// age_estimate is a sentence written for the tree page, with its hedge, its
// basis and its disagreement: "roughly 205 to 215 years, from the register's
// planting band of 1810 to 1820". A third of all trees carry one over 22
// characters, and on a list card it pushed the meta line to three lines. The
// app has answered this since 2026-08-21 in Swift (TreeCard.shortAge): the
// numbers where the data has them, the first clause otherwise. This is that
// rule moved to the server, where it belongs (CLAUDE.md, "a decision travels as
// data"): the website's cards print it and the feed sends it as `age_short`,
// so the app stops deciding it twice. The sentence is not dropped, it moved:
// the tree page one tap away prints it as written.
import type { UIStrings } from "./i18n";

/** Phrases that say nothing a visitor can use on a card. */
export const NO_AGE = /^(age )?(undocumented|not |undated|unknown|uncertain|long-established|mature specimen|disputed)/i;
const HEDGES = ["estimated ", "roughly ", "approximately ", "around ", "about ", "over ", "at least ", "likely "];

/** The first clause of an age sentence: up to the first ";", "(" or a comma
 * that is not a thousands separator. Cutting at every comma printed "about 1"
 * for "about 1,000 years" and "500 to 2" for Kingley Vale's "500 to 2,000
 * years" on 27 tree pages and 8 cards (Hidde saw it, 2026-11-26). The apps
 * fixed the same cut on 2026-11-24 (Models.swift / Models.kt firstAgeClause,
 * report 1000138); this is that rule for the website and the feed. */
export function firstAgeClause(raw: string): string {
  const m = String(raw ?? "").match(/^(?:[^,;(]|(?<=\d),(?=\d))*/);
  return (m ? m[0] : "").trim();
}

export function ageShort(tree: any, U?: Pick<UIStrings, "ageYears">, lang = "en"): string | null {
  const years = (n: string) => (U ? U.ageYears(n) : `${n} years`);
  // Thousands carry their comma, as the sentences do: "9,550" beside "3,350",
  // never "9550" (Android walk 1, 2026-11-29).
  const num = (n: number) => (n >= 1000 ? n.toLocaleString("en-US") : String(n));
  const lo = Number(tree?.age_min) || 0;
  const hi = Number(tree?.age_max) || 0;

  // 1. The figure the sentence itself opens with, after its hedge: "roughly
  //    2,000 years" is 2,000 on the card, not the 1500-2500 its bounds hold.
  //    English sentences only, because the hedge words are English.
  let t = lang === "en" ? String(tree?.age_estimate ?? "").trim() : "";
  for (const h of HEDGES) if (t.toLowerCase().startsWith(h)) { t = t.slice(h.length); break; }
  const said = t.match(/^(\d[\d,]*)(?:\s*(?:-|to)\s*(\d[\d,]*))?\s+years?\b/i);
  if (said) {
    const fig = (s: string) => num(Number(s.replace(/,/g, "")));
    return years(said[2] ? `${fig(said[1])}-${fig(said[2])}` : fig(said[1]));
  }

  // 2. The bounds. A narrow band is one figure with a tilde, because "126-136
  //    years" is precision nobody needs on a card; a wide one stays a range.
  if (lo > 0) {
    if (!(hi > lo)) return years(num(lo));
    if (hi - lo <= Math.max(20, lo * 0.15)) return years(`~${num(Math.round((lo + hi) / 20) * 10)}`);
    return years(`${num(lo)}-${num(hi)}`);
  }

  // 3. No number anywhere: the sentence's first clause, if it says something.
  t = firstAgeClause(t);
  // A clause with no number says nothing on a card ("planting date never
  // recorded" sat in Barcelona's list; Hidde, 2026-11-05): the age is a number
  // or it is left out, and the tree page keeps the sentence.
  if (!t || NO_AGE.test(t) || t.length > 24 || !/\d/.test(t)) return null;
  return t;
}

/** The age as words inside an English sentence: "2,000 to 5,000 years old",
 * "about 130 years old". The country and state pages used to paste the whole
 * age_estimate in, which printed "at estimates range from roughly 2,000 to
 * 5,000 years" (2026-12-23). Null when there is no number to say. */
export function ageInSentence(tree: any): string | null {
  const m = String(ageShort(tree) ?? "").match(/^(~?)(\d[\d,]*)(?:-(\d[\d,]*))? years?$/);
  if (!m) return null;
  return `${m[1] ? "about " : ""}${m[2]}${m[3] ? ` to ${m[3]}` : ""} years old`;
}
