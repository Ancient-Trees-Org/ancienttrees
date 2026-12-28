// The tree that opens by itself, once, after the location question: see
// lib/first-tree.ts. Read by the apps on a phone that has not been asked yet
// (Kit/FirstTree.swift, FirstTree.kt). The position never leaves the device: the
// file is the same for everybody and the sum is done there. Korean is the apps'
// own language, the website has no Korean.
import { firstTreeFeed } from "../../../lib/first-tree";
import { translatedLanguages } from "../../../lib/i18n";

export function getStaticPaths() {
  return ["en", ...translatedLanguages(), "ko"].map((lang) => ({ params: { lang } }));
}

export async function GET({ params }: { params: { lang: string } }) {
  return new Response(JSON.stringify(await firstTreeFeed(params.lang)), {
    headers: { "Content-Type": "application/json; charset=utf-8" },
  });
}
