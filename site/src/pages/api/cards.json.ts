// Everything a tree card needs, keyed by tree id, in English. The body, and
// why it exists, is lib/cards-body.ts; the other languages are cards/[lang].json.
import { cardsBody } from "../../lib/cards-body";

export async function GET() {
  return new Response(JSON.stringify(await cardsBody("en")), { headers: { "Content-Type": "application/json" } });
}
