// WHICH TREE OPENS FIRST (Hidde, 2026-12-21: "B: uitzoomen, en de mooiste boom
// gaat vanzelf open lijkt me goed", then "Ja, bouwen"). Somebody opens the app
// for the first time, answers the location question, and the card of one tree
// worth the walk opens by itself (CONVENTIONS.md, "The first tree opens by
// itself").
//
// The judgement is made here, once: how good a first tree is, one number per
// tree, sent in /api/first-tree/<lang>.json. A client only divides the
// distance by it, so a tree twice as good may stand twice as far away:
//
//     the lowest (km + near) / quality wins; a tie goes to the lower id
//
// Kit/FirstTree.swift, FirstTree.kt and firstPick() below do that division, and
// data/first-tree-cases.json holds the answers all three must give.
//
// Pure on purpose, no imports: scripts/test_first_tree.py runs it with node.

/** What the number is made of. */
export interface FirstTreeFacts {
  ageMin: number;
  /** People who opened it in the app in thirty days, 0 when unknown. */
  opened: number;
  /** Somebody wrote it a line for a notification, and called it top or dull. */
  line: boolean;
  top: boolean;
  dull: boolean;
  /** Its lead photograph is a visitor's own. */
  visitor: boolean;
  /** Free to walk up to, on a pin we are sure of. */
  open: boolean;
}

/** Kilometres added to every distance, so 200 metres nearer never beats a better tree. */
export const NEAR = 3;
/** Beyond this many kilometres the card asks for a tree closer by. */
export const FAR = 30;

export function firstTreeQuality(f: FirstTreeFacts): number {
  let q = 1;
  q += f.ageMin >= 300 ? 1 : f.ageMin >= 150 ? 0.5 : 0;
  q += Math.min(1.5, Math.log(1 + f.opened) / 3);
  q += (f.line ? 0.5 : 0) + (f.top ? 0.5 : 0) + (f.visitor ? 0.25 : 0) - (f.dull ? 0.5 : 0);
  return Math.round(Math.max(0.5, q) * (f.open ? 1 : 0.6) * 100) / 100;
}

// The words that say a tree is not simply walked up to, and the ones that say
// feet harm it: the notification lines' own (scripts/push_trees.py CLOSED,
// FRAGILE).
export const CLOSED = /paid|ticket|interior courtyard|by appointment|entry fee|admission|guided tour|not public|private|school.{0,40}(playground|grounds)|campus hours|advance booking|view only|not open to the/i;
export const FRAGILE = /not to enter|not to go in|erosion|compaction|trampl|damage (the|its) roots|keep off|stay out|stay off/i;

/** Great-circle kilometres, only for the clock's country below. */
function km(a: [number, number], b: [number, number]): number {
  const r = Math.PI / 180;
  const h = Math.sin(((b[0] - a[0]) * r) / 2) ** 2 +
    Math.cos(a[0] * r) * Math.cos(b[0] * r) * Math.sin(((b[1] - a[1]) * r) / 2) ** 2;
  return 12742 * Math.asin(Math.sqrt(h));
}

export interface Candidate { id: string; at: [number, number]; q: number; code: string }

/**
 * The tree for somebody who keeps their location to themselves: the best one in
 * the country their clock stands in, the one nearest that clock's city when two
 * are as good. A country we have no such tree in gets the pick from that city.
 */
export function treeForClock(all: Candidate[], code: string, city: [number, number]): string | null {
  const own = all.filter((c) => c.code === code);
  const score = own.length
    ? (c: Candidate) => -c.q * 1e6 + km(city, c.at)
    : (c: Candidate) => (km(city, c.at) + NEAR) / c.q;
  let best: Candidate | null = null, low = Infinity;
  for (const c of own.length ? own : all) {
    const s = score(c);
    if (s < low || (s === low && best && c.id < best.id)) { best = c; low = s; }
  }
  return best?.id ?? null;
}

export interface Pick { id: string; km: number; c: [number, number] }

/** The lowest (km + near) / quality; a tie goes to the lower id. The same sum as
 * FirstTree.swift and FirstTree.kt (data/first-tree-cases.json). Plain ES5:
 * first-tree-js.ts ships it as its own source. trees: [id, lat, lng]. */
export function firstPick(at: [number, number], near: number, rows: Record<string, unknown[]>,
                          trees: [string, number, number][]): Pick | null {
  var r = Math.PI / 180, low = Infinity, best: Pick | null = null;
  for (var i = 0; i < trees.length; i++) {
    var t = trees[i], row = rows[t[0]], q = row ? Number(row[0]) : 0;
    if (!(q > 0)) { continue; }
    var a = Math.sin((t[1] - at[0]) * r / 2), b = Math.sin((t[2] - at[1]) * r / 2);
    var km = 2 * 6371 * Math.asin(Math.min(1, Math.sqrt(a * a + Math.cos(at[0] * r) * Math.cos(t[1] * r) * b * b)));
    var score = (km + near) / q;
    if (score < low || (score === low && best && t[0] < best.id)) { low = score; best = { id: t[0], km: km, c: [t[2], t[1]] }; }
  }
  return best;
}
