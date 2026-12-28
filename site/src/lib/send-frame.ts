// WHICH PHOTOGRAPH STANDS FOR WHAT SOMEBODY SENT, for the apps' New from
// visitors row and page (Hidde, 2026-12-28: a sign as a tile, "in de feed is
// dit al verbeterd maar verbeter dit voor alles"). The apps look a sending up
// by the photograph that carries its id (FeedPhoto.sighting), so the id goes
// on the frame scripts/feed_publish.py best_frame() picks for the Feed, and
// on none when the sending shows only a sign or people posing. qa's
// check_a_visitors_tile_shows_the_tree() holds the built feed to that function.
import { readerPhotoId } from "./images";

type Shot = {
  sighting_id?: string | null;
  contributor_user_id?: string | null;
  unlinked?: boolean | null;
  width?: number | null;
  sign_subject?: boolean | null;
  people_subject?: boolean | null;
  tree_small?: boolean | null;
};

const SHARP = 288; // feed_publish.SHARP
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;

/** For each photograph of one tree, lead first: the sending it stands for, or null. */
export function sendingIds(photos: unknown[]): (string | null)[] {
  const shots = photos as Shot[];
  const ids = shots.map((p) => readerPhotoId(p));
  const out: (string | null)[] = shots.map(() => null);
  for (const id of new Set(ids)) {
    if (!id || !UUID.test(id)) continue;
    const all = shots.map((_, i) => i).filter((i) => ids[i] === id);
    const main = all.find((i) => String(shots[i].sighting_id).toLowerCase().trim() === id) ?? all[0];
    const own = all.filter((i) => i === main || (!shots[i].unlinked && shots[i].contributor_user_id === shots[main].contributor_user_id));
    // The page's lead when it is one of them, else the main one, else the page's order.
    const order = [...own.filter((i) => i === 0), main, ...own]
      .filter((i) => !shots[i].sign_subject && !shots[i].people_subject)
      .sort((a, b) => Number(!!shots[a].tree_small) - Number(!!shots[b].tree_small));
    const best = order.find((i) => (shots[i].width || SHARP) >= SHARP) ?? order[0];
    if (best !== undefined) out[best] = id;
  }
  return out;
}
