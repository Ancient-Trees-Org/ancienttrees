// The dataset an app reads, so new trees reach it without a new build
// (Hidde, 2026-08-18: "hoe zorgen we dat als wij meer bomen vinden dat die
// dan in de app komen zonder dat we een nieuwe app hoeven up te loaden?").
//
// The mechanism, and it is the ordinary one: an app ships with a snapshot so
// it works on first launch and offline, then asks a tiny version file whether
// anything changed, and pulls the full dataset only when it has. Data is not
// code, so none of this touches App Store review; a new SCREEN needs a new
// build, a new tree does not.
//
// One file rather than per-city chunks, measured rather than assumed: 1,377
// trees are 2.36 MB raw and 0.76 MB gzipped, and even several times that stays
// a single comfortable download. Chunking would buy nothing today and cost a
// second thing that can drift out of sync.
//
// The honesty fields ride along on purpose. location_precision travels with
// every tree so an app can say "we know the park, not the trunk" exactly where
// the website says it, and a photo carries its licence and attribution so an
// app cannot show the picture while dropping the credit the licence demands.
import { sendingIds } from "./send-frame";
import { ageShort } from "./age-short";
import { ageFact, ageKnown } from "./tree-facts";
import { ui } from "./i18n";
import { dayTrips, type DayTrip } from "./day-trips";
import type { CityEntry } from "./trees";
import { peakFor, seasonKey } from "./phenology";
import { colourMonths, isSeasonal, seasonOfShot, type Season } from "./seasons";
import { miniPin } from "./map";
import { feedTreesOf, slugify } from "./trees";
import { treeIsAppOnly } from "./app-first";
import { placeHasPage } from "./place-page";
import { usablePhoto, usablePhotos, thumbUrl, cardUrl, hosted, photoDims, creditRequired, creditName, creditText, heroFrame, readerPhotoId, photoLikeIds } from "./images";
import { savesOf } from "./saves";
import { readerSeen } from "./reader-edits";
import { BASE_URL } from "./schema";
import { latinRanges } from "./latin";
import { highlightRanks } from "./highlights";
import { treeTitles } from "./tree-titles";

/** The feed is read by an app on somebody's phone, which has no page to
 * resolve a relative path against. thumbUrl() returns "/photos/..." for the
 * photographs we host ourselves, so the feed absolutises. The website does
 * not: a relative src is correct there and one byte shorter. */
function absolute(u: string): string {
  return u.startsWith("/") ? `${BASE_URL}${u}` : u;
}

/** The one line every feed carries, because a JSON file travels further than
 *  a page does and arrives with no footer attached to it. It says who the
 *  records belong to and where the terms are, so nobody can take the dataset
 *  for open data by accident. Records, not facts: a fact about a tree belongs
 *  to nobody, the checked collection of them is ours. */
export const FEED_LICENCE =
  "(c) Ancient Trees, ancienttrees.app. Verified records, not open data: " +
  "reuse by permission, see ancienttrees.app/terms and ancienttrees.app/sources. " +
  "Photographs carry their own licences and credits, given per tree.";

