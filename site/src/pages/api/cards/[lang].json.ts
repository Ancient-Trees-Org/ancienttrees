// /api/cards.json for a translated page (lib/cards-body.ts).
import { cardsBody } from "../../../lib/cards-body";
import { translatedLanguages } from "../../../lib/i18n";

export function getStaticPaths() {
  return translatedLanguages().map((lang) => ({ params: { lang } }));
}

export async function GET({ params }: { params: { lang: string } }) {
  return new Response(JSON.stringify(await cardsBody(params.lang)), { headers: { "Content-Type": "application/json" } });
}
