// What the trees-in-view list knows, for the city map (Hidde, 2026-11-26:
// one map on the website). A place's map fetches this file only once you
// leave the place, when its panel becomes the map's trees in view
// (lib/view-list-js.ts); /explore writes the same body into its own page.
// One file per language, since the list's words, place names and short ages
// are in the page's language. The body is lib/map-view-body.ts.
import { mapViewBody } from "../../../lib/map-view-body";
import { translatedLanguages } from "../../../lib/i18n";

export function getStaticPaths() {
  return ["en", ...translatedLanguages()].map((lang) => ({ params: { lang } }));
}

export async function GET({ params }: { params: { lang: string } }) {
  const body = await mapViewBody(params.lang);
  return new Response(JSON.stringify(body), { headers: { "Content-Type": "application/json" } });
}