export interface FeedTree {
  id: string;
  name: string;
  /** The title in the app's languages, where we have one for this exact English title (lib/tree-titles). */
  titles?: Record<string, string>;
  species: string | null;
  age: string | null;
  /// Numeric bounds where the city file has them: the app sorts an
  /// "oldest trees" shelf on these, which a prose age cannot do.
  age_min: number | null;
  age_max: number | null;
  /// The card's age, decided once here (age-short.ts) so the app does not
  /// decide it a second time in Swift. Null when there is nothing short to say.
  age_short: string | null;
  season_key: string | null;
  lat: number;
  lng: number;
  city: string;
  city_slug: string;
  country: string;
  neighbourhood: string | null;
  access: string | null;
  /// Getting there needs a ticket. The app puts a mark on the pin and the
  /// walk planner leaves these out.
  paid_entry?: boolean;
  transport: string | null;
  precision: string | null;
  best_time: unknown;
  /** The species' one peak of the year, already shifted for this tree's
   * latitude, with the animation its pin should run. One field, computed once
   * on the server, so the app and the website light up the same tree on the
   * same day rather than each deciding for itself (Hidde, 2026-08-21: app en
   * web gelijk trekken). Null where the species has no peak, and inside the
   * tropics, where phenologyFor refuses to guess a calendar at all. */
  peak: { months: number[]; effect: string; colour: string; level?: string } | null;
  story: string | null;
  /** The story's scientific names, as [start, end) UTF-16 offsets of the runs
   * to set in italics (latin.ts, 2026-10-12). An answer, not a rule: the app
   * draws exactly the runs the website draws. Sent only when there is one. */
  story_latin?: [number, number][];
  /** The one line that answers "which of the trees in front of me is it":
   * what this trunk, bark or setting has that its neighbours do not.
   * scripts/recognise.py already writes it and the website already prints it,
   * and it never travelled, which is the failure this feed exists to stop. It
   * is worth more on a phone than anywhere on the website, because the phone
   * is the surface where somebody is actually standing between two limes
   * trying to work out which one we mean. Null on most trees; a run adds them
   * a city at a time. */
  how_to_recognise: string | null;
  /** Around the trunk in WHOLE centimetres. Rounded here because 38 city-file
   * values carry a decimal (Hawaii's registers measure to the millimetre) and
   * the app decodes an Int: one 365.8 would make Swift reject the whole trees
   * array, and every phone would quietly stop updating. */
  girth_cm: number | null;
  /** How high it stands, in WHOLE centimetres for the same reason, beside age
   * and girth on the tree page (Hidde, 2026-12-16). Sent only when known. */
  height_cm?: number;
  /** The tree page's age as a number when there are no bounds: "~400" for
   * "about 400 years" (lib/tree-facts.ts). Sent only then. */
  age_fact?: string;
  /** True when we do not know the age at all (lib/tree-facts.ts ageKnown), so
   * the apps' "+ Add" spot names it beside a missing girth or height. An age we
   * know but show in no box is not missing, which a phone cannot tell from the
   * other fields. Sent only then (2026-12-18). */
  age_missing?: true;
  /** The age in words where there is no number ("several centuries"). */
  age_words?: string;
  /** The address line under Getting there, as the website prints it. */
  address?: string;
  /** Readers' Want to go saves, counts only (lib/saves.ts). The app's pin
   * order where two pins collide (TreeMap.swift pinPriority). */
  saves: number;
  /** A tree a reader added: its sighting id and what we last took in (Edit tree). */
  sid?: string;
  seen?: import("./reader-edits").Seen;
  /** Set only on a tree that is a day trip from its city (lib/day-trips.ts). */
  day_trip?: DayTrip;
  url: string;
  /** The photograph, with the two sizes a client actually paints and the
   * licence question already answered.
   *
   * `thumb` and `hero` exist because the app had its own copy of thumbUrl(),
   * hand-ported into Swift, and the first version of that port asked Wikimedia
   * for 800px and got a 400 back on every request: Wikimedia has served only
   * fixed buckets since 2024, the website had already probed which ones are
   * live, and a second implementation had to learn it again. A resolved url is
   * data. A bucket table is a rule, and a rule written twice drifts.
   *
   * `credit_required` is the same argument with a smaller blast radius. The web
   * asks whether the LICENCE obliges a name; the app's own version asked
   * whether the string contains "BY", which credits "Provided by the Fundacao
   * Mata do Bucaco" for a licence that obliges nothing. Four live photographs
   * disagreed across the two surfaces. */
  photo: FeedPhoto | null;
  /** The whole set, lead first, present only when there is more than one. */
  photos?: (FeedPhoto | null)[];
  /** The tree goes through the seasons (deciduous, outside the tropics), so
   * its page shows the Seasons row (seasons.ts; Hidde, 2026-10-31). Sent only
   * when true, and only on a tree with a photograph. */
  seasonal?: true;
  /** Drawn as a mini pin when the map is zoomed out (lib/map.ts miniPin). */
  mini?: true;
  /** One of its place's Highlights, the shelf above the list of every tree
   * (Hidde, 2026-11-05). The rule lives once in lib/highlights.ts, which the
   * website's city page reads too; sent only when true. */
  highlight?: true;
  /** Its place in the shelf, 0 first; sent with `highlight`. */
  highlight_rank?: number;
}

export interface FeedPhoto {
  url: string; license: string | null; attribution: string | null;
  width: number | null; height: number | null;
  thumb: string; hero: string; credit_required: boolean;
  attribution_short: string | null; credit_line: string | null; credit_url: string | null;
  /** The lead frame on a phone, width over height (heroFrame, images.ts). */
  frame: number;
  /** The month it was taken (scripts/photo_months.py), or null. */
  taken_month: number | null;
  /** The season that month is where the tree stands, flipped south of the
   * equator (seasons.ts), or null. The app files the photograph under it. */
  season: Season | null;
  /** The sightings row a visitor's photograph came from (bare uuid), else
   * null. New from visitors shows the tile with the photograph that row is,
   * not the tree's lead (Hidde, 2026-11-15). On the one photograph that
   * stands for the sending, never a sign (send-frame.ts, 2026-12-28). */
  sighting: string | null;
  /** The heart on this very picture (photoLikeIds, images.ts), null for a
   * photograph no reader sent. `by` names the sender and is shared by every
   * picture of one sending (2026-12-18). */
  like: string | null;
}

