// Tree id to its story's first sentence, for the feed's one-by-one view
// (FeedPage.astro, lib/feed-page-js.ts): the line the app's Feed post prints
// under the tree's name (Feed.swift). Fetched only when that view opens, one
// file per language, for the trees the feed can show (lib/visitor-cards.ts
// storyLines(): those carrying a visitor's photograph).
import { storyLines } from "../../../lib/visitor-cards";
import { translatedLanguages } from "../../../lib/i18n";

export function getStaticPaths() {
  return ["en", ...translatedLanguages()].map((lang) => ({ params: { lang } }));
}

export async function GET({ params }: { params: { lang: string } }) {
  const body = await storyLines(params.lang);
  return new Response(JSON.stringify(body), { headers: { "Content-Type": "application/json; charset=utf-8" } });
}
