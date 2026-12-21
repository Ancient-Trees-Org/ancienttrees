// The tree that opens by itself, once, after the location question: see
// lib/first-tree.ts. Read by the apps on a phone that has not been asked yet
// (Kit/FirstTree.swift, FirstTree.kt) and by the explore map when somebody asks
// for trees near them (lib/first-tree-js.ts). The position never leaves the
// device: the file is the same for everybody and the sum is done there.
import { firstTreeFeed } from "../../../lib/first-tree";
import { translatedLanguages } from "../../../lib/i18n";

export function getStaticPaths() {
  return ["en", ...translatedLanguages()].map((lang) => ({ params: { lang } }));
}

export async function GET({ params }: { params: { lang: string } }) {
  return new Response(JSON.stringify(await firstTreeFeed(params.lang)), {
    headers: { "Content-Type": "application/json; charset=utf-8" },
  });
}