export function feedTrees(cities: CityEntry[]): FeedTree[] {
  const out: FeedTree[] = [];
  for (const city of cities) {
    // The app gets every tree with a story and a pin, app-only ones included
    // (./app-first): the website's renderableTrees would leave those out.
    const trips = dayTrips(city.data.city, feedTreesOf(city) as any);
    const ranks = highlightRanks(city.id, feedTreesOf(city) as any);
    for (const t of feedTreesOf(city)) {
      const loc = t.location ?? ({} as any);
      if (loc.latitude == null || loc.longitude == null) continue;
      const shots = usablePhotos(t);
      const p = shots[0] ?? null;
      const likes = photoLikeIds(shots);
      const sends = sendingIds(shots);
      out.push({
        id: t.id,
        name: t.name,
        ...(treeTitles(t.id, t.name) ? { titles: treeTitles(t.id, t.name)! } : {}),
        species: t.species ?? null,
        age: t.age_estimate ?? null,
        age_min: (t as any).age_min ?? null,
        age_max: (t as any).age_max ?? null,
        age_short: ageShort(t),
        lat: loc.latitude,
        lng: loc.longitude,
        city: city.data.city,
        city_slug: city.id,
        country: city.data.country,
        neighbourhood: loc.neighbourhood ?? null,
        access: t.access ?? null,
        ...(t.paid_entry ? { paid_entry: true } : {}),
        // Sent empty on purpose (Hidde, 2026-11-09, v1.27): the apps draw no
        // transport row when it is null, so this one line takes it off every
        // installed build. The data stays in data/cities/.
        transport: null,
        precision: t.location_precision ?? null,
        best_time: t.best_time ?? null,
        // The season chip's key ("bloom", "autumn", ...), decided once on the
        // server (phenology.ts seasonKey, 2026-10-04) so the app draws the same
        // tint without re-reading the label.
        season_key: seasonKey(t),
        peak: (() => {
          const pk = peakFor(t, loc.latitude);
          return pk?.map ? { months: pk.months, effect: pk.map.effect, colour: pk.map.colour, ...(pk.level ? { level: pk.level } : {}) } : null;
        })(),
        story: t.story ?? null,
        ...((runs) => (runs.length ? { story_latin: runs } : {}))(latinRanges(t.story ?? "")),
        how_to_recognise: (t as any).how_to_recognise ?? null,
        girth_cm: (() => {
          const g = Number((t as any).girth_cm);
          return Number.isFinite(g) && g > 0 ? Math.round(g) : null;
        })(),
        ...((h) => (Number.isFinite(h) && h > 0 ? { height_cm: Math.round(h * 100) } : {}))(Number((t as any).height_m)),
        ...((f) => (!(Number((t as any).age_min) > 0) && f ? (f.label === ui("en").factYearsOld ? { age_fact: f.value } : { age_words: f.value }) : {}))(ageFact(t, ui("en"), "en")),
        ...(ageKnown(t) ? {} : { age_missing: true as const }),
        ...(loc.address ? { address: String(loc.address) } : {}),
        saves: savesOf(t.id),
        // A TREE A READER ADDED carries the sighting it came from and the
        // reader's values we last took in (lib/reader-edits.ts), so their
        // phone can say "Your changes are pending" after Edit tree (Hidde,
        // 2026-11-30). Absent on every other tree.
        ...((r) => (r ? { sid: r.sid, seen: r.seen } : {}))(readerSeen(t.id)),
        // An app-only tree has no page yet: its link is the city map, or the
        // world map where the place has no page, with this tree's card open
        // (city-map-script.ts and world-js.ts read #tree=<id>), so a
        // share from the app lands somewhere true. The page's own url the
        // day a reader adds to it.
        url: treeIsAppOnly(t) ? `${placeHasPage(city.id) ? `/${city.id}` : "/explore"}#tree=${t.id}` : `/${city.id}/${slugify(t.name)}`,
        // No `register`: the official register is shown on the website only,
        // in the tree's sources (Hidde, 2026-10-08: remove from the app).
        ...(trips.get(t.id) ? { day_trip: trips.get(t.id) } : {}),
        photo: resolvePhoto(p, loc.latitude, colourMonths(t), undefined, likes[0], sends[0]),
        // MORE THAN ONE PHOTOGRAPH (2026-09-12). Sent only when there IS more
        // than one, so 3000-odd single-photograph trees pay nothing for a
        // feature they do not use, and it carries the FULL set, lead first, so
        // the phone's rule is "photos if it is there, else [photo]" rather
        // than a join it could get wrong.
        //
        // Every entry arrives already resolved, thumb, hero and credit line
        // included, by the same function that resolves the lead. That is the
        // answer-not-rule ruling of 2026-08-25 applied to the thing it was
        // written about: the last time the app re-decided which photograph to
        // show and how to credit it, one city wore two faces and four
        // photographs disagreed across the two surfaces.
        ...(shots.length > 1
          ? { photos: shots.map((x, i) => resolvePhoto(x, loc.latitude, colourMonths(t), heroFrame(p), likes[i], sends[i])).filter(Boolean) }
          : {}),
        ...(p?.url && isSeasonal(t, loc.latitude) ? { seasonal: true as const } : {}),
        // A mini pin when the map is zoomed out (lib/map.ts miniPin).
        ...(miniPin(t.id, Boolean(p?.url)) ? { mini: true as const } : {}),
        // A Highlight of its place (lib/highlights.ts), the same answer the
        // website's city page draws.
        ...(ranks.has(t.id) ? { highlight: true as const, highlight_rank: ranks.get(t.id)! } : {}),
      });
    }
  }
  out.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  return out;
}

