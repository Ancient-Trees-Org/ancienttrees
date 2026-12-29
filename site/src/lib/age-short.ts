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

/** THE AGE THE SENTENCE STATES, or null: a number followed by "years", never
 * the first number in it. "planted in 1863" went to Google as "A 1863-year-old
 * English Oak" on 29 pages, and a fossil of 45 million years as a 45-year-old
 * tree (audit 2026-12-25). Nothing for an age that is disputed or that nobody
 * measured, for one that belongs to another year ("530 years when it was
 * protected in 1968"), or for one the page's own bounds contradict: the facts
 * row says 60-99 beside "under 100 years". A planting band from a register
 * runs one year behind its bounds, so a few percent is not a contradiction.
 * scripts/qa.py check_pages_say_what_is_true refuses its misses. */
const STATED = /(\d[\d,]*)(?:\s*(?:-|\u2013|to|and)\s*(?:over |nearly |about )?(\d[\d,]*))?\+?[\s-]years?\b(?!\s+(?:when|since|later|after|before|ago)\b)/gi;
const NOT_STATED = /\b(disputed|contested|unmeasured|not measured|not documented|unknown|undated|not established|under \d|less than|million)\b/i;
export function statedAge(tree: any): { lo: number; hi: number } | null {
  const said = String(tree?.age_estimate ?? "");
  if (NOT_STATED.test(said)) return null;
  const min = Number(tree?.age_min) || 0;
  const max = Number(tree?.age_max) || 0;
  const n = (s: string) => Number(s.replace(/,/g, ""));
  for (const m of said.matchAll(STATED)) {
    const lo = n(m[1]);
    const hi = m[2] ? n(m[2]) : lo;
    if (lo < 10 || hi < lo) continue;
    if ((min && lo < min * 0.97) || (max && lo > max * 1.03)) continue;
    return { lo, hi };
  }
  return null;
}

/** TWO SOURCES, TWO AGES: "over 1,500 years by the sign at the tree; 400 to 800
 * years by the heritage register". A later clause (after the ";") states an age
 * the first one does not overlap (brackets aside), so neither may stand alone as the tree's age
 * (REVIEW.md 2026-12-28, the Old Jarrah Tree in Perth). The page prints both. */
export function agesDisagree(tree: any): boolean {
  const n = (s: string) => Number(s.replace(/,/g, ""));
  const said = String(tree?.age_estimate ?? "").replace(/\([^)]*\)/g, "").split(";").map((clause) => {
    const m = [...clause.matchAll(STATED)].find((x) => n(x[1]) >= 10);
    return m ? { lo: n(m[1]), hi: m[2] ? n(m[2]) : n(m[1]) } : null;
  });
  const first = said[0];
  return !!first && said.slice(1).some((a) => !!a && (a.lo > first.hi || a.hi < first.lo));
}

const CLAIMED = /visitor|reader|tradition|legend|claim|said|common account|may be|possibly|perhaps|up to|local|not (?:scientifically )?dated|not verified/i;
/** The bounds a ranking may use: the tree's own, else what its sentence
 * states. A tree with only a sentence ("about 2,600 years, on the sign") was
 * never the oldest anywhere, so pages called a younger one the oldest. An age
 * that is only somebody's estimate or a tradition ranks nothing. */
export function ageBounds(tree: any): { lo: number; hi: number } {
  const lo = Number(tree?.age_min) || 0;
  const hi = Number(tree?.age_max) || 0;
  if (lo || hi) return { lo, hi: Math.max(lo, hi) };
  if (CLAIMED.test(String(tree?.age_estimate ?? ""))) return { lo: 0, hi: 0 };
  return statedAge(tree) ?? { lo: 0, hi: 0 };
}

/** The highest number a card prints for this tree, 0 for none. */
export function shownAge(tree: any): number {
  const nums = String(ageShort(tree) ?? "").match(/^~?\d[\d,]*(?:-\d[\d,]*)? years?$/) ? String(ageShort(tree)).match(/\d[\d,]*/g)! : [];
  return nums.length ? Number(nums[nums.length - 1].replace(/,/g, "")) : 0;
}
