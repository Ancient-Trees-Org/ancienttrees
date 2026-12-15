// ONE VERSION FOR THE WHOLE CATALOGUE, the same word in /api/version.json and in
// /api/trees.json.
//
// A phone asks version.json, compares it with the version inside the trees.json it
// holds, and downloads everything when they differ. From 2026-08-28 version.json
// hashed all four feeds while trees.json still hashed the trees alone, so the two
// could never be equal: every launch and every return to the app, on both phones,
// downloaded and read the whole catalogue again. At 15.5 MB that filled an Android
// phone's memory and froze the app (feedback 2557, 2026-12-15). Both routes take
// the version from here, and qa.py check_one_catalogue_version holds them to it.
//
// The routes' own GET handlers are reused rather than their logic copied: a second
// description of what a feed contains would drift from the real one.
import { feedVersion } from "./app-feed";
import { GET as browseFeed } from "../pages/api/browse.json";
import { GET as speciesFeed } from "../pages/api/species.json";
import { GET as walksFeed } from "../pages/api/walks.json";

/** The version of everything the app downloads, for these trees. */
export async function catalogueVersion(trees: unknown[]): Promise<string> {
  const [browse, species, walks] = await Promise.all([
    browseFeed().then((r) => r.text()),
    speciesFeed().then((r) => r.text()),
    walksFeed().then((r) => r.text()),
  ]);
  return feedVersion(JSON.stringify(trees) + browse + species + walks);
}
