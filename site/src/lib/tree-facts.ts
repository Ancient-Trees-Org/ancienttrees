// THE FACTS ROW ON A TREE PAGE, one answer for eight languages (2026-12-16;
// Hidde's new tree page): age, girth and height, value over label. A fact we
// do not have gets no box at all, so the row never says "not recorded".
//
// The age is a number wherever there is one. The bounds first; then the number
// the English sentence itself opens with ("about 400 years, by a visitor's
// estimate" is ~400, "over 1,000 years" is 1,000+), because the sentence is
// written the same way in every file while its translation is not. The sign is
// the cards' own (lib/age-short.ts). A short age without a number ("several
// centuries") keeps its words, under "Age".
import type { UIStrings } from "./i18n";
import { firstAgeClause, NO_AGE } from "./age-short";
import { girthLabel } from "./tree-copy";

export interface Fact { label: string; value: string }

const NEAR = /^(about|around|roughly|approximately|estimated|an estimated|likely|perhaps|probably|some)\s+/i;
const OVER = /^(over|more than|at least|well over)\s+/i;

export function ageFact(tree: any, U: UIStrings, lang: string, sentence?: string | null): Fact | null {
  const num = (n: number) => (n >= 1000 ? n.toLocaleString(lang) : String(n));
  const lo = Number(tree?.age_min) || 0;
  const hi = Number(tree?.age_max) || 0;
  if (lo > 0) return { label: U.factYearsOld, value: hi > lo ? `${num(lo)}-${num(hi)}` : num(lo) };
  const said = String(tree?.age_estimate ?? "").trim();
  const near = NEAR.test(said), over = OVER.test(said);
  const m = said.replace(near ? NEAR : OVER, "").match(/^(\d[\d,]*)(?:\s*(?:-|to)\s*(\d[\d,]*))?\s+years?\b/i);
  if (m) {
    const a = num(Number(m[1].replace(/,/g, "")));
    const value = m[2] ? `${a}-${num(Number(m[2].replace(/,/g, "")))}` : over ? `${a}+` : near ? `~${a}` : a;
    return { label: U.factYearsOld, value };
  }
  const english = firstAgeClause(said);
  if (!english || NO_AGE.test(english)) return null;
  const words = lang === "en" ? english : firstAgeClause(sentence || "");
  if (!words || words.length > 24) return null;
  return { label: U.factAge, value: words };
}

/** WHAT THE ADD SPOT IN THE FACTS ROW NAMES (Hidde, 2026-12-17: one spot that
 * says which of age, girth and height we do not have; never "unknown").
 * "Age, girth and height" in the page's language. Null when we have all
 * three. An age we know but show in no box ("planted in the 1850s") is not
 * missing. British English for a list without the comma before "and". */
export function missingFacts(tree: any, U: UIStrings, lang: string): string | null {
  const out: string[] = [];
  if (!ageKnown(tree)) out.push(U.factAge);
  if (!girthLabel(tree?.girth_cm)) out.push(U.labelGirth);
  if (!(Number(tree?.height_m) > 0)) out.push(U.labelHeight);
  return out.length ? factList(out, lang) : null;
}
export function ageKnown(tree: any): boolean {
  const said = String(tree?.age_estimate ?? "").trim();
  return Number(tree?.age_min) > 0 || (!!said && !NO_AGE.test(said));
}
export function factList(labels: string[], lang: string): string {
  // German keeps its nouns' capitals.
  const words = labels.map((l, i) => (i && lang !== "de" ? l.toLocaleLowerCase(lang) : l));
  return new Intl.ListFormat(lang === "en" ? "en-GB" : lang, { type: "conjunction" }).format(words);
}

export function treeFacts(tree: any, U: UIStrings, lang: string, ageSentence?: string | null): Fact[] {
  const out: Fact[] = [];
  const age = ageFact(tree, U, lang, ageSentence);
  if (age) out.push(age);
  const girth = girthLabel(tree?.girth_cm);
  if (girth) out.push({ label: U.labelGirth, value: girth });
  // Metres to metres: the same label, trailing zeros off.
  const height = girthLabel(Number(tree?.height_m) * 100);
  if (height) out.push({ label: U.labelHeight, value: height });
  return out;
}
