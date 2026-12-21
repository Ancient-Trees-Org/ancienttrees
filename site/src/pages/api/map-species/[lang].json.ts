// /api/map-species.json for a translated map: the same order and indexes, the names in its language.
import { mapSpeciesBody } from "../../../lib/map-species";
import { translatedLanguages } from "../../../lib/i18n";

export function getStaticPaths() {
  return translatedLanguages().map((lang) => ({ params: { lang } }));
}

export async function GET({ params }: { params: { lang: string } }) {
  return new Response(JSON.stringify(await mapSpeciesBody(params.lang)), { headers: { "Content-Type": "application/json" } });
}