/** `frame`: the shape of the hero frame this photo is swiped inside (the lead's,
 *  heroFrame). A photo much wider than that frame is cropped by height, so
 *  the 1200 copy stretches on a phone; it asks for 1920 instead (our own
 *  photographs top out at the 1600 original, Wikimedia serves its 1920).
 *  Hidde, 2026-12-09, the Cmurek linden, option 2: crop, but sharp; the
 *  website does the same with coverSizes. */
const WIDER_THAN_FRAME = 1.2;

function resolvePhoto(p: ReturnType<typeof usablePhoto>, lat: number, colour?: number[], frame?: number, like?: string | null, sending?: string | null): FeedPhoto | null {
  const dims = photoDims(p);
  const wide = !!(frame && dims.width && dims.width / dims.height / frame > WIDER_THAN_FRAME);
  return p?.url
    ? {
      // Where a phone loads it: the photo viewer zooms into this file
      // (PhotoViewer.swift, its `original`), so ours points at the bucket too.
      url: hosted(p.url),
      license: p.license ?? null,
      attribution: p.attribution ?? "",
      // So a client can lay out a list before the first byte of image
      // arrives, and can tell when a file changed underneath us.
      width: (p as any).width ?? null,
      height: (p as any).height ?? null,
      // Card size and full-width size, resolved here so no client
      // needs to know how Wikimedia names a thumbnail.
      thumb: absolute(cardUrl(p.url)),
      // 1280, not 960. A hero fills the width of the phone, which is
      // about 1180 physical pixels on a 3x screen, and 960 was not a
      // considered choice: it was the largest Wikimedia width anyone
      // here had probed. 1280 and 1920 are served too (re-probed
      // 2026-09-03), so the cap was ours rather than theirs.
      //
      // Only the hero moves. A hero is one image on one screen and
      // never bursts, which is why it may come straight from Wikimedia;
      // the card is what a shelf loads by the dozen and it stays on our
      // own domain at the width we host.
      // 1200, not 1280 (2026-12-08): our own photographs have a 1200 copy
      // from the deploy and none at 1280, so 1280 handed the app the 1600
      // pixel original. Wikimedia still answers 1200 with its 1280 bucket.
      hero: absolute(thumbUrl(p.url, wide ? 1920 : 1200)),
      credit_required: creditRequired(p.license),
      // The name as it should be PRINTED, host dropped. The trimming
      // rule lived in Swift and the website printed the long form, so
      // one photograph was credited two ways (Hidde, 2026-08-26, asked
      // which wins: "ingekort natuurlijk").
      attribution_short: creditName(p.attribution) ?? "",
      // The finished line, name and terms together, because the app
      // was joining those two itself and a gift breaks that join: its
      // licence field is a sentence ("Provided by Paulo V. Araujo
      // (Dias com Arvores), all rights reserved") rather than a label,
      // so the phone printed the giver's name twice and the words "all
      // rights reserved" under a photograph he gave us. An answer in
      // the feed, not a rule written twice.
      credit_line: creditText(p.attribution, p.license) ?? "",
      credit_url: p.attribution_url ?? null,
      // How tall the photograph stands on the tree page, decided once for
      // both surfaces (Hidde, 2026-10-13, option A2). The app draws it.
      frame: heroFrame(p),
      // Discover's season hero shows a tree only when its photograph was
      // taken in the tree's best months (Hidde, 2026-10-13).
      taken_month: (p as any).taken_month ?? null,
      season: seasonOfShot(p as any, lat, colour),
      sighting: sending ?? null,
      // Whose photograph this is, asked of the server by this id (the app's
      // photo credit, Hidde 2026-11-17; supabase/reader-names.sql).
      by: readerPhotoId(p),
      like: like ?? null,
      }
    : null;
}

/** A short content hash, so the version changes exactly when the data does
 *  and never merely because a build ran. */
export async function feedVersion(body: string): Promise<string> {
  const bytes = new TextEncoder().encode(body);
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  return [...new Uint8Array(digest)].slice(0, 8)
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
}
