import fs from "node:fs";
import path from "node:path";
// The per-tree source list. Written 2026-09-04.
//
// Convention check (CONVENTIONS.md, "Crediting open data"): the same reference
// as /sources, one layer down. Wikipedia, iNaturalist and OpenStreetMap all
// name the sources of an individual record on that record's own page, as a
// short list at the foot of the content, linked out. Nobody invents a format
// for a citation list and neither do we.
//
// Why it exists at all: /sources has said since 2026-09-03 that "each tree page
// lists the exact sources used for that tree", and no page did. We store
// verified_sources on 2,470 of 2,472 trees and rendered them nowhere, so 1,588
// distinct outside websites were being used and credited to nobody. That is a
// debt under every attribution licence we import under, and it was owed before
// anybody asked for a link back.
//
// Two shapes live in the field. Most entries are URLs. 613 are prose citations
// of a register sheet ("italy-masaf.json (sheet 02/A794/BG/03, girth 405cm)"),
// which name a document rather than a page: those render as text, because a
// citation you cannot click is still a citation, and inventing a link for one
// would be worse than not having it.

export interface TreeSource {
  href?: string;
  label: string;
}

// Enough to identify the source, short enough to sit in a list. A path is
// dropped: the host is what a reader recognises and what a credit names.
function hostLabel(url: string): string {
  try {
    return new URL(url).hostname.replace(/^www\./, "");
  } catch {
    return url;
  }
}

// A register citation is one long sentence naming a file and a sheet. The file
// path is ours and means nothing to a reader, so it goes; what is left is the
// part that identifies the document.
// The registers' own names, read once from data/registers/*.json ("source").
// A citation stored as "netherlands-lrmb (nr 1680037)" or ending in
// "data/registers/netherlands-lrmb" showed our file name to the reader
// (visual audit, 2026-10-04); it now names the register itself.
let REGISTER_NAMES: Map<string, string> | null = null;
function registerNames(): Map<string, string> {
  if (REGISTER_NAMES) return REGISTER_NAMES;
  REGISTER_NAMES = new Map();
  try {
    const dir = path.join(process.cwd(), "../data/registers");
    for (const f of fs.readdirSync(dir)) {
      if (!f.endsWith(".json")) continue;
      try {
        const d = JSON.parse(fs.readFileSync(path.join(dir, f), "utf-8"));
        const name = typeof d.source === "string" ? d.source.split(/[.;]\s/)[0].trim() : String(d.register ?? "").trim();
        if (name) REGISTER_NAMES.set(f.replace(/\.json$/, ""), name);
      } catch { /* a file without a source keeps its slug */ }
    }
  } catch { /* no registers directory: labels pass through */ }
  return REGISTER_NAMES;
}

