// SWITCHES THE APP FOLLOWS WITHOUT A RELEASE (Hidde, 2026-11-05: "kunnen we
// deze vragenlijst uit de app halen zonder een release"). One file,
// data/app-switches.json: the website reads it here at build time, and
// /api/version.json sends it to the app, which asks on every launch and every
// return (Kit/AppSwitches.swift). Remote Config's shape, without a service:
// a decision travels as data (CLAUDE.md, "Both surfaces by default").
//
// A missing file or key means ON, so a build never hides something by
// accident.
import fs from "node:fs";
import path from "node:path";
import { DATA } from "./data-dir";

export type SwitchName = "plus_ask" | "android_review_question" | "signin_wall" | "mail_consent" | "apple_sheet" | "push" | "large_photos";

let cached: Record<string, unknown> | null = null;

function load(): Record<string, unknown> {
  if (cached) return cached;
  try {
    cached = JSON.parse(fs.readFileSync(path.join(DATA, "app-switches.json"), "utf-8"));
  } catch {
    cached = {};
  }
  return cached!;
}

export function switchOn(name: SwitchName): boolean {
  // The one that starts OFF: nobody is asked for notifications before they can be sent.
  if (name === "push") return load()[name] === true;
  return load()[name] !== false;
}

/** How many digits the code in the sign-in mail has (Supabase's Email OTP length). */
export function codeLength(): number {
  return load()["code_length"] === 6 ? 6 : 8;
}

/** How many accounts in a hundred have notifications, 0 to 100; ours always (supabase/push.sql push_state). */
export function pushShare(name: "push_share" | "push_trees_share" = "push_share"): number {
  const n = load()[name];
  return typeof n === "number" ? Math.min(100, Math.max(0, Math.round(n))) : 0;
}

/** Every switch, for /api/version.json. */
export function switches(): Record<SwitchName, boolean> & { code_length: number; push_share: number; push_trees_share: number; push_trees_langs: string[] } {
  return {
    plus_ask: switchOn("plus_ask"),
    android_review_question: switchOn("android_review_question"),
    signin_wall: switchOn("signin_wall"),
    mail_consent: switchOn("mail_consent"),
    apple_sheet: switchOn("apple_sheet"),
    push: switchOn("push"),
    push_share: pushShare(),
    // Who also hears about trees to visit, and in which phone languages (scripts/push_send.py).
    push_trees_share: pushShare("push_trees_share"),
    push_trees_langs: (load()["push_trees_langs"] as string[] | undefined) ?? ["en"],
    // A number, not a switch: how many digits the sign-in mail's code has.
    code_length: codeLength(),
  };
}
