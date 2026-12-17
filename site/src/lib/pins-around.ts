// THE TREES AROUND ONE TREE, written into its page (2026-11-30). The tree
// page's small map (map-page-script.ts, the tree view) fetched every pin on
// the map, /api/pins.json (about 80 KB over the wire, 275 KB to read, plus the
// species file), to draw the three or four trees inside a 460 by 240 frame.
// Now the build hands each page its own neighbours: the same rows, the same
// pins (tree-pins-js.ts), a couple of kilobytes. Further than RADIUS_KM the
// small map has nothing to draw; a click opens the full map for that.
import { getCollection } from "astro:content";
import { cityIsOnMap, mapTrees } from "./trees";
import { usablePhoto } from "./images";
import { miniPin, pinPriority } from "./map";
import { savesOf } from "./saves";
import { speciesCommon } from "./species";
import { speciesIconKey } from "./species-icons";

/** [id, lng, lat, city slug, pin priority, pin drawing, paid, mini pin] */
export type AroundRow = [string, number, number, string, number, string, 0 | 1, 0 | 1];

const RADIUS_KM = 3;
const MAX_ROWS = 120;
const CELL = 0.05; // degrees, about 5 km north to south

let index: Promise<Map<string, AroundRow[]>> | null = null;

function cellKey(lat: number, lng: number) {
  return `${Math.floor(lat / CELL)}:${Math.floor(lng / CELL)}`;
}

async function build(): Promise<Map<string, AroundRow[]>> {
  const grid = new Map<string, AroundRow[]>();
  for (const entry of (await getCollection("cities")).filter(cityIsOnMap)) {
    for (const t of mapTrees(entry)) {
      const { longitude: x, latitude: y } = t.location;
      if (x == null || y == null) continue;
      const photo = Boolean(usablePhoto(t));
      const row: AroundRow = [t.id, Math.round(x * 1e5) / 1e5, Math.round(y * 1e5) / 1e5, entry.id,
        pinPriority(photo, savesOf(t.id)), speciesIconKey(speciesCommon(t) ?? "") || "broadleaf",
        t.paid_entry ? 1 : 0, miniPin(t.id, photo) ? 1 : 0];
      const k = cellKey(y, x);
      const list = grid.get(k);
      if (list) list.push(row); else grid.set(k, [row]);
    }
  }
  return grid;
}

function km(lat1: number, lng1: number, lat2: number, lng2: number) {
  const r = Math.PI / 180;
  const a = Math.sin(((lat2 - lat1) * r) / 2) ** 2 +
    Math.cos(lat1 * r) * Math.cos(lat2 * r) * Math.sin(((lng2 - lng1) * r) / 2) ** 2;
  return 12742 * Math.asin(Math.sqrt(a));
}

/** The trees within RADIUS_KM of a point, nearest first, the tree itself first
 * of all: the page draws it as the chosen pin (2026-12-17, below). */
export async function pinsAround(lat: number, lng: number, id: string): Promise<AroundRow[]> {
  if (!index) index = build();
  const grid = await index;
  const cy = Math.floor(lat / CELL), cx = Math.floor(lng / CELL);
  const found: [number, AroundRow][] = [];
  // A degree of longitude shrinks towards the poles: look as many cells
  // east and west as RADIUS_KM needs there.
  const wide = Math.min(8, Math.ceil(RADIUS_KM / Math.max(1, 111.32 * Math.cos((lat * Math.PI) / 180) * CELL)));
  for (let dy = -1; dy <= 1; dy++) {
    for (let dx = -wide; dx <= wide; dx++) {
      for (const row of grid.get(`${cy + dy}:${cx + dx}`) ?? []) {
        // THE TREE ITSELF IS THE CHOSEN PIN, never a dot beside a neighbour's
        // full pin (Hidde, 2026-12-17, "Ja, pas aan": on the Ashcombe Sweet
        // Chestnut the lawn chestnut 60 m away took the pin and the page's own
        // tree was the small dot, so the pin read as this tree).
        const d = row[0] === id ? -1 : km(lat, lng, row[2], row[1]);
        if (d <= RADIUS_KM) found.push([d, row]);
      }
    }
  }
  found.sort((a, b) => a[0] - b[0]);
  return found.slice(0, MAX_ROWS).map((f) => f[1]);
}
