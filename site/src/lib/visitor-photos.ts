// OUR OWN PHOTOGRAPHS, TOLD TO SEARCH ENGINES (Hidde, 2026-11-27: "Ja, bouw 1
// en 2"). A photograph a visitor took at the tree exists nowhere else on the
// web, and it is the strongest thing a tree page has, but until today a
// crawler saw it only as one more <img>. Each one now travels in the tree
// page's structured data as an ImageObject (when, by whom in words, never a
// name), and the sitemap lists it under its page as an image:image
// (sitemap-integration.ts reads the contentUrls back out of the built page,
// so the rule lives here once).
//
// Whose counts: the same three sources thin_pages.unique_photo() calls ours,
// a reader's through the app ("contributor"), our own ("mine"), and one a
// person mailed us with their yes ("mail"). A Commons or Flickr photograph is
// on other sites too, so it stays a plain image url.

import { creditName, creditRequired, hosted } from "./images";

type Shot = {
  url?: string | null;
  source?: string | null;
  note?: string | null;
  license?: string | null;
  attribution?: string | null;
  taken_month?: number | null;
  sighting_id?: string | null;
};

const OURS = new Set(["contributor", "mine", "mail"]);

export function isOwnPhoto(p: Shot | null | undefined): boolean {
  return !!p?.url && OURS.has(p.source ?? "");
}

const day = (m: RegExpExecArray | null) => (m ? m[1] : null);

/** The day the photograph was taken, only where the note states it: "sent
 *  through the app (2026-11-16)" is the camera's own date. A date that
 *  disagrees with taken_month is no date. */
export function ownPhotoTaken(p: Shot): string | null {
  const d = day(/sent through the app \((20\d\d-\d\d-\d\d)\)/.exec(p.note ?? ""));
  return d && p.taken_month && Number(d.slice(5, 7)) !== p.taken_month ? null : d;
}

/** The day shown beside it: taken, else the day it reached us ("sent to Ancient
 *  Trees (2026-11-17, through the app)"). Never just any date in brackets: every
 *  note ends on our rule "No name is printed beside it (2026-09-04)", and 287
 *  tree pages told Google their photograph was from that day (2026-12-24). */
export function ownPhotoDay(p: Shot): string | null {
  return ownPhotoTaken(p) ?? day(/\((20\d\d-\d\d-\d\d), (?:through|by)\b/.exec(p.note ?? ""));
}

/** The day we looked at it and put it on the page. */
function ownPhotoPlaced(p: Shot): string | null {
  return day(/(?:approved(?: it)?|looked at|in its gallery)(?: on)? (20\d\d-\d\d-\d\d)/.exec(p.note ?? ""));
}

/** The photographer the page itself names under the picture (creditRequired),
 *  never a name it does not print: a photograph given by somebody was marked
 *  "a visitor" with our copyright for some 80 trees (2026-12-24). */
function named(p: Shot): string | null {
  return p.source !== "mine" && creditRequired(p.license) ? creditName(p.attribution) || null : null;
}

function byWhom(p: Shot): string {
  const who = named(p);
  if (who) return who;
  if (p.source === "mine") return "Ancient Trees";
  return "a visitor to the tree";
}

/** ImageObjects for the tree page's structured data, our own photographs
 *  only, in the order the page shows them. */
export function ownImageObjects(shots: Shot[], treeName: string, place: string): Record<string, unknown>[] {
  return shots.filter(isOwnPhoto).map((p) => {
    const taken = ownPhotoTaken(p), placed = ownPhotoPlaced(p);
    return {
      "@type": "ImageObject",
      // The address the file is served from: the Supabase bucket since
      // 2026-12-09 (images.ts hosted()), which the image sitemap repeats.
      contentUrl: hosted(p.url ?? ""),
      caption: `${treeName}, ${place}, ${named(p) ? "photographed by" : "photographed at the tree by"} ${byWhom(p)}`,
      creditText: named(p) ?? (p.source === "mine" ? "Ancient Trees" : "A visitor, via Ancient Trees"),
      copyrightNotice: named(p) ?? "Ancient Trees",
      // license, acquireLicensePage and creator (2026-12-15): Search Console
      // flagged all three as missing on image metadata. The terms are where
      // the rights are written down (a visitor keeps the copyright and gives
      // us permission; any other use needs a written licence from us), so
      // they answer both licence questions. creator stays words, never a name.
      license: "https://ancienttrees.app/terms",
      acquireLicensePage: "https://ancienttrees.app/terms",
      creator: p.source === "mine"
        ? { "@type": "Organization", name: "Ancient Trees" }
        : { "@type": "Person", name: named(p) ?? "A visitor to the tree" },
      ...(taken ? { dateCreated: taken } : {}),
      ...(placed ? { uploadDate: placed } : {}),
    };
  });
}
