// A VISITOR'S PHOTOGRAPH ON A CARD, for the city page and the country page
// (2026-12-24): which photograph of a tree somebody gave us, and the line that
// says who took it and when. One author, so the two pages cannot drift.
import { photoLikeIds, readerPhotoId } from "./images";
import { ui } from "./i18n";
import { noteDay } from "./notes-built";
import { isOwnPhoto, ownPhotoDay } from "./visitor-photos";

type AnyPhoto = { url?: string | null; source?: string | null; status?: string | null; note?: string | null };

/** The first photograph on this tree that somebody gave to us: a reader's
 *  through the app, one mailed to us, or our own. scripts/findable.py
 *  visitor_photo() is the same test and decides what Google may list. */
export const ownShot = (t: any): AnyPhoto | undefined =>
  [t.photo, ...(t.photos ?? [])].find((p: any) => isOwnPhoto(p) && (p.status ?? "approved") === "approved");

/** The card's photograph is the visitor's own, so the name under it is true. */
export const cardTree = (t: any) => { const p = ownShot(t); return p ? { ...t, photo: p } : t; };

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export function byline(t: any): string {
  const p = ownShot(t) as any;
  if (!p) return "";
  const all = [t.photo, ...(t.photos ?? [])];
  const at = all.indexOf(p);
  const day = noteDay(ownPhotoDay(p), "en");
  const who = p.source === "mine" ? "Ancient Trees" : ui("en").noteVisitor;
  const words = `Photo: ${who}${day ? ` &middot; ${day}` : ""}`;
  const id = readerPhotoId(p);
  if (!id) return p.source === "mail" ? "" : words;
  return `<span data-photo-by="${esc(id)}" data-heart="${esc(photoLikeIds(all)[at] ?? id)}">${words}</span>`;
}
