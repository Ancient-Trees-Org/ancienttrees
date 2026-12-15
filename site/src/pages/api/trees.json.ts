// Every mapped tree, for an app to download and keep. See lib/app-feed.ts for
// why this is one file and what the honesty fields are doing in it.
import { getCollection } from "astro:content";
import { cityIsInFeed } from "../../lib/trees";
import { FEED_LICENCE, feedTrees } from "../../lib/app-feed";
import { catalogueVersion } from "../../lib/catalogue-version";

export async function GET() {
  const cities = (await getCollection("cities")).filter(cityIsInFeed);
  const trees = feedTrees(cities);
  // The version of every feed, not of the trees alone: see lib/catalogue-version.ts.
  const version = await catalogueVersion(trees);
  return new Response(JSON.stringify({ version, licence: FEED_LICENCE, count: trees.length, trees }), {
    headers: { "Content-Type": "application/json" },
  });
}
