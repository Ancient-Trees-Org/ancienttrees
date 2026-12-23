// The tree whose photograph fronts a species, per English name: the choice
// /api/browse.json carries to the apps, for a page that needs only that
// (components/ProfileStats.astro). One species, one picture on every surface.
import { getCollection } from "astro:content";
import { cityIsInFeed, cityIsRenderable } from "./trees";
import { speciesFaceTree } from "./images";
import { groupTreesBySpecies, speciesPageSlugs } from "./species";

let made: Promise<Record<string, string>> | null = null;

export function speciesFaces(): Promise<Record<string, string>> {
  return (made ??= (async () => {
    const members = groupTreesBySpecies((await getCollection("cities")).filter(cityIsInFeed) as Parameters<typeof groupTreesBySpecies>[0]);
    const out: Record<string, string> = {};
    for (const s of await getCollection("species")) {
      const face = speciesFaceTree(s.data.face_tree_id, (members.get(s.data.common_name ?? "") ?? []).map((m) => m.tree));
      if (s.data.common_name && face?.id) out[s.data.common_name] = face.id;
    }
    return out;
  })());
}

/** English name -> slug, for every species with a page of its own. */
export async function speciesPages(): Promise<Record<string, string>> {
  return Object.fromEntries(speciesPageSlugs((await getCollection("cities")).filter(cityIsRenderable), await getCollection("species")));
}
