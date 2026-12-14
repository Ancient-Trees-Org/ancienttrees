// A tree's title in the app's languages (Hidde, 2026-12-14: "Ja, vertaal ze").
// Our titles are descriptions we wrote in English ("The Oak of Baarn"), so a Dutch phone
// reads "De eik van Baarn". data/tree-titles.json holds them, each with the English it
// was made from: a title edited since is not served, and the phone's own translator
// covers it until scripts/tree_titles.py has a new one. Place names are never translated.
import fs from "node:fs";
import path from "node:path";
import { DATA } from "./data-dir";

type Row = { en: string } & Record<string, string>;
let cached: Record<string, Row> | null = null;

function rows(): Record<string, Row> {
  if (cached) return cached;
  const f = path.join(DATA, "tree-titles.json");
  cached = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf-8")) : {};
  return cached!;
}

/** The title per language for this tree, or null when none matches its current English title. */
export function treeTitles(id: string, name: string): Record<string, string> | null {
  const r = rows()[id];
  if (!r || r.en !== name) return null;
  const out: Record<string, string> = {};
  for (const [lang, title] of Object.entries(r)) {
    // A title the same in every language (a tree's own name, "Old Albert") is sent too:
    // it tells the app the name is settled, so the phone's translator leaves it alone.
    if (lang !== "en" && title) out[lang] = title;
  }
  return Object.keys(out).length ? out : null;
}
