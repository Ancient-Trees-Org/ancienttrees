// WHERE A PAGE WENT (the Google cut, Hidde, 2026-12-24). Trees and places
// without a page answer 404; 404.astro reads this once, on that page only, and
// takes a person to the tree or the place on the map. A crawler gets the 404
// and nothing else. Every tree and place on the map without a page is in it, so
// it needs no list to keep up: a page that returns drops out by itself.
//   t: "city/tree-slug" -> tree id
//   p: place slug -> [name, latitude, longitude]
//   k: country slug -> its name on the map
//   a: an older address -> the address it used to redirect to
import { getCollection } from "astro:content";
import { cityIsOnMap, mapTrees, treeHasPage, slugify } from "../../lib/trees";
import { placeHasPage } from "../../lib/place-page";
import { goneAddresses } from "../../lib/redirect-map";

export async function GET() {
  const t: Record<string, string> = {};
  const p: Record<string, [string, number, number]> = {};
  const k: Record<string, string> = {};
  for (const c of (await getCollection("cities")).filter(cityIsOnMap)) {
    const trees = mapTrees(c);
    for (const x of trees) if (!treeHasPage(x)) t[`${c.id}/${slugify(x.name)}`] = x.id;
    if (!placeHasPage(c.id)) {
      const mid = (f: "latitude" | "longitude") =>
        Math.round((trees.reduce((s, x) => s + (x.location[f] ?? 0), 0) / trees.length) * 1e4) / 1e4;
      p[c.id] = [c.data.city, mid("latitude"), mid("longitude")];
    }
  }
  for (const c of await getCollection("countries")) k[c.data.slug] = c.data.country;
  return new Response(JSON.stringify({ t, p, k, a: goneAddresses() }), { headers: { "Content-Type": "application/json" } });
}
