// WHAT WE LAST TOOK IN FROM A READER'S OWN TREE (Edit tree, Hidde 2026-11-30;
// drafts/design-2026-11-30-edit-tree/SPEC.md). scripts/reader_edits.py keeps,
// per sighting a reader added that became a tree of ours, the values the row
// held when we last took it in. The feed carries them on that tree as `sid` and
// `seen`, so the owner's phone can compare its own row and say "Your changes are
// pending" until the reader judge has taken an edit in. An answer, not a rule:
// the phone only compares. Missing file: no tree carries it, so no Pending.
import fs from "node:fs";
import path from "node:path";
import { DATA } from "./data-dir";

export type Seen = {
  name: string | null;
  species: string | null;
  age: string | null;
  girth_cm: number | null;
  lat: number | null;
  lng: number | null;
};

const FIELDS = ["name", "species", "age", "girth_cm", "lat", "lng"] as const;
let cached: Map<string, { sid: string; seen: Seen }> | null = null;

function load() {
  if (cached) return cached;
  cached = new Map();
  try {
    const doc = JSON.parse(fs.readFileSync(path.join(DATA, "reader-edits-seen.json"), "utf-8"));
    for (const [sid, v] of Object.entries<any>(doc.seen ?? {})) {
      const tree = String(v?.tree ?? "").split("/")[1];
      if (!tree) continue;
      const seen = {} as Seen;
      for (const f of FIELDS) (seen as any)[f] = v?.values?.[f] ?? null;
      cached.set(tree, { sid, seen });
    }
  } catch {
    /* no file, no Pending */
  }
  return cached;
}

/** `{ sid, seen }` for a tree a reader added, else nothing. */
export function readerSeen(treeId: string): { sid: string; seen: Seen } | undefined {
  return load().get(treeId);
}