// OUR OWN NOTES ARE NOT SOURCES FOR A READER (Hidde, 2026-12-17, on "On-site
// visit 2026-10-15: the tree photographed behind its fence": "is this info
// really relevant to show?"). How a tree reached us (our visit, a reader's
// photograph, tip or mail, with its date and number) stays in the data and
// leaves the page. A tree with nothing else keeps one plain line, so no page
// hides what it rests on. A sign or plaque IS a source: it stays, without who
// photographed it and when.
const OUR_VISIT = /^on-?site (visit|check)\b/i;
const FROM_A_READER = /^((a |the )?reader's\b|the reader who\b|reader submissions?\b|sent by a reader\b|photographs?\b[^:]*\bby a reader\b)/i;
function ownNote(s: string): string | null {
  if (OUR_VISIT.test(s)) return "Our own visit to the tree";
  if (FROM_A_READER.test(s)) return /photograph/i.test(s) ? "A visitor's photograph of the tree" : "A visitor's tip";
  return null;
}
function withoutHandling(s: string): string {
  return s
    .replace(/\s*\((sighting|submission|feedback|tip)[\s-][^)]*\)/gi, "")
    .replace(/\s*\(photographed by (a|the) reader[^)]*\)/gi, "")
    .replace(/[,;]?\s*photographed by (a|the) reader(,? (on )?\d{4}-\d{2}(-\d{2})?)?( and mailed \d{4}-\d{2}-\d{2})?/gi, "")
    .replace(/,?\s*(seen )?in (a|the) reader's photograph( through the app)?(, \d{4}-\d{2}-\d{2})?/gi, "")
    .replace(/\s*\(photograph mailed by (a|the) reader[^)]*\)/gi, "")
    .replace(/,?\s*sent by a [^,;:]*reader( on)? \d{4}-\d{2}-\d{2}/gi, "")
    .replace(/,\s*(\d+ m from|coordinate cross-checked against|from) (a|the) reader\b.*$/i, "")
    .replace(/,\s*cited by the reader\b/gi, "")
    .replace(/,?\s*through the app, \d{4}-\d{2}-\d{2}/gi, "")
    .replace(/,?\s*read (from our|in a reader's) photograph(, \d{4}-\d{2}-\d{2})?/gi, "")
    .replace(/,?\s*by mail \d{4}-\d{2}-\d{2}( (to|and) \d{4}-\d{2}-\d{2})*/gi, "");
}

function textLabel(raw: string): string {
  const names = registerNames();
  let s = withoutHandling(raw.trim());
  // A citation that OPENS on a register's slug (with or without the path).
  const m = s.match(/^(?:data\/registers\/)?([a-z0-9][a-z0-9-]+?)(?:\.json)?(?=[\s,(]|$)/);
  if (m && names.has(m[1])) s = names.get(m[1])! + s.slice(m[0].length);
  // A trailing pointer at our own file adds nothing the name before it lacks.
  s = s.replace(/,?\s*data\/registers\/[\w.-]+(\.json)?\b/g, "");
  // Bracketed alone, the pointer left "()" behind (2026-12-24).
  s = s.replace(/\s*\(\s*[,;]?\s*\)/g, "").replace(/\(\s*[,;]\s*/g, "(");
  s = s.replace(/^[\s,]+/, "").trim();
  if (s.length > 150) s = s.slice(0, 147).trimEnd() + "…";
  return s;
}

// A tree citing two articles on one site rendered the same host twice, which
// reads as a duplicate rather than as two sources (Lisbon's jacarandas cited
// A Mensagem twice on the day this shipped). Where a host repeats, the last
// meaningful path segment is added so the two are told apart.
//
// The hint is somebody else's slug printed as our text, so it must not carry a
// phrase our copy bans: "morrisarboretum.org, morris hidden gems" failed qa and
// held every deploy for eleven hours (2026-11-21/22), which hid the homepage's
// New from visitors row because the live build fell behind. Such a segment is
// skipped and the one before it named. The list is copy_rules.py's own, read at
// build time, so the bar stays written down once.
let BANNED: string[] | null = null;
function banned(): string[] {
  if (BANNED) return BANNED;
  BANNED = [];
  try {
    const py = fs.readFileSync(path.join(process.cwd(), "../scripts/copy_rules.py"), "utf-8");
    const m = py.match(/^BANNED_WORDS\s*=\s*\[([^\]]*)\]/m);
    if (m) BANNED = [...m[1].matchAll(/"([^"]+)"/g)].map((x) => x[1].toLowerCase());
  } catch { /* no scripts directory: nothing to skip */ }
  return BANNED;
}
function carriesBanned(hint: string): boolean {
  const h = hint.toLowerCase();
  // "must-see" is written with a hyphen in the list and a space in a hint.
  return banned().some((w) => h.includes(w) || h.includes(w.replace(/-/g, " ")));
}

function pathHint(url: string): string {
  try {
    const parts = new URL(url).pathname.split("/").filter(Boolean);
    for (let i = parts.length - 1; i >= 0; i--) {
      // Decoded, or a German article reads "Burgsdorff L%C3%A4rche" (2026-10-04).
      let seg = parts[i];
      try { seg = decodeURIComponent(seg); } catch { /* keep it as it came */ }
      const hint = seg.replace(/\.\w{2,5}$/, "").replace(/[-_]+/g, " ").trim();
      if (!hint) return "";
      if (carriesBanned(hint)) continue;
      return hint.length > 40 ? hint.slice(0, 39).trimEnd() + "…" : hint;
    }
    return "";
  } catch {
    return "";
  }
}

export function treeSources(tree: { verified_sources?: string[] }): TreeSource[] {
  const raw = tree.verified_sources ?? [];
  const seen = new Set<string>();
  const out: TreeSource[] = [];
  const hostCount = new Map<string, number>();
  let ours = "";
  for (const entry of raw) {
    const s = String(entry ?? "").trim();
    if (/^https?:\/\//i.test(s)) {
      const h = hostLabel(s.split(/\s/)[0]);
      hostCount.set(h, (hostCount.get(h) ?? 0) + 1);
    }
  }
  for (const entry of raw) {
    const s = String(entry ?? "").trim();
    if (!s) continue;
    if (seen.has(s)) continue;
    seen.add(s);
    const own = ownNote(s);
    if (own) { if (!ours) ours = own; continue; }
    if (/^https?:\/\//i.test(s)) {
      // "url (what it says)" is how 280 sources are written; the link is the
      // url alone, or the page linked to the whole line (found 2026-10-22).
      // A closing bracket stays when the url opened one ("..._(Baum)").
      let href = s.split(/\s/)[0].replace(/[,.;]+$/, "");
      while (href.endsWith(")") && (href.match(/\(/g) ?? []).length < (href.match(/\)/g) ?? []).length) {
        href = href.slice(0, -1);
      }
      const h = hostLabel(href);
      const hint = (hostCount.get(h) ?? 0) > 1 ? pathHint(href) : "";
      out.push({ href, label: hint ? `${h}, ${hint}` : h });
    } else {
      out.push({ label: textLabel(s) });
    }
  }
  if (!out.length && ours) out.push({ label: ours });
  return out;
}
