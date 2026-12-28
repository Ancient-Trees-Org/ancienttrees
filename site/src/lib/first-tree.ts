// The first tree's feed, /api/first-tree/<lang>.json: for every tree that may
// open by itself, how good a first tree it is and the one sentence on its card;
// for every time zone, the tree somebody sees who keeps their location to
// themselves. The rule is in first-tree-rule.ts, the photographs never shown
// first and the sentences in data/first-tree.json.
//
// WITHOUT THIS FILE NOTHING OPENS: a client that gets no answer, or an empty
// one, shows the ordinary map. `"on": false` in data/first-tree.json empties
// it, the way back without a new build of the apps.
//
// Where the notification lines (data/push-trees.json) and the counts of who
// opened what (data/tree-popular.json) are missing, the build goes on without
// them: their trees score a little lower, nothing breaks.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { getCollection } from "astro:content";
import { DATA } from "./data-dir";
import { cityIsInFeed, feedTreesOf } from "./trees";
import { usablePhoto } from "./images";
import { cityTranslation } from "./i18n";
import { firstSentence } from "./visitor-cards";
import { countryOptions } from "./countries";
import TZ_COUNTRY from "./tz-country.json";
import TZ_PLACE from "./tz-place.json";
import { CLOSED, FAR, FRAGILE, NEAR, firstTreeQuality, treeForClock, type Candidate } from "./first-tree-rule";

type Line = { story?: string; top?: boolean; dull?: boolean } & Record<string, any>;
interface Own { on?: boolean; never?: Record<string, string>; lines?: Record<string, Line> }

function read<T>(file: string, empty: T): T {
  try { return JSON.parse(fs.readFileSync(path.join(DATA, file), "utf-8")); } catch { return empty; }
}

/** The story a line was written from (scripts/push_trees.py mark). Changed since: the line is not used. */
function mark(story: string): string {
  return crypto.createHash("sha1").update(story.split(/\s+/).filter(Boolean).join(" ")).digest("hex").slice(0, 8);
}

/** Country name as our city files write it, to its ISO code. */
const OURS: Record<string, string> = { "Czech Republic": "CZ", Turkey: "TR", Myanmar: "MM", "Democratic Republic of the Congo": "CD" };
let codes: Map<string, string> | null = null;
export function countryCode(name: string): string {
  codes ??= new Map(countryOptions().map((c) => [c.name, c.code]));
  return codes.get(name) ?? OURS[name] ?? "";
}

export interface FirstTreeFeed {
  /** Kilometres added to every distance before it is divided (first-tree-rule.ts). */
  near: number;
  /** Beyond this the card asks for a tree closer by. */
  far: number;
  /** Tree id to its quality and, where there is one in this language, its sentence. */
  trees: Record<string, [number] | [number, string]>;
  /** Time zone to tree id, for somebody who said no. */
  zones: Record<string, string>;
}

/** A sentence longer than this fills the card instead of introducing the tree. */
const LONGEST = 170;

export async function firstTreeFeed(lang: string): Promise<FirstTreeFeed> {
  const own = read<Own>("first-tree.json", {});
  const out: FirstTreeFeed = { near: NEAR, far: FAR, trees: {}, zones: {} };
  if (own.on === false) return out;
  const push = read<{ never?: string[]; trees?: Record<string, Line> }>("push-trees.json", {});
  const opened = read<{ trees?: Record<string, number> }>("tree-popular.json", {}).trees ?? {};
  const never = new Set([...(push.never ?? []), ...Object.keys(own.never ?? {})]);
  const all: Candidate[] = [];
  const cities = (await getCollection("cities")).filter(cityIsInFeed).sort((a, b) => (a.id < b.id ? -1 : 1));
  for (const city of cities) {
    const over = lang === "en" ? null : cityTranslation(lang, city.id)?.trees;
    for (const t of feedTreesOf(city) as any[]) {
      const lat = t.location?.latitude, lng = t.location?.longitude;
      const photo = usablePhoto(t) as any;
      const story = String(t.story ?? ""), access = String(t.access ?? "");
      if (lat == null || lng == null || !photo?.url || photo.tree_small || photo.sign_subject || never.has(t.id) || FRAGILE.test(`${access} ${story}`)) continue;
      const m = mark(story);
      const said = push.trees?.[t.id]?.story === m ? push.trees[t.id] : null;
      const ours = own.lines?.[t.id]?.story === m ? own.lines[t.id] : null;
      const q = firstTreeQuality({
        ageMin: Number(t.age_min) || 0,
        opened: opened[t.id] ?? 0,
        line: Boolean(said), top: Boolean(said?.top), dull: Boolean(said?.dull),
        visitor: photo.source === "contributor",
        open: t.location_precision === "confirmed" && !story.includes("Our pin marks") && !CLOSED.test(access),
      });
      const first = lang === "en" ? firstSentence(story) : over?.[t.id]?.story ? firstSentence(over[t.id].story) : "";
      const why = ours?.[lang] || said?.[lang]?.fact || (first.length <= LONGEST ? first : "");
      out.trees[t.id] = why ? [q, why] : [q];
      all.push({ id: t.id, at: [lat, lng], q, code: countryCode(city.data.country) });
    }
  }
  if (!all.length) return out;
  const place = TZ_PLACE as unknown as Record<string, [number, number]>;
  for (const [zone, code] of Object.entries(TZ_COUNTRY as Record<string, string>)) {
    if (!place[zone]) continue;
    const id = treeForClock(all, code, place[zone]);
    if (id) out.zones[zone] = id;
  }
  return out;
}
