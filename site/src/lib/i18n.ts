// Translated-page infrastructure, built 2026-08-10 on Hidde's direction: a
// small Spanish test (Malaga, the one city with measured Spanish search
// demand: "árboles históricos de málaga", 20 impressions at position 74,
// zero clicks) inside a structure that scales to more languages if the test
// works. The long-term shape is the industry-standard one and nothing
// cleverer: language subdirectories (/es/malaga) plus reciprocal hreflang
// links, so Google serves the right language and never reads the pair as
// duplicate content. A translation is an OVERLAY on the English city file:
// data/i18n/<lang>/<slug>.json carries only the translated text, and every
// coordinate, photo, licence and walk stays in the one canonical city file,
// so a pin corrected in English is corrected everywhere.
import fs from "node:fs";
import { isNoindexed } from "./noindex";
import path from "node:path";
import { DATA } from "./data-dir";
import { BASE_URL } from "./schema";
import { cityHasQuestionPage } from "./question-page";
import { renderableTrees } from "./trees";

export interface TreeTranslation {
  name: string;
  species: string;
  age_estimate: string;
  access: string;
  transport: string;
  story: string;
}

export interface CityTranslation {
  city: string;
  title: string;
  meta_description: string;
  intro: string;
  question_title: string;
  question_meta: string;
  question_answer: string;
  question_context: string;
  faq: { q: string; a: string }[];
  trees: Record<string, TreeTranslation>;
}

/** Language subdirectories under data/i18n that actually exist. */
export function translatedLanguages(): string[] {
  const dir = path.join(DATA, "i18n");
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir).filter((d) => fs.statSync(path.join(dir, d)).isDirectory());
}

/** TRANSLATIONS TRIMMED (Hidde, 2026-11-05: "de website hard terugtrimmen").
 *
 * An overlay in data/i18n/<lang>/<city>.json builds only when the pair is on
 * data/translations-kept.json: the 64 of 111 city-language pairs Google still
 * showed between 11-01 and 11-04, after it took the site back on 11-04 with a
 * site-level judgement our October clean-up had not reached (Google reads
 * this site at ~145 requests a day; a noindexed page still costs a visit, a
 * page that is not built costs nothing). Every other overlay stays on disk
 * unbuilt, and its URLs redirect to the English pages exactly as the fallback
 * pages have since 2026-10-09 (redirect-map.ts reads languagesForCity, so the
 * stubs follow by themselves). This reverses the 2026-10-01 call to keep
 * every translation, said out loud that day. Add a pair to the file to bring
 * a city back; delete the file to bring every overlay back. */
let keptPairs: Set<string> | null | undefined;
function overlayBuilt(lang: string, slug: string): boolean {
  if (keptPairs === undefined) {
    try {
      const doc = JSON.parse(fs.readFileSync(path.join(DATA, "translations-kept.json"), "utf-8"));
      keptPairs = new Set<string>((doc.kept ?? []).map((k: any) => `${k.lang}/${k.city}`));
    } catch {
      keptPairs = null; // no file: every overlay builds, the older behaviour
    }
  }
  return keptPairs === null || keptPairs.has(`${lang}/${slug}`);
}

/** City slugs translated into `lang`, and built (see overlayBuilt). */
export function translatedCities(lang: string): string[] {
  const dir = path.join(DATA, "i18n", lang);
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir).filter((f) => f.endsWith(".json")).map((f) => f.slice(0, -5))
    .filter((slug) => overlayBuilt(lang, slug));
}

export function cityTranslation(lang: string, slug: string): CityTranslation | null {
  const p = path.join(DATA, "i18n", lang, `${slug}.json`);
  if (!fs.existsSync(p)) return null;
  return JSON.parse(fs.readFileSync(p, "utf-8")) as CityTranslation;
}

/** The question page's slug per language. English pages live at
 * /{city}/oldest-tree; a translated question page takes the phrase people
 * actually search in that language rather than an English path segment. */
export const QUESTION_SLUG: Record<string, string> = {
  es: "arbol-mas-antiguo",
  it: "albero-piu-antico",
  nl: "oudste-boom",
  de: "aeltester-baum",
  pt: "arvore-mais-antiga",
  fr: "arbre-le-plus-vieux",
  ja: "saiko-rei-no-ki",
};

/** The visible "this page also exists in X" line, in the TARGET language.
 * It sits on the English page, so it has to read as an invitation to a
 * speaker of that language rather than as English telling them a translation
 * exists somewhere. */
export const LANG_INVITE: Record<string, string> = {
  es: "Esta página también está disponible",
  it: "Questa pagina è disponibile anche",
  nl: "Deze pagina is ook beschikbaar",
  de: "Diese Seite gibt es auch",
  pt: "Esta página também está disponível",
  fr: "Cette page est également disponible",
  ja: "このページは次の言語でもご覧いただけます",
};

/** Page chrome, per language.
 *
 * Extracted 2026-08-22 when Contract J went from one language to seven. Until
 * then the Spanish templates carried these ~20 strings inline, which was the
 * right call for a single test and becomes a maintenance bug at seven: the
 * same sentence would live in seven files and drift in six of them.
 *
 * `ui(lang)` falls back to English per KEY rather than per language, so a
 * language ships with whatever is written and shows English for the rest
 * instead of failing to build. That is deliberate and is what Contract J
 * means by chrome debt being named rather than silent: an untranslated button
 * is visible to anyone looking at the page, where a missing one is not.
 *
 * These are UI labels only. Every sentence a reader is meant to READ comes
 * from data/i18n/<lang>/<slug>.json and is hand-written per city.
 */
export interface UIStrings {
  home: string;
  backToTrees: (n: number) => string;
  treesOnMap: (n: number) => string;
  /** The whole H1, not a prefix: Japanese puts the qualifier AFTER the place
   * name, so a prefix plus a city name cannot express it. */
  heading: (city: string) => string;
  readMore: string;
  visitedOf: (n: number, city: string) => string;
  seeCollection: string;
  mappingAll: string;
  missingOrWrong: (city: string) => string;
  tellUs: string;
  faqHeading: string;
  moreOnOldest: string;
  /** City page foot: the eight closest cities, then a link to /cities. */
  nearbyCities: string;
  allCities: string;
  oldestQuestion: (city: string) => string;
  fullAnswer: string;
  suggestTree: string;
  sendIt: string;
  walkRoutes: string;
  inTheApp: string;
  /** The app block that sits low on tree and city pages. Translated on
   *  2026-09-12: it was English-only, so a reader who had read a whole page
   *  in their language met the one paragraph asking something of them in
   *  another. Translation of the copy already on the English page, not new
   *  copy. PRODUCT_COPY.md still governs the English. */
  appPitchTreeTitle: string;
  appPitchTreeBody: string;
  appPitchCityTitle: string;
  appPitchCityBody: string;
  /** The city pitch where hasWalksPage() is false: no walk promised. */
  appPitchCityBodyNoWalks: string;
  getTheApp: string;
  whereAmI: string;
  cardMore: string;
  cardSave: string;
  cardSaved: string;
  noteLike: string;
  noteLiked: string;
  photoLike: string;
  photoLiked: string;
  worthTheVisit: string;
  photoHeartsOne: string;
  photoHeartsMany: string;
  photoHeartsWho: string;
  activityIntro: string;
  activityEmpty: string;
  activityOne: string;
  activityTwo: string;
  activityMore: string;
  activityNew: string;
  activityEarlier: string;
  activityFollow: string;
  activityFollowBack: string;
  activityFollowing: string;
  walkMoreTrees: (city: string) => string;
  whatElseStands: (city: string) => string;
  allTreesLink: (n: number, city: string) => string;
  orDiscover: string;
  whichIsOldest: (city: string) => string;
  moreTrees: string;
  oldestTreeCrumb: string;
  fullStory: string;
  cityHasMore: (city: string) => string;
  /** The full stop that closes the "more trees in this city" sentence on a
   *  question page. A string rather than a literal because Japanese ends a
   *  sentence with \u3002 and not with a dot. It used to be a clause promising
   *  "with a walking route that passes several of them", which stopped being
   *  true on 2026-09-02 when the walks left the website for the app. */
  sentenceEnd: string;
  /** The photo credit line, label and name together, because the label's
   *  punctuation is part of the language: French wants a space before its
   *  colon and Japanese a full-width one. */
  photoCredit: (credit: string) => string;
  /** The short age on a list card (age-short.ts, 2026-10-04): "250 years",
   *  "135-175 years". The figure arrives already formatted. */
  ageYears: (n: string) => string;
  /** The season chip's words (phenology.ts seasonChip, 2026-10-04): the moment
   *  named in sentence case, shown only while it is true. */
  seasonChip: Record<string, string>;
  /** The "Seen" pill in a card's tag row (2026-10-04), the app's own word. */
  seenChip: string;
  /** The ambassador line under a city intro (2026-10-02): a reader who looks
   *  after the place and consented to be named. Nothing prints without that
   *  consent, so this string is only ever reached with a real name. */
  /** The grey line UNDER the ambassador's name, komoot's person row (2026-10-03,
   *  Hidde: "follow the design way of komoot"): avatar, name in bold, one small
   *  line saying what they are. Where the noun would be gendered the line says
   *  what they do instead, so one string serves any name. */
  ambassadorRole: (place: string) => string;
  /** Find people's list under an empty field (2026-11-04, the app's
   *  Suggested): its eyebrow, and the line under somebody who
   *  photographed trees in a place you saved or collected. */
  peopleSuggested: string;
  peoplePhotographed: (n: number, place: string) => string;
  peoplePhotographedAny: (n: number) => string;
  /** The ambassador row in the city page's white box (direction C, Hidde,
   *  2026-11-05). Nobody yet: one line that opens the request. Somebody looks
   *  after the place but is not named: the same row asks for "a" second one.
   *  A named person: their name, "{place} ambassador" under it and, on the
   *  last person, "Become one too" as the link to the same request. The last
   *  string is what the ask says once sent. */
  ambassadorBecomeThe: (place: string) => string;
  ambassadorBecomeA: (place: string) => string;
  ambassadorOf: (place: string) => string;
  ambassadorBecomeOneToo: string;
  ambassadorApplied: string;
  ambassadorAskTitle: (place: string) => string;
  /** The sheet title where somebody already looks after the place (Hidde,
   *  2026-10-27: a second may still sign up). */
  ambassadorJoinTitle: (place: string) => string;
  /** The list of a place's ambassadors, for a screen reader. */
  ambassadorsLabel: string;
  ambassadorAskBody: string;
  /** What an ambassador does, one line each, in the dialog (2026-10-08). */
  ambassadorAskPoints: string[];
  ambassadorAskSend: string;
  ambassadorNotNow: string;
  ambassadorSentTitle: string;
  ambassadorSentBody: string;
  ambassadorWriteTo: (email: string) => string;
  ambassadorDone: string;
  /** The Ancient Trees Plus question (Hidde, 2026-11-04): a row under the
   *  ambassador on every city page, then three steps in the one sheet. Nothing
   *  is sold; the answers are anonymous (supabase/plus-answers.sql). */
  plusRowTitle: string;
  /** The Plus row itself, one line in the city page's white box (2026-11-05). */
  plusRow: string;
  /** The city page's two section heads (direction C, 2026-11-05): the
   *  photographed trees first (lib/highlights.ts), then every tree. */
  highlights: string;
  allTrees: (n: number) => string;
  /** The explore map's list heading (Airbnb's count, 2026-11-06): how many
   *  trees the map shows, "22 trees". */
  treesInView: (n: number) => string;
  /** Under the explore list when it stops before every tree in view. */
  zoomForMore: string;
  /** An app-only tree's row (lib/app-first.ts): no page, its story is in the app. */
  readInApp: string;
  plusAskBody: string;
  plusIdeaPh: string;
  plusNext: string;
  /** The open step's button while the field is empty. */
  plusSkip: string;
  plusChoiceTitle: string;
  /** Under the choice title: up to two (Hidde, 2026-11-05). */
  plusPickTwo: string;
  /** The four options, keyed as the database stores them; shown shuffled. */
  plusOptions: { walks: string; offline: string; season: string; log: string };
  /** "Something else", then a field (Hidde, 2026-11-05). */
  plusOther: string;
  plusOtherPh: string;
  plusSend: string;
  plusThanksTitle: string;
  plusThanksBody: string;
  plusTellMe: string;
  plusNoThanks: string;
  plusOnListTitle: string;
  plusDone: string;
  /** The photo viewer, added 2026-09-03. `photoOpen` labels the button the
   *  photograph itself becomes, `photoFull` is the step Wikipedia's Media
   *  Viewer puts one click further in: the original file at full resolution. */
  photoOpen: string;
  /** Paging through a tree's photographs, added 2026-09-12 when trees gained
   *  more than one. `photoNumber` is both the counter in the lightbox and the
   *  label on a thumbnail, so a screen reader hears "Photograph 2 of 3" rather
   *  than a second unnamed button. */
  photoPrev: string;
  photoNext: string;
  photoNumber: (n: number, total: number) => string;
  /** The alt text on Apple's App Store badge, added 2026-09-03. It says what
   * the control DOES, because a screen reader announcing "Download on the App
   * Store badge" describes a picture rather than an action. */
  appStoreBadge: string;
  /** The three-way "get the app" widget, added 2026-09-03 on Hidde's ask: an
   * Android visitor sees a waitlist (there is no Android app), a desktop
   * visitor sees a QR code (the AllTrails convention), an iOS visitor sees
   * the badge above and needs none of these. */
  /** The AllTrails-style download overlay's own two strings (2026-09-03):
   * the title above the QR, and the Android variant's headline. */
  openInApp: string;
  androidTitle: string;
  androidNote: string;
  emailLabel: string;
  notifyMe: string;
  waitlistSent: string;
  scanToOpen: string;
  photoClose: string;
  photoFull: string;
  distanceAway: (d: string) => string;
  /** The factual opening of a tree page's meta description: what it is,
   *  how old, where. Contract B's "answer" half, per language, because
   *  the word order differs and a template cannot be translated word for
   *  word. `age` is already a bare number and may be empty. */
  /** The answer-first opening of a tree page's meta description. `size` is
   *  supplied only when there is no age: a girth or a height in metres, so a
   *  tree nobody has dated still opens on a fact instead of repeating its own
   *  title (2026-09-08). Render the number with this language's own decimal
   *  separator; the caller passes it unformatted for exactly that reason. */
  metaLead: (species: string, age: string, where: string,
             size?: { girth?: number; height?: number }) => string;
  /** The short editorial tag beside a tree's name on a card. Keyed by the
   *  English value in data/cities, because that is what the canonical file
   *  holds; an unlisted label falls back to the English rather than
   *  disappearing, which is what it did before this existed. */
  treeLabels: Record<string, string>;
  labelSpecies: string;
  /** The fact-card row naming the official register a tree is listed in (lib/official-register.ts). */
  labelRegister: string;
  labelGirth: string;
  labelHeight: string;
  /** The collect button on the tree page, one word beside Save (the apps' tab word). */
  collectShort: string;
  /** The row to the place's or the country's own list, under the nearby trees. */
  treesIn: (place: string) => string;
  /** Opens the rest of the notes, after the first three. */
  notesAll: (n: number) => string;
  labelAge: string;
  labelLocation: string;
  labelAccess: string;
  labelGettingThere: string;
  factAge: string;
  /** The label over a numeric age, which carries the unit so the value does
   *  not repeat it (2026-09-04). */
  factYearsOld: string;
  factPin: string;
  /** The line under the two columns: it carries words, which is why it is a
   *  line rather than a column. */
  locApprox: string;
  ticketNeeded: string;
  pinExact: string;
  pinApproximate: string;
  discoverMore: string;
  sourcesHeading: string;
  /** Under the Sources heading. Since 2026-10-22 it also says HOW the story
   *  was made (written with AI, from the sources and what visitors tell us; Hidde's
   *  own wording, 2026-12-16), the disclosure Google's
   *  content guidance asks for where a reader would wonder; the about page
   *  says the same. */
  sourcesLine: string;
  /** Link under the sources to /about (2026-10-01). */
  howWeCheck: string;
  takeMeThere: string;
  /** A dropped pin on a map (tree-map-js.ts, 2026-11-22): its card title, the add button, directions. */
  droppedPin: string;
  droppedAdd: string;
  droppedDirections: string;
  /** The app's tree page on the web (2026-09-24): the Open-in-the-app CTA, the
   *  corner map, the maps-app choice and the drag-the-pin correction. */
  showOnMap: string;
  showPhoto: string;
  openFullMap: string;
  dirTitle: string;
  noPhotoYet: string;
  pinShowUs: string;
  pinTitle: string;
  pinHelp: string;
  pinZoom: string;
  pinMoved: (m: number) => string;
  pinSend: string;
  pinSending: string;
  pinDone: string;
  pinFailed: string;
  pinNeedsAccount: string;
  cancel: string;
  /** The two maps apps by the names each language's store gives them. */
  appleMaps: string;
  /** The back arrow on a tree page's photograph (AllTrails' mobile web). */
  goBack: string;
  /** The Discover more chip to a city's question page, a name like the others. */
  chipOldest: string;
  googleMaps: string;
  /** The tree page's collect button, the app's "Collect this tree" word for
   *  word (Hidde, 2026-10-15: "mark as collected is just the wrong wording";
   *  collecting needs a photograph, so it is an act, not a tick). */
  seenIt: string;
  worthItAsk: (name: string) => string;
  worthItDone: (name: string) => string;
  seenItDone: string;
  /** THE COLLECT SHEET on the tree page (2026-10-10, Hidde: "make the collect
   *  this tree and uncollect more consistent on web and app"). The app's
   *  TreeDetail.swift collectChoice, word for word. */
  collectTitle: (n: string) => string;
  collectLead: string;
  collectPhoto: string;
  /** The collect sheet's camera and library buttons on a phone (2026-10-10);
   *  collectPhoto is the one file button a laptop shows. */
  collectCamera: string;
  collectLibrary: string;
  collectNoPhoto: string;
  collectedTitle: (n: string) => string;
  collectedOn: (d: string) => string;
  uncollect: string;
  /** The snackbar after removing, with Undo (2026-10-10). */
  uncollected: string;
  uncollectQ: (n: string) => string;
  uncollectBody: string;
  uncollectYes: string;
  keepIt: string;
  nearbyTrees: string;
  somethingWrong: string;
  suggestAnother: string;
  /** The share control's accessible name. */
  share: string;
  /** What the share button says after it has copied the link, for the
   *  browsers with no system share sheet. Heard rather than read, and still
   *  one of seven languages. */
  shareCopied: string;
  /** The link in the help block. It says what it does rather than naming a
   *  fault, because the worth-it control right above it already asks about
   *  faults and two entry points for one intent is how the English page read
   *  until 2026-09-11. */
  correctDetail: string;
  /** The worth-it control, ported to the other seven languages on 2026-09-12.
   *  Every string here is a TRANSLATION of copy that was already on the
   *  English page, never new copy: the control itself is unchanged. */
  worthVote: (treeName: string) => string;
  worthReport: string;
  worthWhatsWrong: string;
  worthDead: string;
  worthDeadQ: string;
  worthDeadPh: string;
  worthWrongLoc: string;
  worthWrongLocQ: string;
  worthWrongLocPh: string;
  worthWhichTree: string;
  worthWhichTreeQ: string;
  worthWhichTreePh: string;
  worthCouldNotReach: string;
  worthCouldNotReachQ: string;
  worthCouldNotReachPh: string;
  worthTwice: string;
  worthTwiceQ: string;
  worthTwicePh: string;
  worthSomethingElse: string;
  /** Report menu: opens the copyright notice form (2026-12-06, Google Maps' photo report). */
  worthMine: string;
  worthSomethingElseQ: string;
  worthSomethingElsePh: string;
  worthThanks: string;
  /** The second thanks, after the optional detail has been sent. It is a
   *  different sentence from worthThanks on purpose: the reader has now given
   *  us something to work with. */
  worthThanksDetail: string;
  worthDetailLabel: string;
  worthSend: string;
  actions: string;
  unknownAge: string;
  approxLocationChip: string;
  noPhotoLicence: string;
  /** The AddPhoto control's own button, read by ADD_PHOTO_JS off a data
   *  attribute rather than hardcoded, so a translated page shows this
   *  language's words instead of silently falling back to English
   *  (REVIEW.md 2026-09-23 WARN: the control shipped English-only). */
  addPhotoBtn: string;
  /** Same control, offered quietly on a tree that already has a photograph. */
  addPhotoBtnQuiet: string;
  /** The second sentence beside noPhotoLicence, now that there is a real
   *  button to point at rather than a dead link to /contribute. */
  photoCanGoHere: string;
  addPhotoSignIn: string;
  addPhotoSending: string;
  addPhotoBadFile: string;
  addPhotoThanks: string;
  addPhotoFailed: string;
  /** One line under the button: only the reader's own photographs (2026-09-24). */
  /** The lasting state of a photograph somebody sent of this tree, written
   *  beside the control on every later visit (CONVENTIONS.md, "Landing after
   *  you have added something"): waiting, or on the page. Same words as the
   *  app's Sighting.photoState. */
  addPhotoWaiting: string;
  /** The heading over a city's day-trip trees (lib/day-trips.ts). */
  dayTripAway: string;
  /** "Jaegersborg Dyrehave, 12 km north". `dir` arrives in English. */
  dayTripWhere: (place: string, km: number, dir: string) => string;
  addPhotoOnPage: string;
  /** Heading over your own photographs of this tree, the app's "Your photograph". */
  yourPhoto: string;
  yourPhotos: string;
  /** Your own photograph's More button, and the sheet that deletes it (Google Maps: More, Delete this photo). */
  photoMore: string;
  /** Asked before a photograph that looks like a screenshot is sent (OwnPhotoSheet.astro). */
  ownPhotoTitle: string;
  ownPhotoBody: string;
  ownPhotoYes: string;
  ownPhotoNo: string;
  photoDeleteTitle: string;
  photoDeleteBody: string;
  photoDeleteBtn: string;
  photoDeleted: string;
  /** The link from the acknowledgement to where the photograph now lives. */
  addPhotoSeeMine: string;
  addPhotoShare: string;
  /** What goes beside the share card (2026-12-18): who photographed the tree,
   *  and who put it on the map. The apps' own two lines. */
  sharePhotoText: (tree: string, city: string) => string;
  shareAddedText: string;
  /** The optional second photograph when somebody adds a tree: the sign
   *  beside it, which names the species, often the age and the tree itself
   *  (Hidde, 2026-09-24). Same words as the app's describe form. */
  havePhotographed: string;
  havePhotographedLine: string;
  goNote: string;
  /** The honesty note on a rough pin. It has to say plainly, in every
   * language, that the marker is the right AREA and not the tree, because a
   * reader who trusts it as exact is already standing in the wrong place. */
  approxNote: string;
  knowExactly: string;
  couldUseHelp: string;
  researchedRemotely: string;
  knowMoreThanUs: string;
  ifOlderTree: (city: string) => string;

  /** The cities index, per language. Added 2026-09-17, after a count of where
   * a translated page actually leads: 19 of the 27 internal links on
   * /es/cadiz dropped the reader back into English, the breadcrumb "Inicio"
   * among them. The references both serve their whole structure per locale
   * (komoot /de-de/discover, AllTrails /es/parques/...), and we served leaf
   * pages with no tree to hang on. This is the first index to exist in every
   * language. */
  citiesCrumb: string;
  citiesTitle: string;
  citiesHeading: string;
  citiesLead: (cities: number, trees: number) => string;
  citiesDescription: string;

  /** The map page, per language. The map is the product (CLAUDE.md, the four
   * verbs), so it is the second index to exist in every language after the
   * cities list. The "browse another way" line deliberately names only the
   * cities index: species, collections and parks have no translated leaf
   * pages yet, and an index that links into English is the dead end this
   * whole structure pass exists to remove. */
  exploreTitle: string;
  exploreDescription: string;
  exploreHeading: string;
  /** The map's own head (place-head.ts worldHead): the title with "{c}" where its bold word goes, the city head's look (Hidde, 2026-11-29). Same words as exploreHeading. */
  exploreHeadLead: string;
  exploreHeadWord: string;
  /** The floating pill on /explore's phone sheet at full height that drops the list back to the map (Airbnb's "Map"; the app's back-to-map pill, build 42). */
  mapPill: string;
  exploreNote: string;

  /** The homepage, per language. Scoped deliberately: hero, the value
   * proposition, the four verbs and the city directory, all of which link
   * only to pages that exist in the language. The country, species, park and
   * oldest shelves are left off a translated homepage until their leaf pages
   * are translated, for the same reason the cities index lists only
   * translated cities. */
  homeTitle: string;
  homeDescription: string;
  homeHeroLead: string;
  homeHeroEm: string;
  homeSub: string;
  homeFindH: string;
  homeFindBody: string;
  homeWalkH: string;
  homeWalkBody: string;
  homeCollectH: string;
  homeCollectBody: string;
  homeDirectoryH: string;
  homeMission: string;
  homeMissionLink: string;

  /** The map's chip row. On the list because check_every_language_gets_the_
   * same_controls() (qa.py, 2026-09-12) is about CONTROLS rather than prose:
   * a translated map with an English filter row is the same fault it was
   * written to catch. */
  mapFilterGroup: string;
  mapFilterFav: string;
  /** The one-line confirmation after the bookmark (2026-10-10), and its action. */
  wantAdded: string;
  wantRemoved: string;
  wantView: string;
  wantUndo: string;
  mapFilterMine: string;
  mapFilterSpecies: string;
  speciesSearchPrompt: string;
  anySpecies: string;
  speciesNoMatch: string;
  mapFilterFree: string;

  /** The homepage's own strings. Added 2026-09-18 with the translated
   * homepage: the 14 that existed covered the prose and none of the chrome,
   * so a translated homepage would have shown Spanish paragraphs under
   * English headings. */
  homeVerbFind: string;
  homeVerbWalk: string;
  homeVerbCollect: string;
  homeNearestChip: string;
  homeMinWalk: (n: number) => string;
  homeWalkChip: string;
  homeTreesCount: (n: number) => string;
  homeAboutTime: string;
  homePhoneTitle: string;
  homeStatTrees: string;
  homeStatCities: string;
  homeStatOldest: string;
  homeCollectedSpecies: string;
  homeDirTopCities: string;
  homeDirCollections: string;
  homeDirOldest: string;
  homeDirTopSpecies: string;
  homeAllCities: (n: number) => string;
  homeAllCollections: string;
  homeOldestOfAll: string;
  homeAllSpecies: (n: number) => string;
  homeFavH: string;
  /** Discover's "New from visitors" row (Hidde, 2026-11-06). */
  homeVisitorsH: string;
  homeOldestShelfH: string;
  homeCountriesH: string;
  homeAllCountries: string;
  homeSpeciesH: string;
  homeParksH: string;
  homeAllParks: string;
  /** "See all >" at the end of every shelf heading (2026-10-04, the app's
   *  Discover and the App Store's shelves): one label on every row, the
   *  specific one ("All 186 species") rides along as the link's aria-label. */
  seeAll: string;
  /** The See all page of New from visitors (/visitors, 2026-11-18). */
  visitorsIntro: string;
  visitorsEnd: string;
  /** A reader's share in the feed before the judge looked (feed-live.sql, 2026-11-26). */
  visitorsJustShared: string;
  visitorsLoading: string;
  feedNav: string;
  feedIntro: string;
  feedEveryone: string;
  feedFollowingChip: string;
  feedNear: string;
  feedShowGrid: string;
  feedShowOne: string;
  feedAddedTree: string;
  feedPhotographed: string;
  feedFirstFind: string;
  feedPeopleH: string;
  /** The link beside People you may know: opens Find people's search (Hidde, 2026-12-03: "See all" is wrong, it goes to a search). */
  feedFindPeople: string;
  feedFollow: string;
  feedJoinH: string;
  feedSignIn: string;
  feedTreesOne: string;
  feedTreesMany: string;
  feedNotNow: string;
  feedEmptyAll: string;
  feedEmptyFollowing: string;
  feedEmptyNoOne: string;
  feedEmptyNear: string;
  feedLocationOff: string;
  feedEnd: string;
  feedLoadFailed: string;
  /** The tree page since 2026-10-24 (CONVENTIONS.md, "Notes from visitors",
   *  "Getting there is one block", "the map is the picture"). */
  gettingThere: string;
  readLess: string;
  /** Under "No photograph yet" on the map hero: the one ask. */
  noPhotoAsk: string;
  notesHeading: string;
  notesNone: string;
  /** The link under a note written in another language (2026-12-15). */
  noteTranslate: string;
  /** "{tree}" is replaced by a link to the nearest tree that has a note. */
  notesBorrowed: string;
  notesEmptyTitle: string;
  emptyPlaceTitle: string;
  emptyHereTitle: string;
  emptyPlaceAsk: string;
  addTree: string;
  /** Under the first tree's card when it is far (first-tree-js.ts); the apps' own words. */
  knowCloserTree: string;
  placeOnMap: string;
  nearestTree: string;
  kmFrom: string;
  searchNoMatch: string;
  searchRecent: string;
  searchClearAll: string;
  /** The head over people in the search dropdown (2026-11-30). */
  searchPeople: string;
  searchClear: string;
  /** The search list's heads and counts (search-form.ts); the app's words (Hidde, 2026-12-15: "translate search fields"). */
  searchPlaces: string;
  searchTrees: string;
  searchNearYou: string;
  searchNearMe: string;
  searchNearMeSub: string;
  searchStart: string;
  searchOneTree: string;
  searchNTrees: string;
  searchNCities: string;
  searchNPlaces: string;
  searchNMapped: string;
  searchRemoveRecent: string;
  notesEmptyAsk: string;
  noteWrite: string;
  noteEditMine: string;
  photoAddTitle: string;
  photoAddAsk: string;
  /** The Seasons row on a tree page (seasons.ts; Hidde, 2026-10-31): its
   *  heading, how many of the four the tree has, the four names, the word in
   *  the empty tile of the season it is now, the line once all four are
   *  there, and the label of an empty tile, which asks for that season. */
  seasonsHeading: string;
  seasonsTally: (n: number) => string;
  seasonNames: { spring: string; summer: string; autumn: string; winter: string };
  seasonNow: string;
  seasonsAll: string;
  seasonAddAria: (season: string) => string;
  noteAsk: string;
  noteSheetTitle: string;
  notePlaceholder: string;
  noteExamples: string;
  noteShownAs: (name: string) => string;
  noteShownAnon: string;
  noteAdd: string;
  noteSave: string;
  noteDelete: string;
  noteSaving: string;
  noteFailed: string;
  noteSignIn: string;
  noteYours: string;
  noteVisitor: string;
  homeShelfMeta: (n: number, country: string) => string;
  etEdit: string;
  etSuggest: string;
  etMore: string;
  etSave: string;
  etSend: string;
  etPhotos: string;
  etAdd: string;
  etWhere: string;
  etYourPin: string;
  etMovePin: string;
  etPinHint: string;
  etPinDone: string;
  etAbout: string;
  etName: string;
  etNamePh: string;
  etSpecies: string;
  etSpeciesPh: string;
  etAge: string;
  etAgePh: string;
  etGirth: string;
  etGirthPh: string;
  etHeightPh: string;
  /** Under the title of the Age, girth and height sheet. */
  factsHint: string;
  etNote: string;
  etDescription: string;
  etNotePh: string;
  etNoteHint: string;
  etRemove: string;
  etRemoveBody: string;
  etRemoveYes: string;
  etKeepIt: string;
  etDiscardTitle: string;
  etDiscard: string;
  etKeepEditing: string;
  etTakenIn: string;
  etDeletePhoto: string;
  etPhotoDeleteBody: string;
  etPendingOwn: string;
  etPendingOwnSub: string;
  etPendingSuggest: string;
  etPendingSuggestSub: string;
  etThanks: string;
  etFailed: string;
  etRemoveTitle: (name: string) => string;
}

const EN: UIStrings = {
  home: "Home",
  backToTrees: (n) => `\u2190 ${n === 1 ? "The tree" : `The ${n} trees`}`,
  treesOnMap: (n) => `${n} ${n === 1 ? "tree" : "trees"} on the map`,
  heading: (c) => `Ancient Trees in ${c}`,
  readMore: "Read more",
  visitedOf: (n, city) => `visited in ${city}`,
  seeCollection: "See your full collection",
  mappingAll: "We are mapping every remarkable tree in the world.",
  missingOrWrong: (city) => `Do you know one in ${city} we are missing, or see a mistake here?`,
  tellUs: "Tell us",
  faqHeading: "Frequently asked questions",
  moreOnOldest: "More on the oldest tree",
  nearbyCities: "Ancient trees in nearby cities",
  allCities: "Every city on the map",
  oldestQuestion: (city) => `What is the oldest tree in ${city}?`,
  fullAnswer: "The full answer, with a map and how to get there.",
  suggestTree: "Know a tree that belongs on this list?",
  sendIt: "Send it to us",
  walkRoutes: "Walking routes",
  inTheApp: "in the app",
  appPitchTreeTitle: "Collect the trees you visit",
  appPitchTreeBody: "With the app you can tick this one off, find a walk past a few more, and watch your collection grow city by city.",
  appPitchCityTitle: "Visit them with the app",
  appPitchCityBody: "With the app you can follow a walk past these trees, save the ones you want to see, and tick off every one you visit.",
  appPitchCityBodyNoWalks: "With the app you can save the trees you want to see and tick off every one you visit.",
  getTheApp: "Get the app",
  whereAmI: "Where am I",
  cardMore: "Read more and get directions \u2192",
  cardSave: "Save",
  cardSaved: "Saved",
  noteLike: "Like this note",
  noteLiked: "You liked this note",
  photoLike: "Like this photo",
  photoLiked: "You liked this photo",
  worthTheVisit: "Worth the visit",
  photoHeartsOne: "1 heart",
  photoHeartsMany: "{n} hearts",
  photoHeartsWho: "See who gave a heart",
  activityIntro: "Hearts on your photographs, and new followers",
  activityEmpty: "Nothing yet. When someone gives one of your photographs a heart or follows you, it shows here.",
  activityOne: "{a} gave your photograph of {t} a heart.",
  activityTwo: "{a} and {b} gave your photograph of {t} a heart.",
  activityMore: "{a} and {n} others gave your photograph of {t} a heart.",
  activityNew: "New",
  activityEarlier: "Earlier",
  activityFollow: "{a} started following you.",
  activityFollowBack: "Follow back",
  activityFollowing: "Following",
  walkMoreTrees: (c) => `Walk more trees in ${c}`,
  whatElseStands: (c) => `Want to know what else is still standing in ${c}? See`,
  allTreesLink: (n, c) => `the ${n} remarkable trees of ${c}`,
  orDiscover: "or find out",
  whichIsOldest: (c) => `which is the oldest tree in ${c}`,
  moreTrees: "More trees",
  oldestTreeCrumb: "The oldest tree",
  fullStory: "The full story of this tree",
  cityHasMore: (c) => `${c} has more trees worth the visit:`,
  sentenceEnd: ".",
  photoCredit: (credit) => `Photo: ${credit}`,
  ambassadorRole: (place) => `${place} ambassador`,
  peopleSuggested: "Suggested",
  peoplePhotographed: (n, place) => n === 1 ? `Photographed 1 tree in ${place}` : `Photographed ${n} trees in ${place}`,
  peoplePhotographedAny: (n) => n === 1 ? `Photographed 1 tree` : `Photographed ${n} trees`,
  ageYears: (n) => `${n} years`,
  seenChip: "Collected",
  seasonChip: { bloom: "In bloom", autumn: "Autumn colour", fruit: "In fruit", leaves: "Fresh leaves", catkins: "Catkins", winter: "Winter shape", peak: "In season" },
  ambassadorBecomeThe: (place) => `Become the ${place} ambassador`,
  ambassadorBecomeA: (place) => `Become a ${place} ambassador`,
  ambassadorOf: (place) => `${place} ambassador`,
  ambassadorBecomeOneToo: "Become one too",
  ambassadorApplied: "Request sent.",
  ambassadorAskTitle: (place) => `Become the ambassador for ${place}`,
  ambassadorJoinTitle: (place) => `Become an ambassador for ${place}`,
  ambassadorsLabel: "Ambassadors",
  ambassadorAskBody: "An ambassador helps us get the trees of this place right.",
  ambassadorAskPoints: ["Add photographs of the trees", "Check the facts and tell us which trees are missing", "Help put together walks past them"],
  ambassadorAskSend: "Apply",
  ambassadorNotNow: "Not now",
  ambassadorSentTitle: "Request sent",
  ambassadorSentBody: "We will email you soon with a few questions about the list.",
  ambassadorWriteTo: (email) => `We will write to ${email}.`,
  ambassadorDone: "Done",
  plusRowTitle: "Ancient Trees Plus",
  plusRow: "Help create Ancient Trees Plus",
  highlights: "Highlights",
  allTrees: (n) => (n === 1 ? "1 tree" : `All ${n} trees`),
  treesInView: (n) => (n === 1 ? "1 tree" : `${n} trees`),
  zoomForMore: "Zoom in to see the rest",
  readInApp: "Read its story in the app",
  plusAskBody: "We're working on Plus to make Ancient Trees a sustainable platform. What would you like it to do that it doesn't do yet?",
  plusIdeaPh: "I'd like to…",
  plusNext: "Next",
  plusSkip: "Skip",
  plusChoiceTitle: "Which would you want most?",
  plusPickTwo: "Pick up to two.",
  plusOptions: { walks: "Recommended tree walks for a city trip", offline: "Download offline maps", season: "Seasonal alerts when trees are at their best", log: "A richer log of every tree you've collected" },
  plusOther: "Something else",
  plusOtherPh: "What would you want?",
  plusSend: "Send",
  plusThanksTitle: "Thank you",
  plusThanksBody: "Want us to tell you when it's here?",
  plusTellMe: "Tell me",
  plusNoThanks: "No thanks",
  plusOnListTitle: "You're on the list",
  plusDone: "Done",
  photoOpen: "Open the photograph",
  photoPrev: "Previous photograph",
  photoNext: "Next photograph",
  photoNumber: (n, total) => `Photograph ${n} of ${total}`,
  appStoreBadge: "Get Ancient Trees on the App Store",
  openInApp: "Open in the app",
  androidTitle: "We are working on the Android app",
  androidNote: "There is no Android app yet. Leave your email and we'll let you know the day there is one.",
  emailLabel: "Email address",
  notifyMe: "Notify me",
  waitlistSent: "You are on the list. We'll let you know when the app is on Android.",
  scanToOpen: "Scan this with your phone to open it there.",
  photoClose: "Close",
  photoFull: "See it at full size",
  distanceAway: (d) => `${d} away`,
  treeLabels: {},
  metaLead: (sp, age, where, size) => {
    // "An European Yew" has been shipping on every ageless vowel-initial
    // species since this line was written, because the test is on the LETTER
    // and the article follows the SOUND. "Eu" is the whole of the problem
    // here: European (ash, beech, larch, pear, yew, white elm, hop-hornbeam)
    // and Eucalyptus all start on a consonant "y" sound. Found 2026-09-08 by
    // reading the generated snippets rather than the code.
    const vowel = age ? /^(8|11|18|8\d)$/.test(age)
      : /^[AEIOU]/.test(sp) && !/^Eu/i.test(sp);
    const a = vowel ? "An" : "A";
    const m = size?.girth ? `${size.girth} metres round`
      : size?.height ? `${size.height} metres tall` : "";
    const head = age && sp ? `${a} ${age}-year-old ${sp}`
      : sp && m ? `${a} ${sp} ${m}`
      : sp ? `${a} ${sp}`
      : age ? `${a} ${age}-year-old tree`
      : m ? `A tree ${m}` : "A remarkable tree";
    return `${head} in ${where}.`;
  },
  labelSpecies: "Species",
  labelRegister: "In the official register",
  labelGirth: "Girth",
  labelHeight: "Height",
  collectShort: "Collect",
  treesIn: (p) => `Trees in ${p}`,
  notesAll: (n) => `All ${n} notes`,
  labelAge: "Age estimate",
  labelLocation: "Location",
  labelAccess: "Access",
  labelGettingThere: "Getting there",
  factAge: "Age",
  factPin: "Pin",
  factYearsOld: "Years old",
  locApprox: "Approximate location.",
  ticketNeeded: "You need a ticket to see this tree",
  pinExact: "Exact",
  pinApproximate: "Approximate",
  discoverMore: "Discover more",
  sourcesHeading: "Sources",
  sourcesLine: "Our stories are written with AI, based on the sources below and input from our visitors.",
    howWeCheck: "How we choose and check trees",
  takeMeThere: "Take me there",
  droppedPin: "Dropped pin",
  droppedAdd: "Add a tree here",
  droppedDirections: "Directions",
  showOnMap: "Show on the map",
  showPhoto: "Show the photograph",
  openFullMap: "Open the full map",
  dirTitle: "Open directions in",
  noPhotoYet: "No photograph yet",
  pinShowUs: "Show us where it is",
  pinTitle: "Where is it really?",
  pinHelp: "Drag the map until the pin sits on the tree.",
  pinZoom: "Zoom in as far as you like. You can send once you have moved the pin.",
  pinMoved: (m) => `That is ${m} m from where we have it.`,
  pinSend: "The tree is here",
  pinSending: "Sending",
  pinDone: "We will check it and move the pin.",
  pinFailed: "That did not go through. Try again in a moment.",
  pinNeedsAccount: "With an account you can send this and see what your correction changed.",
  cancel: "Cancel",
  appleMaps: "Apple Maps",
  goBack: "Back",
  chipOldest: "Oldest tree",
  googleMaps: "Google Maps",
  seenIt: "Collect this tree",
  worthItAsk: (n) => `Yes, ${n} was worth the visit`,
  worthItDone: (n) => `You found ${n} worth the visit. Tap to undo`,
  seenItDone: "Collected",
  collectTitle: (n) => `Collect ${n}`,
  collectLead: "Take a photograph to add it to your trees.",
  collectPhoto: "Choose a photograph",
  collectCamera: "Take a photograph",
  collectLibrary: "Choose from your photos",
  collectNoPhoto: "Collect without a photograph",
  collectedTitle: (n) => `You collected ${n}`,
  collectedOn: (d) => `On ${d}.`,
  uncollect: "Remove from collected",
  uncollected: "Removed from collected",
  uncollectQ: (n) => `Remove ${n} from your collected trees?`,
  uncollectBody: "Your photographs of it stay saved. It leaves My trees until you collect it again.",
  uncollectYes: "Remove",
  keepIt: "Keep it",
  nearbyTrees: "Nearby trees",
  somethingWrong: "Something here is wrong",
  suggestAnother: "Suggest another tree",
  share: "Share",
  shareCopied: "Link copied",
  correctDetail: "Correct a detail on this page",
  worthVote: (n) => `Yes, ${n} was worth the visit`,
  worthReport: "Something's wrong",
  worthWhatsWrong: "What's wrong?",
  worthDead: "It's dead or gone",
  worthDeadQ: "What did you find there? (optional)",
  worthDeadPh: "A stump, a fallen trunk, nothing at all, and when you were there",
  worthWrongLoc: "Wrong location",
  worthWrongLocQ: "Where is it really? (optional)",
  worthWrongLocPh: "A street corner, a landmark, or paste a maps pin",
  worthWhichTree: "Couldn't tell which tree",
  worthWhichTreeQ: "Which one did you look at? (optional)",
  worthWhichTreePh: "The thicker trunk, the one nearest the path, the one by the bench",
  worthCouldNotReach: "Couldn't reach it",
  worthCouldNotReachQ: "What stopped you? (optional)",
  worthCouldNotReachPh: "A locked gate, a fence, opening hours, private land",
  worthTwice: "It's on the map twice",
  worthTwiceQ: "Which other tree is it? (optional)",
  worthTwicePh: "Its name, or where the other pin is",
  worthSomethingElse: "Something else",
  worthMine: "A photo here is mine",
  worthSomethingElseQ: "Tell us in a line.",
  worthSomethingElsePh: "What we got wrong, or what we are missing",
  worthThanks: "Thanks, we'll check it.",
  worthThanksDetail: "Thanks, that helps.",
  worthDetailLabel: "Anything that helps us check? (optional)",
  worthSend: "Send",
  actions: "Actions",
  unknownAge: "age unknown",
  approxLocationChip: "pin approximate",
  noPhotoLicence: "We don't have a photograph of this tree yet.",
  addPhotoBtn: "Add a photo",
  addPhotoBtnQuiet: "Add your own photo",
  photoCanGoHere: "If you took one yourself, you can add it here.",
  addPhotoSignIn: "Sign in first, then choose your photograph.",
  addPhotoSending: "Sending...",
  addPhotoBadFile: "That picture could not be read. Try another one.",
  addPhotoThanks: "Thank you. We look at every photograph before it goes on a page, and you will hear what happened to yours.",
  addPhotoFailed: "That did not go through. Try again in a moment.",
  addPhotoWaiting: "Sent to us",
  dayTripAway: "A day trip away",
  dayTripWhere: (place, km, dir) => `${place}, ${km} km ${dir}`,
  addPhotoOnPage: "Your photo is on this page",
  yourPhoto: "Your photograph",
  yourPhotos: "Your photographs",
  photoMore: "More",
  ownPhotoTitle: "Did you take this photo yourself?",
  ownPhotoBody: "It looks like a screenshot. We can only use photos you took yourself.",
  ownPhotoYes: "Yes, I took it",
  ownPhotoNo: "No",
  photoDeleteTitle: "Delete this photo?",
  photoDeleteBody: "It leaves your trees. If it is already on the tree's page, it stays there.",
  photoDeleteBtn: "Delete photo",
  photoDeleted: "Photo deleted",
  addPhotoSeeMine: "See it in My trees",
  addPhotoShare: "Share your photo",
  sharePhotoText: (tree, city) => `My photo of ${tree} in ${city} is on Ancient Trees.`,
  shareAddedText: "I put this tree on the map.",
  havePhotographed: "Have you photographed this tree?",
  havePhotographedLine: "If yours shows the tree better, we can put it in place of the picture above, or beside it.",
  goNote: "The button above opens directions in your maps app.",
  approxNote: "The pin marks the area, not the tree itself, so look around this spot.",
  knowExactly: "Know exactly where it is?",
  couldUseHelp: "We could use your help.",
  researchedRemotely: "If you know this tree, you can tell us what we got wrong or left out.",
  knowMoreThanUs: "Do you know more than we do?",
  ifOlderTree: (c) => `If you know an older tree in ${c}, or see a mistake here, tell us and we'll correct it.`,
  citiesCrumb: "Cities",
  citiesTitle: "Every City We Have Mapped",
  citiesHeading: "Every city we have mapped",
  citiesLead: (c, t) => `${c} cities, ${t} trees.`,
  citiesDescription: "Every city on the map, by country: the remarkable old trees of each, verified, with their stories and exact spots.",
  exploreTitle: "Ancient Tree Map: every remarkable old tree, one map",
  exploreDescription: "The interactive map of every verified ancient tree on the site, each pin a tree worth standing in front of.",
  exploreHeading: "The ancient tree map",
  exploreHeadLead: "The ancient tree {c}",
  exploreHeadWord: "map",
  mapPill: "Map",
  exploreNote: "Every pin is a tree worth the walk. Find one near you, or somewhere you are going.",
  homeTitle: "Ancient Trees: remarkable old trees near you, mapped",
  homeDescription: "Find the remarkable old trees around you, each with its story, its sources, its exact spot and directions from where you stand.",
  homeHeroLead: "Trees worth the walk,",
  homeHeroEm: "wherever you are.",
  homeSub: "Made for people who love being outside. Find remarkable old trees nearby, walk past a few of them in an afternoon, read the story behind each one, and tick off the ones you visit.",
  homeFindH: "The trees near you, right now.",
  homeFindBody: "You see the remarkable old trees closest to where you are standing, with a walk time and directions to the nearest one.",
  homeWalkH: "A route past the ones worth seeing.",
  homeWalkBody: "The most remarkable trees, linked into one afternoon walk, each with its story and the month it looks its best.",
  homeCollectH: "Tick off the trees you visit.",
  homeCollectBody: "Check in at each tree and watch your collection grow by trees, cities and species. Rarer and older trees count for more.",
  homeDirectoryH: "Ancient trees anywhere",
  homeMission: "We are on a mission to map every remarkable tree in the world, and we could use your help. If you know a good tree, or want to map a whole city,",
  homeMissionLink: "tell us about it",
  mapFilterGroup: "Filter the map",
  mapFilterFav: "Want to visit",
  wantAdded: "Added to Want to visit",
  wantRemoved: "Removed from Want to visit",
  wantView: "View",
  wantUndo: "Undo",
  mapFilterMine: "Collected",
  mapFilterSpecies: "Species",
  speciesSearchPrompt: "Which kind of tree?",
  anySpecies: "Any species",
  speciesNoMatch: "No species by that name.",
  mapFilterFree: "Free to visit",
  homeVerbFind: "Find",
  homeVerbWalk: "Walk",
  homeVerbCollect: "Collect",
  homeNearestChip: "Nearest to you",
  homeMinWalk: (n) => `${n} min walk`,
  homeWalkChip: "Afternoon walk",
  homeTreesCount: (n) => `${n} trees`,
  homeAboutTime: "about 1h 10m",
  homePhoneTitle: "Your trees",
  homeStatTrees: "trees",
  homeStatCities: "cities",
  homeStatOldest: "years old",
  homeCollectedSpecies: "Collected species",
  homeDirTopCities: "Top cities",
  homeDirCollections: "Collections",
  homeDirOldest: "Oldest trees",
  homeDirTopSpecies: "Top species",
  homeAllCities: (n) => `All ${n} cities`,
  homeAllCollections: "All collections",
  homeOldestOfAll: "The oldest of all",
  homeAllSpecies: (n) => `All ${n} species`,
  homeFavH: "Our favourite tree cities",
  homeVisitorsH: "New from visitors",
  homeOldestShelfH: "The oldest trees we map",
  homeCountriesH: "Countries",
  homeAllCountries: "All countries",
  homeSpeciesH: "Species",
  homeParksH: "Parks",
  homeAllParks: "All parks",
  seeAll: "See all",
  visitorsIntro: "Photographs people took at the trees, newest first.",
  visitorsEnd: "You have seen every photograph so far.",
  visitorsJustShared: "just shared",
  visitorsLoading: "Loading more photographs",
  feedNav: "Feed",
  feedIntro: "Trees people added and photographs they took.",
  feedEveryone: "Everyone",
  feedFollowingChip: "Following",
  feedNear: "Near you",
  feedShowGrid: "Show as a grid",
  feedShowOne: "Show one by one",
  feedAddedTree: "added a new tree",
  feedPhotographed: "photographed a tree",
  feedFirstFind: "First find",
  feedPeopleH: "People you may know",
  feedFindPeople: "Find people",
  feedFollow: "Follow",
  feedJoinH: "Follow people who find trees",
  feedSignIn: "Sign in",
  feedTreesOne: "Photographed 1 tree",
  feedTreesMany: "Photographed {n} trees",
  feedNotNow: "Not now",
  feedEmptyAll: "Nothing new yet.",
  feedEmptyFollowing: "Nobody you follow has added anything yet.",
  feedEmptyNoOne: "Follow people to see the trees they add here.",
  feedEmptyNear: "Nothing new within 100 km of you yet.",
  feedLocationOff: "Turn on your location to see the trees people added within 100 km.",
  feedEnd: "You have seen everything so far.",
  feedLoadFailed: "The feed did not load. Try again in a moment.",
  gettingThere: "Getting there",
  readLess: "Read less",
  noPhotoAsk: "Been here? Yours would be the first on this page.",
  notesHeading: "From people who stood here",
  notesNone: "Nobody has written about this tree yet.",
  noteTranslate: "Translate",
  notesBorrowed: "Nearby, at {tree}, a visitor left this:",
  notesEmptyTitle: "No notes yet",
  emptyPlaceTitle: "No trees mapped in {place} yet",
  emptyHereTitle: "No trees mapped here yet",
  emptyPlaceAsk: "Know an old tree here? Add the first one.",
  addTree: "Add a tree",
  knowCloserTree: "Know a special tree closer by?",
  placeOnMap: "show on the map",
  nearestTree: "Nearest tree",
  kmFrom: "{km} km from {place}",
  searchNoMatch: "Nothing matches “{q}”. Check the spelling, or try a town nearby.",
  searchRecent: "Recent",
  searchClearAll: "Clear all",
  searchPeople: "People",
  searchClear: "Clear search",
  searchPlaces: "Places",
  searchTrees: "Trees",
  searchNearYou: "Near you",
  searchNearMe: "Trees near me",
  searchNearMeSub: "open the map at your location",
  searchStart: "Start here",
  searchOneTree: "{n} tree",
  searchNTrees: "{n} trees",
  searchNCities: "{n} cities",
  searchNPlaces: "{n} places",
  searchNMapped: "{n} mapped",
  searchRemoveRecent: "Remove {name} from recent",
  notesEmptyAsk: "Did you visit the tree? Leave a note for the next visitor.",
  noteWrite: "Write a note",
  noteEditMine: "Edit your note",
  photoAddTitle: "Your photo here",
  photoAddAsk: "Seen this tree? Show the next visitor how it looks.",
  seasonsHeading: "Seasons",
  seasonsTally: (n) => `${n} of 4`,
  seasonNames: { spring: "Spring", summer: "Summer", autumn: "Autumn", winter: "Winter" },
  seasonNow: "Now",
  seasonsAll: "Photographed in all four seasons",
  seasonAddAria: (s) => `Add a photo taken in ${s.toLowerCase()}`,
  noteAsk: "Leave a note for the next visitor",
  noteSheetTitle: "A note for the next visitor",
  notePlaceholder: "What should they know? Where to stand, when to come, what you noticed.",
  noteExamples: "For example: “Best seen from the north side around four, when the sun comes through.” Or: “There was a church on this square until 1755.”",
  noteShownAs: (name) => `Shown as ${name}.`,
  noteShownAnon: "Shown as “A visitor”.",
  noteAdd: "Add note",
  noteSave: "Save note",
  noteDelete: "Delete note",
  noteSaving: "Saving...",
  noteFailed: "That did not go through. Try again in a moment.",
  noteSignIn: "Sign in first, then write your note.",
  noteYours: "Your note",
  noteVisitor: "A visitor",
  homeShelfMeta: (n, country) => `${n} trees \u00b7 ${country}`,
  etEdit: "Edit tree",
  etSuggest: "Suggest an edit",
  etMore: "More",
  etSave: "Save",
  etSend: "Send",
  etPhotos: "Photos",
  etAdd: "Add",
  etWhere: "Where it stands",
  etYourPin: "Your pin",
  etMovePin: "Move the pin",
  etPinHint: "Drag the map until the pin is on the tree.",
  etPinDone: "Done",
  etAbout: "About the tree",
  etName: "Name",
  etNamePh: "What do you call it?",
  etSpecies: "Species",
  etSpeciesPh: "Not sure yet",
  etAge: "Age, roughly",
  etAgePh: "How old is it?",
  etGirth: "Girth at chest height",
  etGirthPh: "In metres. One hug is about 1.5 m.",
  etHeightPh: "In metres, roughly",
  factsHint: "Fill in or correct what you know. We check it before it goes on the page.",
  etDescription: "Description",
  etNote: "What makes it special",
  etNotePh: "A story, what you saw, why it is worth the walk",
  etNoteHint: "Your words show on the tree's page with your profile name.",
  etRemove: "Remove this tree",
  etRemoveBody: "Your photograph goes with it. Anything you already sent us stays with us.",
  etRemoveYes: "Remove",
  etKeepIt: "Keep it",
  etDiscardTitle: "Discard your changes?",
  etDiscard: "Discard",
  etKeepEditing: "Keep editing",
  etTakenIn: "Taken in",
  etDeletePhoto: "Delete photo",
  etPhotoDeleteBody: "It leaves your trees. If it is already on the tree's page, it stays there.",
  etPendingOwn: "Your changes are pending",
  etPendingOwnSub: "They show on the tree's page once approved.",
  etPendingSuggest: "Your suggestion is pending",
  etPendingSuggestSub: "It shows on the tree's page once approved.",
  etThanks: "Thanks, we will take a look.",
  etFailed: "That did not go through. Try again in a moment.",
  etRemoveTitle: (n) => `Remove ${n} from your trees?`,
};

const TABLE: Record<string, Partial<UIStrings>> = {
  es: {
    homeVerbFind: "Encuentra",
    homeVerbWalk: "Pasea",
    homeVerbCollect: "Colecciona",
    homeNearestChip: "El más cercano a ti",
    homeMinWalk: (n) => `${n} min a pie`,
    homeWalkChip: "Paseo de una tarde",
    homeTreesCount: (n) => `${n} árboles`,
    homeAboutTime: "aprox. 1 h 10 min",
    homePhoneTitle: "Tus árboles",
    homeStatTrees: "árboles",
    homeStatCities: "ciudades",
    homeStatOldest: "años",
    homeCollectedSpecies: "Especies coleccionadas",
    homeDirTopCities: "Ciudades destacadas",
    homeDirCollections: "Colecciones",
    homeDirOldest: "Los más antiguos",
    homeDirTopSpecies: "Especies destacadas",
    homeAllCities: (n) => `Las ${n} ciudades`,
    homeAllCollections: "Todas las colecciones",
    homeOldestOfAll: "Los más antiguos de todos",
    homeAllSpecies: (n) => `Las ${n} especies`,
    homeFavH: "Nuestras ciudades favoritas para ver árboles",
    homeVisitorsH: "Lo nuevo de los visitantes",
    homeOldestShelfH: "Los árboles más antiguos de nuestro mapa",
    homeCountriesH: "Países",
    homeAllCountries: "Todos los países",
    homeSpeciesH: "Especies",
    homeParksH: "Parques",
    homeAllParks: "Todos los parques",
    seeAll: "Ver todo",
    visitorsIntro: "Fotos que la gente hizo junto a los árboles, las más recientes primero.",
    visitorsEnd: "Ya has visto todas las fotos por ahora.",
    visitorsJustShared: "recién compartido",
    visitorsLoading: "Cargando más fotos",
    feedNav: "Feed",
    feedIntro: "Árboles que la gente ha añadido y fotos que ha hecho.",
    feedEveryone: "Todos",
    feedFollowingChip: "Siguiendo",
    feedNear: "Cerca de ti",
    feedShowGrid: "Ver en cuadrícula",
    feedShowOne: "Ver de uno en uno",
    feedAddedTree: "ha añadido un árbol nuevo",
    feedPhotographed: "ha fotografiado un árbol",
    feedFirstFind: "Primer hallazgo",
    feedPeopleH: "Personas que quizá conozcas",
    feedFindPeople: "Buscar personas",
    feedFollow: "Seguir",
    feedJoinH: "Sigue a quienes encuentran árboles",
    feedSignIn: "Iniciar sesión",
    feedTreesOne: "1 árbol fotografiado",
    feedTreesMany: "{n} árboles fotografiados",
    feedNotNow: "Ahora no",
    feedEmptyAll: "Todavía no hay nada nuevo.",
    feedEmptyFollowing: "Las personas que sigues aún no han añadido nada.",
    feedEmptyNoOne: "Sigue a personas para ver aquí los árboles que añaden.",
    feedEmptyNear: "Todavía no hay nada nuevo a menos de 100 km.",
    feedLocationOff: "Activa tu ubicación para ver los árboles que la gente añadió a menos de 100 km.",
    feedEnd: "Ya lo has visto todo por ahora.",
    feedLoadFailed: "El feed no se ha cargado. Inténtalo de nuevo en un momento.",
    gettingThere: "Cómo llegar",
    readLess: "Leer menos",
    noPhotoAsk: "¿Has estado aquí? La tuya sería la primera en esta página.",
    notesHeading: "De quienes estuvieron aquí",
    notesNone: "Nadie ha escrito todavía sobre este árbol.",
    noteTranslate: "Traducir",
    notesBorrowed: "Cerca, en {tree}, un visitante dejó esto:",
    notesEmptyTitle: "Aún no hay notas",
    emptyPlaceTitle: "Todavía no hay árboles de {place} en el mapa",
    emptyHereTitle: "Aquí aún no hay árboles en el mapa",
    emptyPlaceAsk: "¿Conoces un árbol antiguo por aquí? Añade el primero.",
    addTree: "Añadir un árbol",
    knowCloserTree: "¿Conoces un árbol especial más cerca?",
    placeOnMap: "ver en el mapa",
    nearestTree: "Árbol más cercano",
    kmFrom: "a {km} km de {place}",
    searchNoMatch: "Nada coincide con «{q}». Revisa la ortografía o prueba con un pueblo cercano.",
    searchRecent: "Recientes",
    searchClearAll: "Borrar todo",
    searchPeople: "Personas",
    searchClear: "Borrar búsqueda",
    searchPlaces: "Lugares",
    searchTrees: "Árboles",
    searchNearYou: "Cerca de ti",
    searchNearMe: "Árboles cerca de mí",
    searchNearMeSub: "abrir el mapa en tu ubicación",
    searchStart: "Empieza aquí",
    searchOneTree: "{n} árbol",
    searchNTrees: "{n} árboles",
    searchNCities: "{n} ciudades",
    searchNPlaces: "{n} lugares",
    searchNMapped: "{n} en el mapa",
    searchRemoveRecent: "Quitar {name} de recientes",
    notesEmptyAsk: "¿Has visitado el árbol? Deja una nota para el próximo visitante.",
    noteWrite: "Escribir una nota",
    noteEditMine: "Editar tu nota",
    photoAddTitle: "Tu foto aquí",
    photoAddAsk: "¿Has visto este árbol? Muestra al próximo visitante cómo es.",
    seasonsHeading: "Estaciones",
    seasonsTally: (n) => `${n} de 4`,
    seasonNames: { spring: "Primavera", summer: "Verano", autumn: "Otoño", winter: "Invierno" },
    seasonNow: "Ahora",
    seasonsAll: "Fotografiado en las cuatro estaciones",
    seasonAddAria: (s) => `Añadir una foto de ${s.toLowerCase()}`,
    noteAsk: "Deja una nota para el próximo visitante",
    noteSheetTitle: "Una nota para el próximo visitante",
    notePlaceholder: "¿Qué deberían saber? Dónde ponerse, cuándo venir, qué te llamó la atención.",
    noteExamples: "Por ejemplo: «Se ve mejor desde el lado norte hacia las cuatro, cuando entra el sol». O: «En esta plaza hubo una iglesia hasta 1755».",
    noteShownAs: (name) => `Aparece como ${name}.`,
    noteShownAnon: "Aparece como «Un visitante».",
    noteAdd: "Añadir nota",
    noteSave: "Guardar nota",
    noteDelete: "Eliminar nota",
    noteSaving: "Guardando...",
    noteFailed: "No se ha enviado. Inténtalo de nuevo en un momento.",
    noteSignIn: "Inicia sesión primero y luego escribe tu nota.",
    noteYours: "Tu nota",
    noteVisitor: "Un visitante",
    homeShelfMeta: (n, country) => `${n} árboles \u00b7 ${country}`,
    citiesCrumb: "Ciudades",
    citiesTitle: "Todas las ciudades del mapa",
    citiesHeading: "Todas las ciudades del mapa",
    citiesLead: (c, t) => `${c} ciudades, ${t} árboles.`,
    citiesDescription: "Todas las ciudades del mapa, por país: los árboles antiguos y singulares de cada una, verificados, con su historia y su sitio exacto.",
    exploreTitle: "Mapa de árboles históricos del mundo",
    exploreDescription: "El mapa interactivo de todos los árboles históricos verificados del sitio, cada marcador un árbol ante el que merece la pena plantarse.",
    exploreHeading: "El mapa de árboles históricos",
    exploreHeadLead: "El {c} de árboles históricos",
    exploreHeadWord: "mapa",
    mapPill: "Mapa",
    exploreNote: "Cada marcador es un árbol que merece el paseo. Encuentra uno cerca de ti, o donde vayas a ir.",
    homeTitle: "Ancient Trees: árboles singulares cerca de ti",
    homeDescription: "Encuentra los árboles históricos que tienes alrededor, cada uno con su historia, sus fuentes, su sitio exacto y cómo llegar desde donde estás.",
    homeHeroLead: "Árboles que merecen el paseo,",
    homeHeroEm: "estés donde estés.",
    homeSub: "Hecho para quien disfruta de estar al aire libre. Encuentra \u00e1rboles singulares cerca, pasa por unos cuantos en una tarde, lee la historia de cada uno y marca los que visitas.",
    homeFindH: "Los árboles que tienes cerca, ahora mismo.",
    homeFindBody: "Ves los \u00e1rboles singulares m\u00e1s cercanos al sitio donde est\u00e1s, con el tiempo a pie y c\u00f3mo llegar al m\u00e1s pr\u00f3ximo.",
    homeWalkH: "Una ruta que pasa por los que merecen la pena.",
    homeWalkBody: "Los \u00e1rboles m\u00e1s singulares, unidos en un paseo de una tarde, cada uno con su historia y el mes en que luce m\u00e1s.",
    homeCollectH: "Marca los árboles que visitas.",
    homeCollectBody: "Marca cada \u00e1rbol cuando est\u00e9s delante y mira crecer tu colecci\u00f3n en \u00e1rboles, ciudades y especies. Los \u00e1rboles m\u00e1s raros y m\u00e1s antiguos cuentan m\u00e1s.",
    homeDirectoryH: "Árboles históricos en cualquier parte",
    homeMission: "Estamos cartografiando todos los árboles singulares del mundo, y nos vendría bien tu ayuda. Si conoces un buen árbol, o quieres cartografiar una ciudad entera,",
    homeMissionLink: "cuéntanoslo",
    mapFilterGroup: "Filtrar el mapa",
    mapFilterFav: "Quiero visitar",
    wantAdded: "Añadido a Quiero visitar",
    wantRemoved: "Quitado de Quiero visitar",
    wantView: "Ver",
    wantUndo: "Deshacer",
    mapFilterMine: "Coleccionados",
    mapFilterSpecies: "Especie",
    speciesSearchPrompt: "¿Qué árbol buscas?",
    anySpecies: "Cualquier especie",
    speciesNoMatch: "Ninguna especie con ese nombre.",
    mapFilterFree: "Gratis",
    treeLabels: {
      "Youngest tree": "El más joven",
      "Urban curiosity": "Curiosidad urbana",
      "Continuously renewed": "Renovado continuamente",
      "Young regrowth": "Rebrote joven",
      "Deliberately planted, not inherited": "Plantado a propósito, no heredado",
      "Young replacement": "Reemplazo joven",
      "Ensemble": "Conjunto",
      "Recent planting, ancient provenance": "Plantación reciente, origen antiguo",
    },
    metaLead: (sp, age, where, size) => {
      const n = (v: number) => String(v).replace(".", ",");
      const m = size?.girth ? `de ${n(size.girth)} m de perímetro`
        : size?.height ? `de ${n(size.height)} m de altura` : "";
      return sp && age ? `${sp} de unos ${age} años en ${where}.`
        : sp && m ? `${sp} ${m} en ${where}.`
        : sp ? `${sp} en ${where}.`
        : age ? `Árbol de unos ${age} años en ${where}.`
        : m ? `Árbol ${m} en ${where}.` : `Árbol singular en ${where}.`;
    },
    distanceAway: (d) => `a ${d}`,
    labelSpecies: "Especie",
    labelRegister: "En el registro oficial",
    labelGirth: "Perímetro",
    labelHeight: "Altura",
    collectShort: "Coleccionar",
    treesIn: (p) => `Árboles de ${p}`,
    notesAll: (n) => `Las ${n} notas`,
    labelAge: "Edad estimada",
    labelLocation: "Ubicación",
    labelAccess: "Acceso",
    labelGettingThere: "Cómo llegar",
    factAge: "Edad",
    factPin: "Ubicación",
    factYearsOld: "Años",
    locApprox: "Ubicación aproximada.",
    ticketNeeded: "Necesitas una entrada para ver este árbol",
    pinExact: "Exacta",
    pinApproximate: "Aproximada",
    discoverMore: "Descubrir más",
    sourcesHeading: "Fuentes",
    sourcesLine: "Nuestras historias se escriben con IA, a partir de las fuentes de abajo y de lo que nos cuentan los visitantes.",
    howWeCheck: "Cómo elegimos y comprobamos los árboles",
    takeMeThere: "Cómo llegar",
    droppedPin: "Ubicación marcada",
    droppedAdd: "Añadir un árbol aquí",
    droppedDirections: "Cómo llegar",
    showOnMap: "Ver en el mapa",
    showPhoto: "Ver la foto",
    openFullMap: "Abrir el mapa completo",
    dirTitle: "Abrir la ruta en",
    noPhotoYet: "Aún sin foto",
    pinShowUs: "Muéstranos dónde está",
    pinTitle: "¿Dónde está realmente?",
    pinHelp: "Mueve el mapa hasta que el marcador quede sobre el árbol.",
    pinZoom: "Acerca el mapa todo lo que quieras. Podr\u00e1s enviarlo cuando hayas movido el marcador.",
    pinMoved: (m) => `Está a ${m} m de donde lo tenemos.`,
    pinSend: "El árbol está aquí",
    pinSending: "Enviando",
    pinDone: "Lo comprobaremos y moveremos el marcador.",
    pinFailed: "No se ha podido enviar. Inténtalo de nuevo en un momento.",
    pinNeedsAccount: "Con una cuenta puedes enviarlo y ver qué ha cambiado tu corrección.",
    cancel: "Cancelar",
    appleMaps: "Apple Maps",
    goBack: "Atrás",
    chipOldest: "Árbol más antiguo",
    googleMaps: "Google Maps",
    seenIt: "Coleccionar este árbol",
    worthItAsk: (n) => `Sí, ${n} mereció la pena`,
    worthItDone: (n) => `Te pareció que ${n} merecía la pena. Toca para deshacer`,
    seenItDone: "Coleccionado",
    collectTitle: (n) => `Coleccionar ${n}`,
    collectLead: "Haz una foto para añadirlo a tus árboles.",
    collectPhoto: "Elegir una foto",
    collectCamera: "Hacer una foto",
    collectLibrary: "Elegir de tus fotos",
    collectNoPhoto: "Coleccionar sin foto",
    collectedTitle: (n) => `Has coleccionado ${n}`,
    collectedOn: (d) => `El ${d}.`,
    uncollect: "Quitar de coleccionados",
    uncollected: "Quitado de coleccionados",
    uncollectQ: (n) => `¿Quitar ${n} de tus árboles coleccionados?`,
    uncollectBody: "Tus fotos se conservan. El árbol sale de Mis árboles hasta que vuelvas a coleccionarlo.",
    uncollectYes: "Quitar",
    keepIt: "Conservarlo",
    nearbyTrees: "Árboles cercanos",
    somethingWrong: "Aquí hay un error",
    suggestAnother: "Sugerir otro árbol",
    share: "Compartir",
    shareCopied: "Enlace copiado",
    correctDetail: "Corregir un detalle de esta página",
    worthVote: (n) => `Sí, ${n} mereció la pena`,
    worthReport: "Hay un error",
    worthWhatsWrong: "¿Qué pasa?",
    worthDead: "Está muerto o ya no está",
    worthDeadQ: "¿Qué encontraste allí? (opcional)",
    worthDeadPh: "Un tocón, un tronco caído o nada, y cuándo estuviste",
    worthWrongLoc: "Ubicación incorrecta",
    worthWrongLocQ: "¿Dónde está realmente? (opcional)",
    worthWrongLocPh: "Una esquina, un punto de referencia o un marcador de un mapa",
    worthWhichTree: "No supe qué árbol era",
    worthWhichTreeQ: "¿Cuál miraste? (opcional)",
    worthWhichTreePh: "El tronco más grueso, el más cercano al camino, junto al banco",
    worthCouldNotReach: "No pude llegar",
    worthCouldNotReachQ: "¿Qué te lo impidió? (opcional)",
    worthCouldNotReachPh: "Una verja cerrada, una valla, el horario, terreno privado",
    worthTwice: "Está dos veces en el mapa",
    worthTwiceQ: "¿Cuál es el otro árbol? (opcional)",
    worthTwicePh: "Su nombre, o dónde está el otro marcador",
    worthSomethingElse: "Otra cosa",
    worthMine: "Una foto de aquí es mía",
    worthSomethingElseQ: "Cuéntanoslo en una línea.",
    worthSomethingElsePh: "En qué nos equivocamos o qué nos falta",
    worthThanks: "Gracias, lo revisaremos.",
    worthThanksDetail: "Gracias, nos ayuda.",
    worthDetailLabel: "¿Algo que nos ayude a comprobarlo? (opcional)",
    worthSend: "Enviar",
    actions: "Acciones",
    unknownAge: "edad desconocida",
    approxLocationChip: "ubicación aproximada",
    noPhotoLicence: "Todav\u00eda no tenemos una foto de este \u00e1rbol.",
    addPhotoBtn: "Añadir foto",
    addPhotoBtnQuiet: "Añade tu propia foto",
    photoCanGoHere: "Si t\u00fa has hecho una, puedes a\u00f1adirla aqu\u00ed.",
    addPhotoSignIn: "Inicia sesión primero y luego elige tu foto.",
    addPhotoSending: "Enviando...",
    addPhotoBadFile: "No se pudo leer esa imagen. Prueba con otra.",
    addPhotoThanks: "Gracias. Revisamos cada foto antes de publicarla y te diremos qué ha pasado con la tuya.",
    addPhotoFailed: "No se ha podido enviar. Inténtalo de nuevo en un momento.",
    addPhotoWaiting: "Enviada",
    dayTripAway: "Excursión de un día",
    dayTripWhere: (place, km, dir) => `${place}, a ${km} km ${({"north": "al norte", "north-east": "al noreste", "east": "al este", "south-east": "al sureste", "south": "al sur", "south-west": "al suroeste", "west": "al oeste", "north-west": "al noroeste"} as Record<string, string>)[dir] ?? dir}`,
    addPhotoOnPage: "Tu foto está en esta página",
    yourPhoto: "Tu foto",
    yourPhotos: "Tus fotos",
    photoMore: "Más",
    ownPhotoTitle: "¿Has hecho tú esta foto?",
    ownPhotoBody: "Parece una captura de pantalla. Solo podemos usar fotos hechas por ti.",
    ownPhotoYes: "Sí, la hice yo",
    ownPhotoNo: "No",
    photoDeleteTitle: "¿Eliminar esta foto?",
    photoDeleteBody: "Se quita de tus árboles. Si ya está en la página del árbol, se queda allí.",
    photoDeleteBtn: "Eliminar foto",
    photoDeleted: "Foto eliminada",
    addPhotoSeeMine: "Verla en Mis árboles",
    addPhotoShare: "Compartir tu foto",
    sharePhotoText: (tree, city) => `Mi foto de ${tree} en ${city} está en Ancient Trees.`,
    shareAddedText: "He puesto este árbol en el mapa.",
    havePhotographed: "¿Has fotografiado este árbol?",
    havePhotographedLine: "Si la tuya muestra mejor el \u00e1rbol, podemos ponerla en lugar de la foto de arriba, o a su lado.",
    goNote: "El botón de arriba abre las indicaciones en tu aplicación de mapas.",
    approxNote: "El marcador se\u00f1ala la zona, no el \u00e1rbol en s\u00ed, as\u00ed que busca por aqu\u00ed.",
    knowExactly: "¿Sabes exactamente dónde está?",
    couldUseHelp: "Nos vendría bien tu ayuda.",
    researchedRemotely: "Si conoces este \u00e1rbol, puedes decirnos qu\u00e9 hemos puesto mal o qu\u00e9 falta.",
    knowMoreThanUs: "¿Sabes más que nosotros?",
    ifOlderTree: (c) => `Si conoces un árbol más antiguo en ${c}, o ves aquí un error, dínoslo y lo corregimos.`,
    home: "Inicio",
    backToTrees: (n) => `\u2190 ${n === 1 ? "El \u00e1rbol" : `Los ${n} \u00e1rboles`}`,
    treesOnMap: (n) => `${n} ${n === 1 ? "\u00e1rbol" : "\u00e1rboles"} en el mapa`,
    heading: (c) => `\u00c1rboles hist\u00f3ricos de ${c}`,
    readMore: "Leer m\u00e1s",
    visitedOf: (n, city) => `visitados en ${city}`,
    seeCollection: "Ver tu colecci\u00f3n completa",
    mappingAll: "Estamos cartografiando todos los \u00e1rboles singulares del mundo.",
    missingOrWrong: (city) => `\u00bfConoces uno en ${city} que nos falte, o ves aqu\u00ed un error?`,
    tellUs: "Cu\u00e9ntanoslo",
    faqHeading: "Preguntas frecuentes",
    moreOnOldest: "M\u00e1s sobre el \u00e1rbol m\u00e1s antiguo",
    nearbyCities: "Árboles antiguos en ciudades cercanas",
    allCities: "Todas las ciudades del mapa",
    oldestQuestion: (city) => `\u00bfCu\u00e1l es el \u00e1rbol m\u00e1s antiguo de ${city}?`,
    fullAnswer: "La respuesta completa, con mapa y c\u00f3mo llegar.",
    suggestTree: "\u00bfConoces un \u00e1rbol que merezca estar en esta lista?",
    sendIt: "Env\u00edanoslo",
    walkRoutes: "Rutas a pie",
    inTheApp: "en la app",
    appPitchTreeTitle: "Colecciona los árboles que visitas",
    appPitchTreeBody: "Con la app puedes marcar este, encontrar una ruta que pasa por unos cuantos más y ver crecer tu colección ciudad a ciudad.",
    appPitchCityTitle: "Visítalos con la app",
    appPitchCityBody: "Con la app puedes seguir una ruta a pie por estos árboles, guardar los que quieres ver y marcar cada uno que visitas.",
    appPitchCityBodyNoWalks: "Con la app puedes guardar los árboles que quieres ver y marcar cada uno que visitas.",
    getTheApp: "Descargar la app",
    whereAmI: "D\u00f3nde estoy",
    cardMore: "Leer m\u00e1s y c\u00f3mo llegar \u2192",
    cardSave: "Guardar",
    cardSaved: "Guardado",
    noteLike: "Me gusta esta nota",
    noteLiked: "Te gusta esta nota",
    photoLike: "Me gusta esta foto",
    photoLiked: "Te gusta esta foto",
    worthTheVisit: "Merece la visita",
    photoHeartsOne: "1 corazón",
    photoHeartsMany: "{n} corazones",
    photoHeartsWho: "Ver quién dio un corazón",
    activityIntro: "Corazones en tus fotos y nuevos seguidores",
    activityEmpty: "Aún no hay nada. Cuando alguien dé un corazón a una de tus fotos o te siga, aparecerá aquí.",
    activityOne: "{a} ha dado un corazón a tu foto de {t}.",
    activityTwo: "{a} y {b} han dado un corazón a tu foto de {t}.",
    activityMore: "{a} y {n} más han dado un corazón a tu foto de {t}.",
    activityNew: "Nuevo",
    activityEarlier: "Anteriores",
    activityFollow: "{a} ha empezado a seguirte.",
    activityFollowBack: "Seguir también",
    activityFollowing: "Siguiendo",
    walkMoreTrees: (c) => `Recorre m\u00e1s \u00e1rboles en ${c}`,
    whatElseStands: (c) => `\u00bfQuieres saber qu\u00e9 m\u00e1s sigue en pie en ${c}? Mira`,
    allTreesLink: (n, c) => `los ${n} \u00e1rboles singulares de ${c}`,
    orDiscover: "o descubre",
    whichIsOldest: (c) => `cu\u00e1l es el \u00e1rbol m\u00e1s antiguo de ${c}`,
    moreTrees: "M\u00e1s \u00e1rboles",
    oldestTreeCrumb: "El \u00e1rbol m\u00e1s antiguo",
    fullStory: "La historia completa de este \u00e1rbol",
    cityHasMore: (c) => `${c} tiene m\u00e1s \u00e1rboles que merecen la visita:`,
    sentenceEnd: ".",
    photoCredit: (credit) => `Foto: ${credit}`,
    ambassadorRole: (place) => `Cuida la lista de ${place}`,
    peopleSuggested: "Sugerencias",
    peoplePhotographed: (n, place) => n === 1 ? `1 árbol fotografiado en ${place}` : `${n} árboles fotografiados en ${place}`,
    peoplePhotographedAny: (n) => n === 1 ? `1 árbol fotografiado` : `${n} árboles fotografiados`,
    ageYears: (n) => `${n} años`,
    seenChip: "Coleccionado",
    seasonChip: { bloom: "En flor", autumn: "Color de otoño", fruit: "Con fruto", leaves: "Hojas nuevas", catkins: "Amentos", winter: "Silueta invernal", peak: "En temporada" },
    ambassadorBecomeThe: (place) => `Sé el embajador de ${place}`,
    ambassadorBecomeA: (place) => `Hazte embajador de ${place}`,
    ambassadorOf: (place) => `Embajador de ${place}`,
    ambassadorBecomeOneToo: "Hazte tú también",
    ambassadorApplied: "Solicitud enviada.",
    ambassadorAskTitle: (place) => `¿Quieres cuidar la lista de ${place}?`,
    ambassadorJoinTitle: (place) => `¿Quieres cuidar la lista de ${place}?`,
    ambassadorsLabel: "Embajadores",
    ambassadorAskBody: "Un embajador nos ayuda a acertar con los \u00e1rboles de este lugar.",
    ambassadorAskPoints: ["Añade fotos de los árboles", "Comprueba los datos y dinos qué árboles faltan", "Ayuda a preparar paseos que pasen por ellos"],
    ambassadorAskSend: "Solicitar",
    ambassadorNotNow: "Ahora no",
    ambassadorSentTitle: "Solicitud enviada",
    ambassadorSentBody: "Pronto te escribiremos con algunas preguntas sobre la lista.",
    ambassadorWriteTo: (email) => `Te escribiremos a ${email}.`,
    ambassadorDone: "Listo",
    plusRowTitle: "Ancient Trees Plus",
    plusRow: "Ayuda a crear Ancient Trees Plus",
    highlights: "Destacados",
    allTrees: (n) => (n === 1 ? "1 árbol" : `Los ${n} árboles`),
    treesInView: (n) => (n === 1 ? "1 árbol" : `${n} árboles`),
    zoomForMore: "Acerca el mapa para ver el resto",
    readInApp: "Lee su historia en la app",
    plusAskBody: "Estamos preparando Plus para que Ancient Trees sea una plataforma sostenible. ¿Qué te gustaría que hiciera que todavía no hace?",
    plusIdeaPh: "Me gustaría…",
    plusNext: "Siguiente",
    plusSkip: "Omitir",
    plusChoiceTitle: "¿Qué querrías más?",
    plusPickTwo: "Elige hasta dos.",
    plusOptions: { walks: "Paseos de árboles recomendados para una escapada urbana", offline: "Descargar mapas sin conexión", season: "Avisos de temporada cuando los árboles están en su mejor momento", log: "Un registro más completo de cada árbol que has coleccionado" },
    plusOther: "Otra cosa",
    plusOtherPh: "¿Qué te gustaría?",
    plusSend: "Enviar",
    plusThanksTitle: "Gracias",
    plusThanksBody: "¿Quieres que te avisemos cuando esté disponible?",
    plusTellMe: "Avísame",
    plusNoThanks: "No, gracias",
    plusOnListTitle: "Estás en la lista",
    plusDone: "Listo",
    photoOpen: "Abrir la foto",
    photoPrev: "Foto anterior",
    photoNext: "Foto siguiente",
    photoNumber: (n, total) => `Foto ${n} de ${total}`,
    appStoreBadge: "Consigue Ancient Trees en el App Store",
    openInApp: "Abrir en la app",
    androidTitle: "Estamos trabajando en la app de Android",
    androidNote: "Todavía no hay una app para Android. Deja tu correo y te escribiremos el día que la haya.",
    emailLabel: "Correo electrónico",
    notifyMe: "Avísame",
    waitlistSent: "Ya est\u00e1s en la lista. Te avisaremos cuando la app est\u00e9 en Android.",
    scanToOpen: "Escanéalo con tu teléfono para abrirlo ahí.",
    photoClose: "Cerrar",
    photoFull: "Verla a tamaño completo",
    etEdit: "Editar árbol",
    etSuggest: "Sugerir un cambio",
    etMore: "Más",
    etSave: "Guardar",
    etSend: "Enviar",
    etPhotos: "Fotos",
    etAdd: "Añadir",
    etWhere: "Dónde está",
    etYourPin: "Tu marcador",
    etMovePin: "Mover el marcador",
    etPinHint: "Arrastra el mapa hasta que el marcador quede sobre el árbol.",
    etPinDone: "Listo",
    etAbout: "Sobre el árbol",
    etName: "Nombre",
    etNamePh: "¿Cómo lo llamas?",
    etSpecies: "Especie",
    etSpeciesPh: "Aún no lo sé",
    etAge: "Edad aproximada",
    etAgePh: "¿Cuántos años tiene?",
    etGirth: "Perímetro a la altura del pecho",
    etGirthPh: "En metros. Un abrazo equivale a unos 1,5 m.",
    etHeightPh: "En metros, más o menos",
    factsHint: "Añade o corrige lo que sepas. Lo revisamos antes de publicarlo.",
    etDescription: "Descripción",
    etNote: "Qué lo hace especial",
    etNotePh: "Una historia, lo que viste, por qué merece el paseo",
    etNoteHint: "Tus palabras aparecen en la página del árbol junto a tu nombre de perfil.",
    etRemove: "Quitar este árbol",
    etRemoveBody: "Tu foto va con él. Lo que ya nos has enviado se queda con nosotros.",
    etRemoveYes: "Quitar",
    etKeepIt: "Conservarlo",
    etDiscardTitle: "¿Descartar los cambios?",
    etDiscard: "Descartar",
    etKeepEditing: "Seguir editando",
    etTakenIn: "Hecha en",
    etDeletePhoto: "Eliminar foto",
    etPhotoDeleteBody: "Se quita de tus árboles. Si ya está en la página del árbol, se queda allí.",
    etPendingOwn: "Tus cambios están pendientes",
    etPendingOwnSub: "Aparecerán en la página del árbol cuando se aprueben.",
    etPendingSuggest: "Tu sugerencia está pendiente",
    etPendingSuggestSub: "Aparecerá en la página del árbol cuando se apruebe.",
    etThanks: "Gracias, lo revisaremos.",
    etFailed: "No se ha podido enviar. Inténtalo de nuevo en un momento.",
    etRemoveTitle: (n) => `¿Quitar ${n} de tus árboles?`,
  },
  it: {
    homeVerbFind: "Trova",
    homeVerbWalk: "Cammina",
    homeVerbCollect: "Colleziona",
    homeNearestChip: "Il più vicino a te",
    homeMinWalk: (n) => `${n} min a piedi`,
    homeWalkChip: "Passeggiata di un pomeriggio",
    homeTreesCount: (n) => `${n} alberi`,
    homeAboutTime: "circa 1h 10m",
    homePhoneTitle: "I tuoi alberi",
    homeStatTrees: "alberi",
    homeStatCities: "città",
    homeStatOldest: "anni",
    homeCollectedSpecies: "Specie collezionate",
    homeDirTopCities: "Città principali",
    homeDirCollections: "Collezioni",
    homeDirOldest: "Gli alberi più antichi",
    homeDirTopSpecies: "Specie principali",
    homeAllCities: (n) => `Tutte le ${n} città`,
    homeAllCollections: "Tutte le collezioni",
    homeOldestOfAll: "I più antichi di tutti",
    homeAllSpecies: (n) => `Tutte le ${n} specie`,
    homeFavH: "Le nostre città degli alberi preferite",
    homeVisitorsH: "Novità dai visitatori",
    homeOldestShelfH: "Gli alberi più antichi sulla nostra mappa",
    homeCountriesH: "Paesi",
    homeAllCountries: "Tutti i paesi",
    homeSpeciesH: "Specie",
    homeParksH: "Parchi",
    homeAllParks: "Tutti i parchi",
    seeAll: "Vedi tutti",
    visitorsIntro: "Foto scattate dai visitatori agli alberi, prima le più recenti.",
    visitorsEnd: "Hai visto tutte le foto per ora.",
    visitorsJustShared: "appena condiviso",
    visitorsLoading: "Caricamento di altre foto",
    feedNav: "Feed",
    feedIntro: "Alberi che le persone hanno aggiunto e foto che hanno scattato.",
    feedEveryone: "Tutti",
    feedFollowingChip: "Seguiti",
    feedNear: "Vicino a te",
    feedShowGrid: "Mostra in griglia",
    feedShowOne: "Mostra uno alla volta",
    feedAddedTree: "ha aggiunto un nuovo albero",
    feedPhotographed: "ha fotografato un albero",
    feedFirstFind: "Prima scoperta",
    feedPeopleH: "Persone che potresti conoscere",
    feedFindPeople: "Cerca persone",
    feedFollow: "Segui",
    feedJoinH: "Segui chi trova alberi",
    feedSignIn: "Accedi",
    feedTreesOne: "Ha fotografato 1 albero",
    feedTreesMany: "Ha fotografato {n} alberi",
    feedNotNow: "Non ora",
    feedEmptyAll: "Ancora niente di nuovo.",
    feedEmptyFollowing: "Le persone che segui non hanno ancora aggiunto niente.",
    feedEmptyNoOne: "Segui altre persone per vedere qui gli alberi che aggiungono.",
    feedEmptyNear: "Ancora niente di nuovo entro 100 km da te.",
    feedLocationOff: "Attiva la posizione per vedere gli alberi aggiunti entro 100 km.",
    feedEnd: "Per ora hai visto tutto.",
    feedLoadFailed: "Il feed non si è caricato. Riprova tra un momento.",
    gettingThere: "Come arrivarci",
    readLess: "Leggi meno",
    noPhotoAsk: "Sei stato qui? La tua sarebbe la prima su questa pagina.",
    notesHeading: "Da chi è stato qui",
    notesNone: "Nessuno ha ancora scritto di questo albero.",
    noteTranslate: "Traduci",
    notesBorrowed: "Qui vicino, a {tree}, un visitatore ha lasciato questo:",
    notesEmptyTitle: "Ancora nessuna nota",
    emptyPlaceTitle: "A {place} non ci sono ancora alberi sulla mappa",
    emptyHereTitle: "Qui non ci sono ancora alberi sulla mappa",
    emptyPlaceAsk: "Conosci un albero antico qui? Aggiungi il primo.",
    addTree: "Aggiungi un albero",
    knowCloserTree: "Conosci un albero speciale più vicino?",
    placeOnMap: "vedi sulla mappa",
    nearestTree: "Albero più vicino",
    kmFrom: "a {km} km da {place}",
    searchNoMatch: "Nessun risultato per «{q}». Controlla l'ortografia o prova un paese vicino.",
    searchRecent: "Recenti",
    searchClearAll: "Cancella tutto",
    searchPeople: "Persone",
    searchClear: "Cancella ricerca",
    searchPlaces: "Luoghi",
    searchTrees: "Alberi",
    searchNearYou: "Vicino a te",
    searchNearMe: "Alberi vicino a me",
    searchNearMeSub: "apri la mappa sulla tua posizione",
    searchStart: "Inizia da qui",
    searchOneTree: "{n} albero",
    searchNTrees: "{n} alberi",
    searchNCities: "{n} città",
    searchNPlaces: "{n} luoghi",
    searchNMapped: "{n} sulla mappa",
    searchRemoveRecent: "Rimuovi {name} dai recenti",
    notesEmptyAsk: "Hai visitato l'albero? Lascia una nota per il prossimo visitatore.",
    noteWrite: "Scrivi una nota",
    noteEditMine: "Modifica la tua nota",
    photoAddTitle: "La tua foto qui",
    photoAddAsk: "Hai visto questo albero? Mostra al prossimo visitatore com'è.",
    seasonsHeading: "Stagioni",
    seasonsTally: (n) => `${n} su 4`,
    seasonNames: { spring: "Primavera", summer: "Estate", autumn: "Autunno", winter: "Inverno" },
    seasonNow: "Ora",
    seasonsAll: "Fotografato in tutte e quattro le stagioni",
    seasonAddAria: (s) => `Aggiungi una foto di ${s.toLowerCase()}`,
    noteAsk: "Lascia una nota per il prossimo visitatore",
    noteSheetTitle: "Una nota per il prossimo visitatore",
    notePlaceholder: "Cosa dovrebbe sapere? Dove mettersi, quando venire, cosa hai notato.",
    noteExamples: "Per esempio: “Si vede meglio dal lato nord verso le quattro, quando entra il sole.” Oppure: “Su questa piazza c'era una chiesa fino al 1755.”",
    noteShownAs: (name) => `Compare come ${name}.`,
    noteShownAnon: "Compare come “Un visitatore”.",
    noteAdd: "Aggiungi nota",
    noteSave: "Salva nota",
    noteDelete: "Elimina nota",
    noteSaving: "Salvataggio...",
    noteFailed: "Non è andata a buon fine. Riprova tra un momento.",
    noteSignIn: "Accedi per scrivere la tua nota.",
    noteYours: "La tua nota",
    noteVisitor: "Un visitatore",
    homeShelfMeta: (n, country) => `${n} alberi \u00b7 ${country}`,
    citiesCrumb: "Città",
    citiesTitle: "Tutte le città sulla mappa",
    citiesHeading: "Tutte le città sulla mappa",
    citiesLead: (c, t) => `${c} città, ${t} alberi.`,
    citiesDescription: "Tutte le città sulla mappa, per paese: gli alberi antichi e notevoli di ognuna, verificati, con la loro storia e il punto esatto.",
    exploreTitle: "Mappa degli alberi monumentali del mondo",
    exploreDescription: "La mappa interattiva di tutti gli alberi monumentali verificati del sito, ogni segnaposto un albero davanti a cui vale la pena fermarsi.",
    exploreHeading: "La mappa degli alberi monumentali",
    exploreHeadLead: "La {c} degli alberi monumentali",
    exploreHeadWord: "mappa",
    mapPill: "Mappa",
    exploreNote: "Ogni segnaposto è un albero che vale la passeggiata. Trovane uno vicino a te, o dove stai andando.",
    homeTitle: "Ancient Trees: alberi monumentali vicino a te",
    homeDescription: "Trova gli alberi monumentali che hai intorno, ognuno con la sua storia, le sue fonti, il punto esatto e le indicazioni da dove sei.",
    homeHeroLead: "Alberi che valgono la passeggiata,",
    homeHeroEm: "ovunque tu sia.",
    homeSub: "Fatto per chi ama stare all'aperto. Trova alberi notevoli vicino a te, passa a vederne qualcuno in un pomeriggio, leggi la storia di ognuno e spunta quelli che visiti.",
    homeFindH: "Gli alberi vicino a te, adesso.",
    homeFindBody: "Vedi gli alberi notevoli pi\u00f9 vicini al punto in cui sei, con i minuti a piedi e le indicazioni per il pi\u00f9 vicino.",
    homeWalkH: "Una passeggiata tra quelli che meritano.",
    homeWalkBody: "Gli alberi pi\u00f9 notevoli, uniti in una passeggiata di un pomeriggio, ognuno con la sua storia e il mese in cui d\u00e0 il meglio.",
    homeCollectH: "Spunta gli alberi che visiti.",
    homeCollectBody: "Segna ogni albero quando ci sei davanti e guarda crescere la tua collezione di alberi, citt\u00e0 e specie. Gli alberi pi\u00f9 rari e pi\u00f9 vecchi valgono di pi\u00f9.",
    homeDirectoryH: "Alberi monumentali ovunque",
    homeMission: "Stiamo mappando tutti gli alberi notevoli del mondo, e il tuo aiuto ci serve. Se conosci un bell'albero, o vuoi mappare un'intera città,",
    homeMissionLink: "raccontacelo",
    mapFilterGroup: "Filtra la mappa",
    mapFilterFav: "Da visitare",
    wantAdded: "Aggiunto a Da visitare",
    wantRemoved: "Rimosso da Da visitare",
    wantView: "Vedi",
    wantUndo: "Annulla",
    mapFilterMine: "Collezionati",
    mapFilterSpecies: "Specie",
    speciesSearchPrompt: "Che albero è?",
    anySpecies: "Qualsiasi specie",
    speciesNoMatch: "Nessuna specie con quel nome.",
    mapFilterFree: "Gratis",
    treeLabels: {
      "Youngest tree": "Il più giovane",
      "Urban curiosity": "Curiosità urbana",
      "Continuously renewed": "Rinnovato di continuo",
      "Young regrowth": "Ricaccio giovane",
      "Deliberately planted, not inherited": "Piantato apposta, non ereditato",
      "Young replacement": "Sostituto giovane",
      "Ensemble": "Insieme",
      "Recent planting, ancient provenance": "Impianto recente, origine antica",
    },
    metaLead: (sp, age, where, size) => {
      const n = (v: number) => String(v).replace(".", ",");
      const m = size?.girth ? `di ${n(size.girth)} m di circonferenza`
        : size?.height ? `alto ${n(size.height)} m` : "";
      return sp && age ? `${sp} di circa ${age} anni a ${where}.`
        : sp && m ? `${sp} ${m} a ${where}.`
        : sp ? `${sp} a ${where}.`
        : age ? `Albero di circa ${age} anni a ${where}.`
        : m ? `Albero ${m} a ${where}.` : `Albero monumentale a ${where}.`;
    },
    distanceAway: (d) => `a ${d}`,
    labelSpecies: "Specie",
    labelRegister: "Nel registro ufficiale",
    labelGirth: "Circonferenza",
    labelHeight: "Altezza",
    collectShort: "Colleziona",
    treesIn: (p) => `Alberi di ${p}`,
    notesAll: (n) => `Tutte le ${n} note`,
    labelAge: "Età stimata",
    labelLocation: "Posizione",
    labelAccess: "Accesso",
    labelGettingThere: "Come arrivarci",
    factAge: "Età",
    factPin: "Posizione",
    factYearsOld: "Anni",
    locApprox: "Posizione approssimativa.",
    ticketNeeded: "Serve un biglietto per vedere questo albero",
    pinExact: "Esatta",
    pinApproximate: "Approssimativa",
    discoverMore: "Scopri di più",
    sourcesHeading: "Fonti",
    sourcesLine: "Le nostre storie sono scritte con l'IA, sulla base delle fonti qui sotto e di ciò che ci raccontano i visitatori.",
    howWeCheck: "Come scegliamo e verifichiamo gli alberi",
    takeMeThere: "Portami lì",
    droppedPin: "Segnaposto",
    droppedAdd: "Aggiungi un albero qui",
    droppedDirections: "Indicazioni",
    showOnMap: "Mostra sulla mappa",
    showPhoto: "Mostra la fotografia",
    openFullMap: "Apri la mappa completa",
    dirTitle: "Apri le indicazioni in",
    noPhotoYet: "Ancora nessuna foto",
    pinShowUs: "Mostraci dov'è",
    pinTitle: "Dov'è davvero?",
    pinHelp: "Sposta la mappa finché il segnaposto non è sopra l'albero.",
    pinZoom: "Ingrandisci quanto vuoi. Puoi inviare quando hai spostato il segnaposto.",
    pinMoved: (m) => `È a ${m} m da dove lo abbiamo segnato noi.`,
    pinSend: "L'albero è qui",
    pinSending: "Invio in corso",
    pinDone: "Lo controlleremo e sposteremo il segnaposto.",
    pinFailed: "Non è andato a buon fine. Riprova tra un momento.",
    pinNeedsAccount: "Con un account puoi inviarlo e vedere cosa ha cambiato la tua correzione.",
    cancel: "Annulla",
    appleMaps: "Apple Maps",
    goBack: "Indietro",
    chipOldest: "Albero più antico",
    googleMaps: "Google Maps",
    seenIt: "Colleziona questo albero",
    worthItAsk: (n) => `Sì, ${n} valeva la visita`,
    worthItDone: (n) => `Per te ${n} valeva la visita. Tocca per annullare`,
    seenItDone: "Collezionato",
    collectTitle: (n) => `Colleziona ${n}`,
    collectLead: "Scatta una foto per aggiungerlo ai tuoi alberi.",
    collectPhoto: "Scegli una foto",
    collectCamera: "Scatta una foto",
    collectLibrary: "Scegli dalle tue foto",
    collectNoPhoto: "Colleziona senza foto",
    collectedTitle: (n) => `Hai collezionato ${n}`,
    collectedOn: (d) => `Il ${d}.`,
    uncollect: "Rimuovi dai collezionati",
    uncollected: "Rimosso dai collezionati",
    uncollectQ: (n) => `Rimuovere ${n} dai tuoi alberi collezionati?`,
    uncollectBody: "Le tue foto restano salvate. Lo togliamo da I miei alberi finché non lo collezioni di nuovo.",
    uncollectYes: "Rimuovi",
    keepIt: "Tienilo",
    nearbyTrees: "Alberi nei dintorni",
    somethingWrong: "Qui c'è un errore",
    suggestAnother: "Segnala un altro albero",
    share: "Condividi",
    shareCopied: "Link copiato",
    correctDetail: "Correggi un dettaglio di questa pagina",
    worthVote: (n) => `Sì, ${n} valeva la visita`,
    worthReport: "Qualcosa non va",
    worthWhatsWrong: "Che cosa non va?",
    worthDead: "È morto o non c'è più",
    worthDeadQ: "Che cosa hai trovato lì? (facoltativo)",
    worthDeadPh: "Un ceppo, un tronco caduto, niente del tutto, e quando ci sei stato",
    worthWrongLoc: "Posizione sbagliata",
    worthWrongLocQ: "Dov'è davvero? (facoltativo)",
    worthWrongLocPh: "Un angolo di strada, un punto di riferimento o un segnaposto copiato da una mappa",
    worthWhichTree: "Non ho capito quale albero",
    worthWhichTreeQ: "Quale hai guardato? (facoltativo)",
    worthWhichTreePh: "Il tronco più grosso, quello vicino al sentiero, quello accanto alla panchina",
    worthCouldNotReach: "Non sono riuscito ad arrivarci",
    worthCouldNotReachQ: "Cosa te l'ha impedito? (facoltativo)",
    worthCouldNotReachPh: "Un cancello chiuso, una recinzione, gli orari, terreno privato",
    worthTwice: "È due volte sulla mappa",
    worthTwiceQ: "Quale altro albero è? (facoltativo)",
    worthTwicePh: "Il suo nome, o dove si trova l'altro segnaposto",
    worthSomethingElse: "Altro",
    worthMine: "Una foto qui è mia",
    worthSomethingElseQ: "Raccontacelo in una riga.",
    worthSomethingElsePh: "Che cosa abbiamo sbagliato, o che cosa ci manca",
    worthThanks: "Grazie, controlliamo.",
    worthThanksDetail: "Grazie, ci è utile.",
    worthDetailLabel: "Qualcosa che ci aiuti a verificare? (facoltativo)",
    worthSend: "Invia",
    actions: "Azioni",
    unknownAge: "età sconosciuta",
    approxLocationChip: "posizione approssimativa",
    noPhotoLicence: "Non abbiamo ancora una fotografia di questo albero.",
    addPhotoBtn: "Aggiungi foto",
    addPhotoBtnQuiet: "Aggiungi una tua foto",
    photoCanGoHere: "Se ne hai scattata una tu, puoi aggiungerla qui.",
    addPhotoSignIn: "Accedi per scegliere la tua foto.",
    addPhotoSending: "Invio in corso...",
    addPhotoBadFile: "Non è stato possibile leggere questa immagine. Prova con un'altra.",
    addPhotoThanks: "Grazie. Controlliamo ogni foto prima di pubblicarla e ti faremo sapere com'è andata con la tua.",
    addPhotoFailed: "L'invio non è andato a buon fine. Riprova tra poco.",
    addPhotoWaiting: "Inviata a noi",
    dayTripAway: "Una gita in giornata",
    dayTripWhere: (place, km, dir) => `${place}, ${km} km ${({"north": "a nord", "north-east": "a nord-est", "east": "a est", "south-east": "a sud-est", "south": "a sud", "south-west": "a sud-ovest", "west": "a ovest", "north-west": "a nord-ovest"} as Record<string, string>)[dir] ?? dir}`,
    addPhotoOnPage: "La tua foto è su questa pagina",
    yourPhoto: "La tua foto",
    yourPhotos: "Le tue foto",
    photoMore: "Altro",
    ownPhotoTitle: "Hai scattato tu questa foto?",
    ownPhotoBody: "Sembra uno screenshot. Possiamo usare solo foto scattate da te.",
    ownPhotoYes: "Sì, l'ho scattata io",
    ownPhotoNo: "No",
    photoDeleteTitle: "Eliminare questa foto?",
    photoDeleteBody: "Viene tolta dai tuoi alberi. Se è già sulla pagina dell'albero, resta lì.",
    photoDeleteBtn: "Elimina foto",
    photoDeleted: "Foto eliminata",
    addPhotoSeeMine: "Vedila in I miei alberi",
    addPhotoShare: "Condividi la tua foto",
    sharePhotoText: (tree, city) => `La mia foto di ${tree} a ${city} è su Ancient Trees.`,
    shareAddedText: "Ho messo questo albero sulla mappa.",
    havePhotographed: "Hai fotografato questo albero?",
    havePhotographedLine: "Se la tua mostra meglio l'albero, possiamo metterla al posto della foto qui sopra, o accanto.",
    goNote: "Il pulsante qui sopra apre le indicazioni nella tua app di mappe.",
    approxNote: "Il segnaposto indica la zona, non l'albero stesso, quindi guardati intorno qui.",
    knowExactly: "Sai esattamente dov'è?",
    couldUseHelp: "Ci farebbe comodo il tuo aiuto.",
    researchedRemotely: "Se conosci questo albero, puoi dirci cosa abbiamo sbagliato o tralasciato.",
    knowMoreThanUs: "Ne sai più di noi?",
    ifOlderTree: (c) => `Se conosci un albero più antico a ${c}, o vedi qui un errore, faccelo sapere e lo correggiamo.`,
    home: "Home",
    backToTrees: (n) => `\u2190 ${n === 1 ? "L\u2019albero" : `I ${n} alberi`}`,
    treesOnMap: (n) => `${n} ${n === 1 ? "albero" : "alberi"} sulla mappa`,
    heading: (c) => `Alberi monumentali di ${c}`,
    readMore: "Leggi di pi\u00f9",
    visitedOf: (n, city) => `visitati a ${city}`,
    seeCollection: "Vedi la tua collezione completa",
    mappingAll: "Stiamo mappando tutti gli alberi notevoli del mondo.",
    missingOrWrong: (city) => `Ne conosci uno a ${city} che ci manca, o vedi un errore qui?`,
    tellUs: "Segnalacelo",
    faqHeading: "Domande frequenti",
    moreOnOldest: "Altro sull'albero pi\u00f9 antico",
    nearbyCities: "Alberi antichi nelle città vicine",
    allCities: "Tutte le città sulla mappa",
    oldestQuestion: (city) => `Qual \u00e8 l'albero pi\u00f9 antico di ${city}?`,
    fullAnswer: "La risposta completa, con mappa e indicazioni.",
    suggestTree: "Conosci un albero che merita di stare in questo elenco?",
    sendIt: "Inviacelo",
    walkRoutes: "Percorsi a piedi",
    inTheApp: "nell'app",
    appPitchTreeTitle: "Colleziona gli alberi che visiti",
    appPitchTreeBody: "Con l'app puoi spuntare questo, trovare una passeggiata che passa da altri alberi e veder crescere la tua collezione città dopo città.",
    appPitchCityTitle: "Visitali con l'app",
    appPitchCityBody: "Con l'app puoi seguire una passeggiata tra questi alberi, salvare quelli che vuoi vedere e spuntare ognuno che visiti.",
    appPitchCityBodyNoWalks: "Con l'app puoi salvare gli alberi che vuoi vedere e spuntare ognuno che visiti.",
    getTheApp: "Scarica l'app",
    whereAmI: "Dove mi trovo",
    cardMore: "Leggi di pi\u00f9 e come arrivarci \u2192",
    cardSave: "Salva",
    cardSaved: "Salvato",
    noteLike: "Metti un cuore a questa nota",
    noteLiked: "Hai messo un cuore a questa nota",
    photoLike: "Metti un cuore a questa foto",
    photoLiked: "Hai messo un cuore a questa foto",
    worthTheVisit: "Vale la visita",
    photoHeartsOne: "1 cuore",
    photoHeartsMany: "{n} cuori",
    photoHeartsWho: "Vedi chi ha messo un cuore",
    activityIntro: "Cuori sulle tue foto e nuovi follower",
    activityEmpty: "Ancora niente. Quando qualcuno mette un cuore a una tua foto o inizia a seguirti, lo vedrai qui.",
    activityOne: "{a} ha messo un cuore alla tua foto di {t}.",
    activityTwo: "{a} e {b} hanno messo un cuore alla tua foto di {t}.",
    activityMore: "{a} e altri {n} hanno messo un cuore alla tua foto di {t}.",
    activityNew: "Nuove",
    activityEarlier: "Precedenti",
    activityFollow: "{a} ha iniziato a seguirti.",
    activityFollowBack: "Segui anche tu",
    activityFollowing: "Segui già",
    walkMoreTrees: (c) => `Scopri altri alberi a ${c}`,
    whatElseStands: (c) => `Vuoi sapere che altro \u00e8 rimasto in piedi a ${c}? Guarda`,
    allTreesLink: (n, c) => `i ${n} alberi monumentali di ${c}`,
    orDiscover: "oppure scopri",
    whichIsOldest: (c) => `qual \u00e8 l'albero pi\u00f9 antico di ${c}`,
    moreTrees: "Altri alberi",
    oldestTreeCrumb: "L'albero pi\u00f9 antico",
    fullStory: "La storia completa di questo albero",
    cityHasMore: (c) => `${c} ha altri alberi che meritano la visita:`,
    sentenceEnd: ".",
    photoCredit: (credit) => `Foto: ${credit}`,
    ambassadorRole: (place) => `Cura la lista di ${place}`,
    peopleSuggested: "Suggeriti",
    peoplePhotographed: (n, place) => n === 1 ? `Ha fotografato 1 albero a ${place}` : `Ha fotografato ${n} alberi a ${place}`,
    peoplePhotographedAny: (n) => n === 1 ? `Ha fotografato 1 albero` : `Ha fotografato ${n} alberi`,
    ageYears: (n) => `${n} anni`,
    seenChip: "Collezionato",
    seasonChip: { bloom: "In fiore", autumn: "Colori d'autunno", fruit: "Con frutti", leaves: "Foglie nuove", catkins: "Amenti", winter: "Sagoma invernale", peak: "Di stagione" },
    ambassadorBecomeThe: (place) => `Diventa l’ambasciatore di ${place}`,
    ambassadorBecomeA: (place) => `Diventa ambasciatore di ${place}`,
    ambassadorOf: (place) => `Ambasciatore di ${place}`,
    ambassadorBecomeOneToo: "Diventalo anche tu",
    ambassadorApplied: "Richiesta inviata.",
    ambassadorAskTitle: (place) => `Vuoi curare la lista di ${place}?`,
    ambassadorJoinTitle: (place) => `Vuoi curare la lista di ${place}?`,
    ambassadorsLabel: "Ambasciatori",
    ambassadorAskBody: "Un ambasciatore ci aiuta a raccontare bene gli alberi di questo posto.",
    ambassadorAskPoints: ["Aggiungi foto degli alberi", "Controlla i dati e dicci quali alberi mancano", "Aiuta a creare passeggiate tra questi alberi"],
    ambassadorAskSend: "Candidati",
    ambassadorNotNow: "Non ora",
    ambassadorSentTitle: "Richiesta inviata",
    ambassadorSentBody: "Presto ti scriveremo con qualche domanda sulla lista.",
    ambassadorWriteTo: (email) => `Ti scriveremo a ${email}.`,
    ambassadorDone: "Fatto",
    plusRowTitle: "Ancient Trees Plus",
    plusRow: "Aiutaci a creare Ancient Trees Plus",
    highlights: "In evidenza",
    allTrees: (n) => (n === 1 ? "1 albero" : `Tutti i ${n} alberi`),
    treesInView: (n) => (n === 1 ? "1 albero" : `${n} alberi`),
    zoomForMore: "Ingrandisci la mappa per vedere gli altri",
    readInApp: "Leggi la sua storia nell'app",
    plusAskBody: "Stiamo preparando Plus per fare di Ancient Trees una piattaforma sostenibile. Cosa vorresti che facesse che ancora non fa?",
    plusIdeaPh: "Vorrei…",
    plusNext: "Avanti",
    plusSkip: "Salta",
    plusChoiceTitle: "Cosa vorresti di più?",
    plusPickTwo: "Scegline fino a due.",
    plusOptions: { walks: "Passeggiate tra gli alberi consigliate per un viaggio in città", offline: "Mappe offline da scaricare", season: "Avvisi stagionali quando gli alberi danno il meglio", log: "Un diario più ricco di ogni albero che hai collezionato" },
    plusOther: "Qualcos'altro",
    plusOtherPh: "Cosa vorresti?",
    plusSend: "Invia",
    plusThanksTitle: "Grazie",
    plusThanksBody: "Vuoi che ti avvisiamo quando sarà pronto?",
    plusTellMe: "Avvisami",
    plusNoThanks: "No, grazie",
    plusOnListTitle: "Sei nella lista",
    plusDone: "Fatto",
    photoOpen: "Apri la fotografia",
    photoPrev: "Fotografia precedente",
    photoNext: "Fotografia successiva",
    photoNumber: (n, total) => `Fotografia ${n} di ${total}`,
    appStoreBadge: "Scarica Ancient Trees su App Store",
    openInApp: "Apri nell'app",
    androidTitle: "Stiamo lavorando all'app per Android",
    androidNote: "Non c'è ancora un'app per Android. Lascia la tua email e ti scriveremo il giorno in cui ci sarà.",
    emailLabel: "Indirizzo email",
    notifyMe: "Avvisami",
    waitlistSent: "Sei in lista. Ti avviseremo quando l'app sar\u00e0 su Android.",
    scanToOpen: "Scansionalo con il telefono per aprirlo lì.",
    photoClose: "Chiudi",
    photoFull: "Vedila a dimensione intera",
    etEdit: "Modifica albero",
    etSuggest: "Suggerisci una modifica",
    etMore: "Altro",
    etSave: "Salva",
    etSend: "Invia",
    etPhotos: "Foto",
    etAdd: "Aggiungi",
    etWhere: "Dove si trova",
    etYourPin: "Il tuo segnaposto",
    etMovePin: "Sposta il segnaposto",
    etPinHint: "Trascina la mappa finché il segnaposto è sull'albero.",
    etPinDone: "Fatto",
    etAbout: "Sull'albero",
    etName: "Nome",
    etNamePh: "Come lo chiami?",
    etSpecies: "Specie",
    etSpeciesPh: "Non lo so ancora",
    etAge: "Età approssimativa",
    etAgePh: "Quanti anni ha?",
    etGirth: "Circonferenza all'altezza del petto",
    etGirthPh: "In metri. Un abbraccio è circa 1,5 m.",
    etHeightPh: "In metri, circa",
    factsHint: "Aggiungi o correggi quello che sai. Lo controlliamo prima di pubblicarlo.",
    etDescription: "Descrizione",
    etNote: "Cosa lo rende speciale",
    etNotePh: "Una storia, cosa hai visto, perché vale la passeggiata",
    etNoteHint: "Le tue parole compaiono sulla pagina dell'albero con il nome del tuo profilo.",
    etRemove: "Rimuovi questo albero",
    etRemoveBody: "Anche la tua foto viene rimossa. Quello che ci hai già inviato resta da noi.",
    etRemoveYes: "Rimuovi",
    etKeepIt: "Tienilo",
    etDiscardTitle: "Annullare le modifiche?",
    etDiscard: "Annulla le modifiche",
    etKeepEditing: "Continua a modificare",
    etTakenIn: "Scattata a",
    etDeletePhoto: "Elimina foto",
    etPhotoDeleteBody: "Viene tolta dai tuoi alberi. Se è già sulla pagina dell'albero, resta lì.",
    etPendingOwn: "Le tue modifiche sono in attesa",
    etPendingOwnSub: "Compaiono sulla pagina dell'albero una volta approvate.",
    etPendingSuggest: "Il tuo suggerimento è in attesa",
    etPendingSuggestSub: "Compare sulla pagina dell'albero una volta approvato.",
    etThanks: "Grazie, daremo un'occhiata.",
    etFailed: "Non è andato a buon fine. Riprova tra un momento.",
    etRemoveTitle: (n) => `Rimuovere ${n} dai tuoi alberi?`,
  },
  nl: {
    homeVerbFind: "Vind",
    homeVerbWalk: "Wandel",
    homeVerbCollect: "Verzamel",
    homeNearestChip: "Dichtst bij jou",
    homeMinWalk: (n) => `${n} min lopen`,
    homeWalkChip: "Middagwandeling",
    homeTreesCount: (n) => `${n} bomen`,
    homeAboutTime: "ongeveer 1 uur 10 min",
    homePhoneTitle: "Jouw bomen",
    homeStatTrees: "bomen",
    homeStatCities: "steden",
    homeStatOldest: "jaar oud",
    homeCollectedSpecies: "Verzamelde soorten",
    homeDirTopCities: "Populaire steden",
    homeDirCollections: "Collecties",
    homeDirOldest: "Oudste bomen",
    homeDirTopSpecies: "Populaire soorten",
    homeAllCities: (n) => `Alle ${n} steden`,
    homeAllCollections: "Alle collecties",
    homeOldestOfAll: "De oudste van allemaal",
    homeAllSpecies: (n) => `Alle ${n} soorten`,
    homeFavH: "Onze favoriete bomensteden",
    homeVisitorsH: "Nieuw van bezoekers",
    homeOldestShelfH: "De oudste bomen op onze kaart",
    homeCountriesH: "Landen",
    homeAllCountries: "Alle landen",
    homeSpeciesH: "Soorten",
    homeParksH: "Parken",
    homeAllParks: "Alle parken",
    seeAll: "Alles bekijken",
    visitorsIntro: "Foto's die mensen bij de bomen maakten, de nieuwste eerst.",
    visitorsEnd: "Je hebt alle foto's tot nu toe gezien.",
    visitorsJustShared: "net gedeeld",
    visitorsLoading: "Meer foto's laden",
    feedNav: "Feed",
    feedIntro: "Bomen die mensen toevoegden en foto's die ze maakten.",
    feedEveryone: "Iedereen",
    feedFollowingChip: "Volgend",
    feedNear: "In de buurt",
    feedShowGrid: "Als raster tonen",
    feedShowOne: "Eén voor één tonen",
    feedAddedTree: "heeft een nieuwe boom toegevoegd",
    feedPhotographed: "heeft een boom gefotografeerd",
    feedFirstFind: "Eerste vondst",
    feedPeopleH: "Mensen die je misschien kent",
    feedFindPeople: "Mensen zoeken",
    feedFollow: "Volgen",
    feedJoinH: "Volg mensen die bomen vinden",
    feedSignIn: "Inloggen",
    feedTreesOne: "1 boom gefotografeerd",
    feedTreesMany: "{n} bomen gefotografeerd",
    feedNotNow: "Niet nu",
    feedEmptyAll: "Nog niets nieuws.",
    feedEmptyFollowing: "Wie je volgt, heeft nog niets toegevoegd.",
    feedEmptyNoOne: "Volg mensen om hier de bomen te zien die ze toevoegen.",
    feedEmptyNear: "Nog niets nieuws binnen 100 km van jou.",
    feedLocationOff: "Zet je locatie aan om de bomen te zien die mensen binnen 100 km toevoegden.",
    feedEnd: "Je hebt alles tot nu toe gezien.",
    feedLoadFailed: "De feed kon niet laden. Probeer het zo nog eens.",
    gettingThere: "Hoe kom je er",
    readLess: "Minder lezen",
    noPhotoAsk: "Hier geweest? Dan is die van jou de eerste op deze pagina.",
    notesHeading: "Van mensen die hier stonden",
    notesNone: "Nog niemand heeft over deze boom geschreven.",
    noteTranslate: "Vertalen",
    notesBorrowed: "Vlakbij, bij {tree}, liet een bezoeker dit achter:",
    notesEmptyTitle: "Nog geen notities",
    emptyPlaceTitle: "Nog geen bomen op de kaart in {place}",
    emptyHereTitle: "Hier staan nog geen bomen op de kaart",
    emptyPlaceAsk: "Ken je hier een oude boom? Voeg de eerste toe.",
    addTree: "Boom toevoegen",
    knowCloserTree: "Ken jij een bijzondere boom dichterbij?",
    placeOnMap: "bekijk op de kaart",
    nearestTree: "Dichtstbijzijnde boom",
    kmFrom: "{km} km van {place}",
    searchNoMatch: "Niets gevonden voor ‘{q}’. Controleer de spelling, of probeer een plaats in de buurt.",
    searchRecent: "Recent",
    searchClearAll: "Alles wissen",
    searchPeople: "Mensen",
    searchClear: "Zoekopdracht wissen",
    searchPlaces: "Plaatsen",
    searchTrees: "Bomen",
    searchNearYou: "In de buurt",
    searchNearMe: "Bomen bij mij in de buurt",
    searchNearMeSub: "open de kaart op jouw locatie",
    searchStart: "Begin hier",
    searchOneTree: "{n} boom",
    searchNTrees: "{n} bomen",
    searchNCities: "{n} steden",
    searchNPlaces: "{n} plaatsen",
    searchNMapped: "{n} op de kaart",
    searchRemoveRecent: "{name} uit recent verwijderen",
    notesEmptyAsk: "Ben je bij de boom geweest? Laat een notitie achter voor de volgende bezoeker.",
    noteWrite: "Notitie schrijven",
    noteEditMine: "Je notitie bewerken",
    photoAddTitle: "Jouw foto hier",
    photoAddAsk: "Deze boom gezien? Laat de volgende bezoeker zien hoe hij eruitziet.",
    seasonsHeading: "Seizoenen",
    seasonsTally: (n) => `${n} van 4`,
    seasonNames: { spring: "Lente", summer: "Zomer", autumn: "Herfst", winter: "Winter" },
    seasonNow: "Nu",
    seasonsAll: "Gefotografeerd in alle vier seizoenen",
    seasonAddAria: (s) => `Foto uit de ${s.toLowerCase()} toevoegen`,
    noteAsk: "Laat een notitie achter voor de volgende bezoeker",
    noteSheetTitle: "Een notitie voor de volgende bezoeker",
    notePlaceholder: "Wat moeten ze weten? Waar ze moeten staan, wanneer ze moeten komen, wat jou opviel.",
    noteExamples: "Bijvoorbeeld: “Het mooist vanaf de noordkant rond vier uur, als de zon erdoor valt.” Of: “Op dit plein stond tot 1755 een kerk.”",
    noteShownAs: (name) => `Zichtbaar als ${name}.`,
    noteShownAnon: "Zichtbaar als “Een bezoeker”.",
    noteAdd: "Notitie plaatsen",
    noteSave: "Notitie opslaan",
    noteDelete: "Notitie verwijderen",
    noteSaving: "Opslaan...",
    noteFailed: "Dat is niet gelukt. Probeer het zo nog eens.",
    noteSignIn: "Log eerst in en schrijf dan je notitie.",
    noteYours: "Jouw notitie",
    noteVisitor: "Een bezoeker",
    homeShelfMeta: (n, country) => `${n} bomen \u00b7 ${country}`,
    citiesCrumb: "Steden",
    citiesTitle: "Alle steden op de kaart",
    citiesHeading: "Alle steden op de kaart",
    citiesLead: (c, t) => `${c} steden, ${t} bomen.`,
    citiesDescription: "Alle steden op de kaart, per land: de oude en bijzondere bomen van elke stad, geverifieerd, met hun verhaal en de precieze plek.",
    exploreTitle: "Kaart met monumentale bomen wereldwijd",
    exploreDescription: "De interactieve kaart van alle geverifieerde monumentale bomen op de site, elke pin een boom om voor te gaan staan.",
    exploreHeading: "De kaart met monumentale bomen",
    exploreHeadLead: "De {c} met monumentale bomen",
    exploreHeadWord: "kaart",
    mapPill: "Kaart",
    exploreNote: "Elke pin is een boom die de wandeling waard is. Zoek er een bij jou in de buurt, of op de plek waar je heen gaat.",
    homeTitle: "Ancient Trees: bijzondere oude bomen bij jou in de buurt",
    homeDescription: "Vind de bijzondere oude bomen om je heen, elk met zijn verhaal, zijn bronnen, de precieze plek en de route vanaf waar je staat.",
    homeHeroLead: "Bomen die de wandeling waard zijn,",
    homeHeroEm: "waar je ook bent.",
    homeSub: "Gemaakt voor wie graag buiten is. Vind bijzondere oude bomen in de buurt, loop er in \u00e9\u00e9n middag een paar langs, lees het verhaal achter elke boom en vink de bomen af die je bezoekt.",
    homeFindH: "De bomen bij jou in de buurt, nu.",
    homeFindBody: "Je ziet de bijzondere oude bomen die het dichtst bij je staan, met looptijd en de route naar de dichtstbijzijnde.",
    homeWalkH: "Een route langs de bomen die het waard zijn.",
    homeWalkBody: "De bijzonderste bomen, aan elkaar geregen tot \u00e9\u00e9n middagwandeling, elk met zijn verhaal en de maand waarin hij op zijn mooist is.",
    homeCollectH: "Vink de bomen af die je bezoekt.",
    homeCollectBody: "Vink elke boom af terwijl je ervoor staat en zie je collectie groeien in bomen, steden en soorten. Zeldzamere en oudere bomen tellen zwaarder.",
    homeDirectoryH: "Monumentale bomen overal",
    homeMission: "We brengen alle bijzondere bomen ter wereld in kaart, en we kunnen je hulp gebruiken. Ken je een mooie boom, of wil je een hele stad in kaart brengen,",
    homeMissionLink: "laat het ons weten",
    mapFilterGroup: "Kaart filteren",
    mapFilterFav: "Wil ik bezoeken",
    wantAdded: "Toegevoegd aan Wil ik bezoeken",
    wantRemoved: "Verwijderd uit Wil ik bezoeken",
    wantView: "Bekijken",
    wantUndo: "Ongedaan maken",
    mapFilterMine: "Verzameld",
    mapFilterSpecies: "Soort",
    speciesSearchPrompt: "Welke boom is het?",
    anySpecies: "Elke soort",
    speciesNoMatch: "Geen soort met die naam.",
    mapFilterFree: "Gratis",
    treeLabels: {
      "Youngest tree": "Jongste boom",
      "Urban curiosity": "Stadscuriositeit",
      "Continuously renewed": "Steeds vernieuwd",
      "Young regrowth": "Jonge opslag",
      "Deliberately planted, not inherited": "Bewust geplant, niet geërfd",
      "Young replacement": "Jonge vervanger",
      "Ensemble": "Ensemble",
      "Recent planting, ancient provenance": "Recent geplant, oude herkomst",
    },
    metaLead: (sp, age, where, size) => {
      const n = (v: number) => String(v).replace(".", ",");
      const m = size?.girth ? `met een stam van ${n(size.girth)} meter omtrek`
        : size?.height ? `van ${n(size.height)} meter hoog` : "";
      return sp && age ? `${sp} van ongeveer ${age} jaar in ${where}.`
        : sp && m ? `${sp} ${m} in ${where}.`
        : sp ? `${sp} in ${where}.`
        : age ? `Boom van ongeveer ${age} jaar in ${where}.`
        : m ? `Boom ${m} in ${where}.` : `Monumentale boom in ${where}.`;
    },
    distanceAway: (d) => `${d} verderop`,
    labelSpecies: "Soort",
    labelRegister: "In het officiële register",
    labelGirth: "Omtrek",
    labelHeight: "Hoogte",
    collectShort: "Verzamelen",
    treesIn: (p) => `Bomen in ${p}`,
    notesAll: (n) => `Alle ${n} notities`,
    labelAge: "Geschatte leeftijd",
    labelLocation: "Locatie",
    labelAccess: "Toegang",
    labelGettingThere: "Ernaartoe",
    factAge: "Leeftijd",
    factPin: "Locatie",
    factYearsOld: "Jaar oud",
    locApprox: "Locatie bij benadering.",
    ticketNeeded: "Je hebt een kaartje nodig om deze boom te zien",
    pinExact: "Exact",
    pinApproximate: "Bij benadering",
    discoverMore: "Meer ontdekken",
    sourcesHeading: "Bronnen",
    sourcesLine: "Onze verhalen zijn geschreven met AI, op basis van de bronnen hieronder en wat bezoekers ons vertellen.",
    howWeCheck: "Hoe we bomen kiezen en controleren",
    takeMeThere: "Breng me erheen",
    droppedPin: "Gemarkeerde plek",
    droppedAdd: "Hier een boom toevoegen",
    droppedDirections: "Route",
    showOnMap: "Op de kaart tonen",
    showPhoto: "Foto tonen",
    openFullMap: "De hele kaart openen",
    dirTitle: "Route openen in",
    noPhotoYet: "Nog geen foto",
    pinShowUs: "Laat ons zien waar hij staat",
    pinTitle: "Waar staat hij echt?",
    pinHelp: "Sleep de kaart tot de pin op de boom staat.",
    pinZoom: "Zoom zo ver in als je wilt. Je kunt versturen zodra je de pin hebt verplaatst.",
    pinMoved: (m) => `Dat is ${m} m van waar hij bij ons staat.`,
    pinSend: "De boom staat hier",
    pinSending: "Versturen",
    pinDone: "We controleren het en verplaatsen de pin.",
    pinFailed: "Dat is niet gelukt. Probeer het zo nog eens.",
    pinNeedsAccount: "Met een account kun je dit versturen en zien wat je correctie heeft veranderd.",
    cancel: "Annuleren",
    appleMaps: "Apple Maps",
    goBack: "Terug",
    chipOldest: "Oudste boom",
    googleMaps: "Google Maps",
    seenIt: "Deze boom verzamelen",
    worthItAsk: (n) => `Ja, ${n} was de moeite waard`,
    worthItDone: (n) => `Je vond ${n} de moeite waard. Tik om ongedaan te maken`,
    seenItDone: "Verzameld",
    collectTitle: (n) => `${n} verzamelen`,
    collectLead: "Maak een foto om hem aan je bomen toe te voegen.",
    collectPhoto: "Kies een foto",
    collectCamera: "Maak een foto",
    collectLibrary: "Kies uit je foto’s",
    collectNoPhoto: "Verzamelen zonder foto",
    collectedTitle: (n) => `Je hebt ${n} verzameld`,
    collectedOn: (d) => `Op ${d}.`,
    uncollect: "Verwijderen uit Verzameld",
    uncollected: "Verwijderd uit Verzameld",
    uncollectQ: (n) => `${n} verwijderen uit je verzamelde bomen?`,
    uncollectBody: "Je foto’s ervan blijven bewaard. Hij verdwijnt uit Mijn bomen tot je hem opnieuw verzamelt.",
    uncollectYes: "Verwijderen",
    keepIt: "Behouden",
    nearbyTrees: "Bomen in de buurt",
    somethingWrong: "Hier klopt iets niet",
    suggestAnother: "Nog een boom aandragen",
    share: "Delen",
    shareCopied: "Link gekopieerd",
    correctDetail: "Een detail op deze pagina corrigeren",
    worthVote: (n) => `Ja, ${n} was het waard`,
    worthReport: "Er klopt iets niet",
    worthWhatsWrong: "Wat klopt er niet?",
    worthDead: "Hij is dood of weg",
    worthDeadQ: "Wat trof je er aan? (optioneel)",
    worthDeadPh: "Een stronk, een omgevallen stam, helemaal niets, en wanneer je er was",
    worthWrongLoc: "Verkeerde locatie",
    worthWrongLocQ: "Waar staat hij echt? (optioneel)",
    worthWrongLocPh: "Een straathoek, een herkenningspunt, of plak een kaartpin",
    worthWhichTree: "Ik wist niet welke boom",
    worthWhichTreeQ: "Welke heb je bekeken? (optioneel)",
    worthWhichTreePh: "De dikkere stam, het dichtst bij het pad, bij het bankje",
    worthCouldNotReach: "Ik kon er niet bij",
    worthCouldNotReachQ: "Wat hield je tegen? (optioneel)",
    worthCouldNotReachPh: "Een hek op slot, een schutting, openingstijden, privéterrein",
    worthTwice: "Hij staat twee keer op de kaart",
    worthTwiceQ: "Welke andere boom is het? (optioneel)",
    worthTwicePh: "De naam, of waar de andere pin staat",
    worthSomethingElse: "Iets anders",
    worthMine: "Een foto hier is van mij",
    worthSomethingElseQ: "Zeg het in één zin.",
    worthSomethingElsePh: "Wat we fout hebben, of wat we missen",
    worthThanks: "Bedankt, we kijken ernaar.",
    worthThanksDetail: "Bedankt, daar hebben we wat aan.",
    worthDetailLabel: "Iets wat ons helpt het na te gaan? (optioneel)",
    worthSend: "Versturen",
    actions: "Acties",
    unknownAge: "leeftijd onbekend",
    approxLocationChip: "locatie bij benadering",
    noPhotoLicence: "We hebben nog geen foto van deze boom.",
    addPhotoBtn: "Foto toevoegen",
    addPhotoBtnQuiet: "Je eigen foto toevoegen",
    photoCanGoHere: "Heb je er zelf een gemaakt, dan kun je hem hier toevoegen.",
    addPhotoSignIn: "Log eerst in en kies dan je foto.",
    addPhotoSending: "Bezig met versturen...",
    addPhotoBadFile: "Die foto kon niet worden gelezen. Probeer een andere.",
    addPhotoThanks: "Bedankt. We bekijken elke foto voordat hij op een pagina komt, en je hoort wat ermee is gebeurd.",
    addPhotoFailed: "Dat is niet gelukt. Probeer het zo nog eens.",
    addPhotoWaiting: "Naar ons gestuurd",
    dayTripAway: "Een dagje uit",
    dayTripWhere: (place, km, dir) => `${place}, ${km} km ${({"north": "ten noorden", "north-east": "ten noordoosten", "east": "ten oosten", "south-east": "ten zuidoosten", "south": "ten zuiden", "south-west": "ten zuidwesten", "west": "ten westen", "north-west": "ten noordwesten"} as Record<string, string>)[dir] ?? dir}`,
    addPhotoOnPage: "Je foto staat op deze pagina",
    yourPhoto: "Jouw foto",
    yourPhotos: "Jouw foto's",
    photoMore: "Meer",
    ownPhotoTitle: "Heb je deze foto zelf gemaakt?",
    ownPhotoBody: "Het lijkt een schermafbeelding. We kunnen alleen foto's gebruiken die je zelf hebt gemaakt.",
    ownPhotoYes: "Ja, zelf gemaakt",
    ownPhotoNo: "Nee",
    photoDeleteTitle: "Deze foto verwijderen?",
    photoDeleteBody: "Hij verdwijnt uit je bomen. Staat hij al op de pagina van de boom, dan blijft hij daar.",
    photoDeleteBtn: "Foto verwijderen",
    photoDeleted: "Foto verwijderd",
    addPhotoSeeMine: "Bekijk hem bij Mijn bomen",
    addPhotoShare: "Deel je foto",
    sharePhotoText: (tree, city) => `Mijn foto van ${tree} in ${city} staat op Ancient Trees.`,
    shareAddedText: "Ik heb deze boom op de kaart gezet.",
    havePhotographed: "Heb je deze boom gefotografeerd?",
    havePhotographedLine: "Laat jouw foto de boom beter zien? Dan kunnen we hem in plaats van de foto hierboven zetten, of ernaast.",
    goNote: "De knop hierboven opent de route in je kaartenapp.",
    approxNote: "De pin wijst het gebied aan, niet de boom zelf, dus kijk hier even rond.",
    knowExactly: "Weet je precies waar hij staat?",
    couldUseHelp: "We kunnen je hulp gebruiken.",
    researchedRemotely: "Ken je deze boom, dan kun je ons laten weten wat er niet klopt of ontbreekt.",
    knowMoreThanUs: "Weet jij meer dan wij?",
    ifOlderTree: (c) => `Ken je een oudere boom in ${c}, of zie je hier een fout, laat het ons weten en we passen het aan.`,
    home: "Home",
    backToTrees: (n) => `\u2190 ${n === 1 ? "De boom" : `De ${n} bomen`}`,
    treesOnMap: (n) => `${n} ${n === 1 ? "boom" : "bomen"} op de kaart`,
    heading: (c) => `Monumentale bomen in ${c}`,
    readMore: "Lees meer",
    visitedOf: (n, city) => `bezocht in ${city}`,
    seeCollection: "Bekijk je hele collectie",
    mappingAll: "We brengen alle bijzondere bomen ter wereld in kaart.",
    missingOrWrong: (city) => `Ken je er een in ${city} die hier mist, of zie je een fout?`,
    tellUs: "Laat het ons weten",
    faqHeading: "Veelgestelde vragen",
    moreOnOldest: "Meer over de oudste boom",
    nearbyCities: "Oude bomen in steden in de buurt",
    allCities: "Alle steden op de kaart",
    oldestQuestion: (city) => `Wat is de oudste boom van ${city}?`,
    fullAnswer: "Het volledige antwoord, met kaart en route.",
    suggestTree: "Ken je een boom die in deze lijst thuishoort?",
    sendIt: "Stuur hem naar ons",
    walkRoutes: "Wandelroutes",
    inTheApp: "in de app",
    appPitchTreeTitle: "Verzamel de bomen die je bezoekt",
    appPitchTreeBody: "Met de app vink je deze af, vind je een wandeling langs nog een paar en zie je je collectie per stad groeien.",
    appPitchCityTitle: "Bezoek ze met de app",
    appPitchCityBody: "Met de app volg je een wandeling langs deze bomen, sla je de bomen op die je wilt zien en vink je elke boom af die je bezoekt.",
    appPitchCityBodyNoWalks: "Met de app sla je de bomen op die je wilt zien en vink je elke boom af die je bezoekt.",
    getTheApp: "Download de app",
    whereAmI: "Waar ben ik",
    cardMore: "Lees meer en route \u2192",
    cardSave: "Opslaan",
    cardSaved: "Opgeslagen",
    noteLike: "Geef deze notitie een hartje",
    noteLiked: "Je gaf deze notitie een hartje",
    photoLike: "Geef deze foto een hartje",
    photoLiked: "Je gaf deze foto een hartje",
    worthTheVisit: "De moeite waard",
    photoHeartsOne: "1 hartje",
    photoHeartsMany: "{n} hartjes",
    photoHeartsWho: "Bekijk wie een hartje gaf",
    activityIntro: "Hartjes op je foto's en nieuwe volgers",
    activityEmpty: "Nog niets. Als iemand een van je foto's een hartje geeft of je gaat volgen, zie je dat hier.",
    activityOne: "{a} gaf je foto van {t} een hartje.",
    activityTwo: "{a} en {b} gaven je foto van {t} een hartje.",
    activityMore: "{a} en {n} anderen gaven je foto van {t} een hartje.",
    activityNew: "Nieuw",
    activityEarlier: "Eerder",
    activityFollow: "{a} is je gaan volgen.",
    activityFollowBack: "Terugvolgen",
    activityFollowing: "Volgend",
    walkMoreTrees: (c) => `Loop langs meer bomen in ${c}`,
    whatElseStands: (c) => `Benieuwd wat er nog meer overeind staat in ${c}? Bekijk`,
    allTreesLink: (n, c) => `de ${n} monumentale bomen van ${c}`,
    orDiscover: "of ontdek",
    whichIsOldest: (c) => `welke de oudste boom van ${c} is`,
    moreTrees: "Meer bomen",
    oldestTreeCrumb: "De oudste boom",
    fullStory: "Het volledige verhaal van deze boom",
    cityHasMore: (c) => `${c} heeft meer bomen die de moeite waard zijn:`,
    sentenceEnd: ".",
    photoCredit: (credit) => `Foto: ${credit}`,
    ambassadorRole: (place) => `Ambassadeur van ${place}`,
    peopleSuggested: "Voorgesteld",
    peoplePhotographed: (n, place) => n === 1 ? `1 boom gefotografeerd in ${place}` : `${n} bomen gefotografeerd in ${place}`,
    peoplePhotographedAny: (n) => n === 1 ? `1 boom gefotografeerd` : `${n} bomen gefotografeerd`,
    ageYears: (n) => `${n} jaar`,
    seenChip: "Verzameld",
    seasonChip: { bloom: "In bloei", autumn: "Herfstkleur", fruit: "Vruchten", leaves: "Vers blad", catkins: "Katjes", winter: "Wintersilhouet", peak: "Nu op z'n mooist" },
    ambassadorBecomeThe: (place) => `Word de ambassadeur van ${place}`,
    ambassadorBecomeA: (place) => `Word ambassadeur van ${place}`,
    ambassadorOf: (place) => `Ambassadeur van ${place}`,
    ambassadorBecomeOneToo: "Word ook ambassadeur",
    ambassadorApplied: "Aanvraag verstuurd.",
    ambassadorAskTitle: (place) => `Ambassadeur worden van ${place}?`,
    ambassadorJoinTitle: (place) => `Ambassadeur worden van ${place}?`,
    ambassadorsLabel: "Ambassadeurs",
    ambassadorAskBody: "Een ambassadeur helpt ons zorgen dat de bomen van deze plek kloppen.",
    ambassadorAskPoints: ["Foto's van de bomen toevoegen", "De feiten nakijken en laten weten welke bomen ontbreken", "Meehelpen aan wandelingen langs de bomen"],
    ambassadorAskSend: "Aanmelden",
    ambassadorNotNow: "Nu niet",
    ambassadorSentTitle: "Aanvraag verstuurd",
    ambassadorSentBody: "We mailen je binnenkort met een paar vragen over de lijst.",
    ambassadorWriteTo: (email) => `We mailen je op ${email}.`,
    ambassadorDone: "Klaar",
    plusRowTitle: "Ancient Trees Plus",
    plusRow: "Help mee aan Ancient Trees Plus",
    highlights: "Hoogtepunten",
    allTrees: (n) => (n === 1 ? "1 boom" : `Alle ${n} bomen`),
    treesInView: (n) => (n === 1 ? "1 boom" : `${n} bomen`),
    zoomForMore: "Zoom in om de rest te zien",
    readInApp: "Lees zijn verhaal in de app",
    plusAskBody: "We werken aan Plus om van Ancient Trees een duurzaam platform te maken. Wat zou je willen dat het kan, wat het nu nog niet kan?",
    plusIdeaPh: "Ik zou graag…",
    plusNext: "Volgende",
    plusSkip: "Overslaan",
    plusChoiceTitle: "Wat zou je het liefst willen?",
    plusPickTwo: "Kies er maximaal twee.",
    plusOptions: { walks: "Aanbevolen bomenwandelingen voor een stedentrip", offline: "Offline kaarten downloaden", season: "Seizoensmeldingen als bomen op hun mooist zijn", log: "Een rijker logboek van elke boom die je verzamelde" },
    plusOther: "Iets anders",
    plusOtherPh: "Wat zou je willen?",
    plusSend: "Versturen",
    plusThanksTitle: "Bedankt",
    plusThanksBody: "Zullen we het je laten weten als het er is?",
    plusTellMe: "Laat het me weten",
    plusNoThanks: "Nee, bedankt",
    plusOnListTitle: "Je staat op de lijst",
    plusDone: "Klaar",
    photoOpen: "Foto openen",
    photoPrev: "Vorige foto",
    photoNext: "Volgende foto",
    photoNumber: (n, total) => `Foto ${n} van ${total}`,
    appStoreBadge: "Download Ancient Trees in de App Store",
    openInApp: "Openen in de app",
    androidTitle: "We werken aan de Android-app",
    androidNote: "Er is nog geen Android-app. Laat je e-mailadres achter en we schrijven je op de dag dat hij er is.",
    emailLabel: "E-mailadres",
    notifyMe: "Laat het me weten",
    waitlistSent: "Je staat op de lijst. We laten het je weten zodra de app op Android staat.",
    scanToOpen: "Scan dit met je telefoon om hem daar te openen.",
    photoClose: "Sluiten",
    photoFull: "Bekijk hem op volledige grootte",
    etEdit: "Boom bewerken",
    etSuggest: "Wijziging voorstellen",
    etMore: "Meer",
    etSave: "Opslaan",
    etSend: "Versturen",
    etPhotos: "Foto's",
    etAdd: "Toevoegen",
    etWhere: "Waar hij staat",
    etYourPin: "Jouw pin",
    etMovePin: "Pin verplaatsen",
    etPinHint: "Sleep de kaart tot de pin op de boom staat.",
    etPinDone: "Klaar",
    etAbout: "Over de boom",
    etName: "Naam",
    etNamePh: "Hoe noem je hem?",
    etSpecies: "Soort",
    etSpeciesPh: "Weet ik nog niet",
    etAge: "Leeftijd, ongeveer",
    etAgePh: "Hoe oud is hij?",
    etGirth: "Omtrek op borsthoogte",
    etGirthPh: "In meters. Eén knuffel is ongeveer 1,5 m.",
    etHeightPh: "In meters, ongeveer",
    factsHint: "Vul in of verbeter wat je weet. We kijken het na voordat het op de pagina komt.",
    etDescription: "Beschrijving",
    etNote: "Wat maakt hem bijzonder",
    etNotePh: "Een verhaal, wat je zag, waarom hij de wandeling waard is",
    etNoteHint: "Je woorden staan op de pagina van de boom met je profielnaam.",
    etRemove: "Deze boom verwijderen",
    etRemoveBody: "Je foto gaat mee. Wat je ons al stuurde, blijft bij ons.",
    etRemoveYes: "Verwijderen",
    etKeepIt: "Behouden",
    etDiscardTitle: "Je wijzigingen weggooien?",
    etDiscard: "Weggooien",
    etKeepEditing: "Verder bewerken",
    etTakenIn: "Gemaakt in",
    etDeletePhoto: "Foto verwijderen",
    etPhotoDeleteBody: "Hij verdwijnt uit je bomen. Staat hij al op de pagina van de boom, dan blijft hij daar.",
    etPendingOwn: "Je wijzigingen wachten op goedkeuring",
    etPendingOwnSub: "Ze komen op de pagina van de boom zodra ze zijn goedgekeurd.",
    etPendingSuggest: "Je voorstel wacht op goedkeuring",
    etPendingSuggestSub: "Het komt op de pagina van de boom zodra het is goedgekeurd.",
    etThanks: "Bedankt, we kijken ernaar.",
    etFailed: "Dat lukte niet. Probeer het zo nog eens.",
    etRemoveTitle: (n) => `${n} uit je bomen verwijderen?`,
  },
  de: {
    homeVerbFind: "Finden",
    homeVerbWalk: "Gehen",
    homeVerbCollect: "Sammeln",
    homeNearestChip: "Am nächsten bei dir",
    homeMinWalk: (n) => `${n} Min zu Fuß`,
    homeWalkChip: "Nachmittagsspaziergang",
    homeTreesCount: (n) => `${n} Bäume`,
    homeAboutTime: "etwa 1 Std 10 Min",
    homePhoneTitle: "Deine Bäume",
    homeStatTrees: "Bäume",
    homeStatCities: "Städte",
    homeStatOldest: "Jahre alt",
    homeCollectedSpecies: "Gesammelte Arten",
    homeDirTopCities: "Top-Städte",
    homeDirCollections: "Sammlungen",
    homeDirOldest: "Älteste Bäume",
    homeDirTopSpecies: "Top-Arten",
    homeAllCities: (n) => `Alle ${n} Städte`,
    homeAllCollections: "Alle Sammlungen",
    homeOldestOfAll: "Die ältesten von allen",
    homeAllSpecies: (n) => `Alle ${n} Arten`,
    homeFavH: "Unsere liebsten Baumstädte",
    homeVisitorsH: "Neu von Besuchern",
    homeOldestShelfH: "Die ältesten Bäume auf unserer Karte",
    homeCountriesH: "Länder",
    homeAllCountries: "Alle Länder",
    homeSpeciesH: "Arten",
    homeParksH: "Parks",
    homeAllParks: "Alle Parks",
    seeAll: "Alle ansehen",
    visitorsIntro: "Fotos, die Menschen an den Bäumen gemacht haben, neueste zuerst.",
    visitorsEnd: "Du hast bisher alle Fotos gesehen.",
    visitorsJustShared: "gerade geteilt",
    visitorsLoading: "Weitere Fotos werden geladen",
    feedNav: "Feed",
    feedIntro: "Bäume, die Menschen hinzugefügt haben, und Fotos, die sie gemacht haben.",
    feedEveryone: "Alle",
    feedFollowingChip: "Gefolgt",
    feedNear: "In der Nähe",
    feedShowGrid: "Als Raster anzeigen",
    feedShowOne: "Einzeln anzeigen",
    feedAddedTree: "hat einen neuen Baum hinzugefügt",
    feedPhotographed: "hat einen Baum fotografiert",
    feedFirstFind: "Erstfund",
    feedPeopleH: "Leute, die du vielleicht kennst",
    feedFindPeople: "Personen finden",
    feedFollow: "Folgen",
    feedJoinH: "Folge Menschen, die Bäume finden",
    feedSignIn: "Anmelden",
    feedTreesOne: "1 Baum fotografiert",
    feedTreesMany: "{n} Bäume fotografiert",
    feedNotNow: "Nicht jetzt",
    feedEmptyAll: "Noch nichts Neues.",
    feedEmptyFollowing: "Niemand, dem du folgst, hat bisher etwas hinzugefügt.",
    feedEmptyNoOne: "Folge anderen, um hier die Bäume zu sehen, die sie hinzufügen.",
    feedEmptyNear: "Noch nichts Neues im Umkreis von 100 km.",
    feedLocationOff: "Schalte deinen Standort ein, um Bäume im Umkreis von 100 km zu sehen.",
    feedEnd: "Du hast vorerst alles gesehen.",
    feedLoadFailed: "Der Feed konnte nicht geladen werden. Versuch es gleich noch einmal.",
    gettingThere: "Anfahrt",
    readLess: "Weniger lesen",
    noPhotoAsk: "Schon hier gewesen? Dein Foto wäre das erste auf dieser Seite.",
    notesHeading: "Von Leuten, die hier waren",
    notesNone: "Noch niemand hat über diesen Baum geschrieben.",
    noteTranslate: "Übersetzen",
    notesBorrowed: "Ganz in der Nähe, bei {tree}, hat ein Besucher dies hinterlassen:",
    notesEmptyTitle: "Noch keine Notizen",
    emptyPlaceTitle: "In {place} ist noch kein Baum auf der Karte",
    emptyHereTitle: "Hier ist noch kein Baum auf der Karte",
    emptyPlaceAsk: "Kennst du hier einen alten Baum? Füge den ersten hinzu.",
    addTree: "Baum hinzufügen",
    knowCloserTree: "Kennst du einen besonderen Baum in deiner Nähe?",
    placeOnMap: "auf der Karte anzeigen",
    nearestTree: "Nächster Baum",
    kmFrom: "{km} km von {place}",
    searchNoMatch: "Keine Treffer für „{q}“. Prüf die Schreibweise oder versuch einen Ort in der Nähe.",
    searchRecent: "Zuletzt gesucht",
    searchClearAll: "Alle löschen",
    searchPeople: "Personen",
    searchClear: "Suche löschen",
    searchPlaces: "Orte",
    searchTrees: "Bäume",
    searchNearYou: "In der Nähe",
    searchNearMe: "Bäume in meiner Nähe",
    searchNearMeSub: "Karte an deinem Standort öffnen",
    searchStart: "Hier anfangen",
    searchOneTree: "{n} Baum",
    searchNTrees: "{n} Bäume",
    searchNCities: "{n} Städte",
    searchNPlaces: "{n} Orte",
    searchNMapped: "{n} auf der Karte",
    searchRemoveRecent: "{name} aus dem Verlauf entfernen",
    notesEmptyAsk: "Warst du am Baum? Hinterlass eine Notiz für den nächsten Besucher.",
    noteWrite: "Notiz schreiben",
    noteEditMine: "Deine Notiz bearbeiten",
    photoAddTitle: "Dein Foto hier",
    photoAddAsk: "Diesen Baum gesehen? Zeig dem nächsten Besucher, wie er aussieht.",
    seasonsHeading: "Jahreszeiten",
    seasonsTally: (n) => `${n} von 4`,
    seasonNames: { spring: "Frühling", summer: "Sommer", autumn: "Herbst", winter: "Winter" },
    seasonNow: "Jetzt",
    seasonsAll: "In allen vier Jahreszeiten fotografiert",
    seasonAddAria: (s) => `Ein Foto aus dem ${s} hinzufügen`,
    noteAsk: "Hinterlass eine Notiz für den nächsten Besucher",
    noteSheetTitle: "Eine Notiz für den nächsten Besucher",
    notePlaceholder: "Was sollten andere wissen? Wo man am besten steht, wann man kommt, was dir aufgefallen ist.",
    noteExamples: "Zum Beispiel: „Am schönsten von der Nordseite gegen vier, wenn die Sonne durchkommt.“ Oder: „Auf diesem Platz stand bis 1755 eine Kirche.“",
    noteShownAs: (name) => `Erscheint als ${name}.`,
    noteShownAnon: "Erscheint als „Ein Besucher“.",
    noteAdd: "Notiz hinzufügen",
    noteSave: "Notiz speichern",
    noteDelete: "Notiz löschen",
    noteSaving: "Wird gespeichert…",
    noteFailed: "Das hat nicht geklappt. Versuch es gleich noch einmal.",
    noteSignIn: "Melde dich zuerst an und schreib dann deine Notiz.",
    noteYours: "Deine Notiz",
    noteVisitor: "Ein Besucher",
    homeShelfMeta: (n, country) => `${n} Bäume \u00b7 ${country}`,
    citiesCrumb: "Städte",
    citiesTitle: "Alle Städte auf der Karte",
    citiesHeading: "Alle Städte auf der Karte",
    citiesLead: (c, t) => `${c} Städte, ${t} Bäume.`,
    citiesDescription: "Alle Städte auf der Karte, nach Land: die alten und bemerkenswerten Bäume jeder Stadt, geprüft, mit ihrer Geschichte und dem genauen Standort.",
    exploreTitle: "Karte alter Bäume weltweit",
    exploreDescription: "Die interaktive Karte aller geprüften alten Bäume auf dieser Seite, jede Markierung ein Baum, vor dem es sich zu stehen lohnt.",
    exploreHeading: "Die Karte der alten Bäume",
    exploreHeadLead: "Die {c} der alten Bäume",
    exploreHeadWord: "Karte",
    mapPill: "Karte",
    exploreNote: "Jede Markierung ist ein Baum, der den Weg lohnt. Finde einen in deiner Nähe oder dort, wo du hinfährst.",
    homeTitle: "Ancient Trees: bemerkenswerte alte Bäume in deiner Nähe",
    homeDescription: "Finde die bemerkenswerten alten Bäume um dich herum, jeden mit seiner Geschichte, seinen Quellen, seinem genauen Standort und der Route von dir aus.",
    homeHeroLead: "Bäume, die den Weg lohnen,",
    homeHeroEm: "wo immer du bist.",
    homeSub: "Für alle, die gern draußen sind. Finde bemerkenswerte alte Bäume in der Nähe, geh an einem Nachmittag an ein paar davon vorbei, lies die Geschichte hinter jedem und hak die ab, die du besuchst.",
    homeFindH: "Die Bäume in deiner Nähe, gerade jetzt.",
    homeFindBody: "Du siehst die bemerkenswerten alten Bäume, die deinem Standort am nächsten stehen, mit Gehzeit und Route zum nächstgelegenen.",
    homeWalkH: "Eine Route vorbei an den sehenswertesten.",
    homeWalkBody: "Die bemerkenswertesten B\u00e4ume, zu einem Nachmittagsspaziergang verbunden, jeder mit seiner Geschichte und dem Monat, in dem er am sch\u00f6nsten ist.",
    homeCollectH: "Hak die Bäume ab, die du besuchst.",
    homeCollectBody: "Hak jeden Baum vor Ort ab und sieh zu, wie deine Sammlung an Bäumen, Städten und Arten wächst. Seltenere und ältere Bäume zählen mehr.",
    homeDirectoryH: "Alte Bäume überall",
    homeMission: "Wir kartieren alle bemerkenswerten Bäume der Welt, und wir können deine Hilfe gebrauchen. Wenn du einen guten Baum kennst oder eine ganze Stadt kartieren willst,",
    homeMissionLink: "sag es uns",
    mapFilterGroup: "Karte filtern",
    mapFilterFav: "Möchte ich hin",
    wantAdded: "Zu „Möchte ich hin“ hinzugefügt",
    wantRemoved: "Aus „Möchte ich hin“ entfernt",
    wantView: "Ansehen",
    wantUndo: "Rückgängig",
    mapFilterMine: "Gesammelt",
    mapFilterSpecies: "Art",
    speciesSearchPrompt: "Welcher Baum?",
    anySpecies: "Alle Arten",
    speciesNoMatch: "Keine Art mit diesem Namen.",
    mapFilterFree: "Freier Eintritt",
    treeLabels: {
      "Youngest tree": "Jüngster Baum",
      "Urban curiosity": "Stadtkuriosität",
      "Continuously renewed": "Fortlaufend erneuert",
      "Young regrowth": "Junger Stockausschlag",
      "Deliberately planted, not inherited": "Bewusst gepflanzt, nicht geerbt",
      "Young replacement": "Junger Ersatz",
      "Ensemble": "Ensemble",
      "Recent planting, ancient provenance": "Junge Pflanzung, alte Herkunft",
    },
    metaLead: (sp, age, where, size) => {
      const n = (v: number) => String(v).replace(".", ",");
      const m = size?.girth ? `mit ${n(size.girth)} m Stammumfang`
        : size?.height ? `von ${n(size.height)} m Höhe` : "";
      return sp && age ? `${sp}, rund ${age} Jahre alt, in ${where}.`
        : sp && m ? `${sp} ${m} in ${where}.`
        : sp ? `${sp} in ${where}.`
        : age ? `Baum, rund ${age} Jahre alt, in ${where}.`
        : m ? `Baum ${m} in ${where}.` : `Bemerkenswerter Baum in ${where}.`;
    },
    distanceAway: (d) => `${d} entfernt`,
    labelSpecies: "Art",
    labelRegister: "Im amtlichen Register",
    labelGirth: "Umfang",
    labelHeight: "Höhe",
    collectShort: "Sammeln",
    treesIn: (p) => `Bäume in ${p}`,
    notesAll: (n) => `Alle ${n} Notizen`,
    labelAge: "Geschätztes Alter",
    labelLocation: "Standort",
    labelAccess: "Zugang",
    labelGettingThere: "Anfahrt",
    factAge: "Alter",
    factPin: "Standort",
    factYearsOld: "Jahre alt",
    locApprox: "Ungefährer Standort.",
    ticketNeeded: "Für diesen Baum brauchst du ein Ticket",
    pinExact: "Genau",
    pinApproximate: "Ungefähr",
    discoverMore: "Mehr entdecken",
    sourcesHeading: "Quellen",
    sourcesLine: "Unsere Geschichten werden mit KI geschrieben, auf Grundlage der Quellen unten und der Hinweise unserer Besucher.",
    howWeCheck: "Wie wir Bäume auswählen und prüfen",
    takeMeThere: "Route planen",
    droppedPin: "Markierter Ort",
    droppedAdd: "Hier einen Baum hinzufügen",
    droppedDirections: "Route",
    showOnMap: "Auf der Karte anzeigen",
    showPhoto: "Foto anzeigen",
    openFullMap: "Ganze Karte öffnen",
    dirTitle: "Route öffnen in",
    noPhotoYet: "Noch kein Foto",
    pinShowUs: "Zeig uns, wo er steht",
    pinTitle: "Wo steht er wirklich?",
    pinHelp: "Verschieb die Karte, bis die Markierung auf dem Baum sitzt.",
    pinZoom: "Zoom so weit hinein, wie du willst. Senden kannst du, sobald du die Markierung verschoben hast.",
    pinMoved: (m) => `Das ist ${m} m von unserer Markierung entfernt.`,
    pinSend: "Der Baum steht hier",
    pinSending: "Wird gesendet",
    pinDone: "Wir prüfen es und verschieben die Markierung.",
    pinFailed: "Das hat nicht geklappt. Versuch es gleich noch einmal.",
    pinNeedsAccount: "Mit einem Konto kannst du das senden und sehen, was deine Korrektur verändert hat.",
    cancel: "Abbrechen",
    appleMaps: "Apple Maps",
    goBack: "Zurück",
    chipOldest: "Ältester Baum",
    googleMaps: "Google Maps",
    seenIt: "Diesen Baum sammeln",
    worthItAsk: (n) => `Ja, ${n} war den Besuch wert`,
    worthItDone: (n) => `Du findest ${n} den Besuch wert. Zum Zurücknehmen tippen`,
    seenItDone: "Gesammelt",
    collectTitle: (n) => `${n} sammeln`,
    collectLead: "Mach ein Foto, um ihn zu deinen Bäumen hinzuzufügen.",
    collectPhoto: "Foto auswählen",
    collectCamera: "Foto aufnehmen",
    collectLibrary: "Aus deinen Fotos wählen",
    collectNoPhoto: "Ohne Foto sammeln",
    collectedTitle: (n) => `Du hast ${n} gesammelt`,
    collectedOn: (d) => `Am ${d}.`,
    uncollect: "Aus Gesammelt entfernen",
    uncollected: "Aus Gesammelt entfernt",
    uncollectQ: (n) => `${n} aus deinen gesammelten Bäumen entfernen?`,
    uncollectBody: "Deine Fotos davon bleiben erhalten. Er verschwindet aus „Meine Bäume“, bis du ihn wieder sammelst.",
    uncollectYes: "Entfernen",
    keepIt: "Behalten",
    nearbyTrees: "Bäume in der Nähe",
    somethingWrong: "Hier stimmt etwas nicht",
    suggestAnother: "Noch einen Baum vorschlagen",
    share: "Teilen",
    shareCopied: "Link kopiert",
    correctDetail: "Ein Detail auf dieser Seite korrigieren",
    worthVote: (n) => `Ja, ${n} war den Besuch wert`,
    worthReport: "Hier stimmt etwas nicht",
    worthWhatsWrong: "Was stimmt nicht?",
    worthDead: "Er ist tot oder weg",
    worthDeadQ: "Was hast du dort vorgefunden? (optional)",
    worthDeadPh: "Einen Stumpf, einen umgestürzten Stamm, gar nichts, und wann du da warst",
    worthWrongLoc: "Falscher Standort",
    worthWrongLocQ: "Wo steht er wirklich? (optional)",
    worthWrongLocPh: "Eine Straßenecke, ein Wahrzeichen oder eine Kartenmarkierung",
    worthWhichTree: "Unklar, welcher Baum",
    worthWhichTreeQ: "Welchen hast du dir angesehen? (optional)",
    worthWhichTreePh: "Den dickeren Stamm, den am Weg, den neben der Bank",
    worthCouldNotReach: "Nicht hingekommen",
    worthCouldNotReachQ: "Was hat dich aufgehalten? (optional)",
    worthCouldNotReachPh: "Ein verschlossenes Tor, ein Zaun, Öffnungszeiten, Privatgelände",
    worthTwice: "Er ist doppelt auf der Karte",
    worthTwiceQ: "Welcher andere Baum ist das? (optional)",
    worthTwicePh: "Sein Name, oder wo die andere Markierung ist",
    worthSomethingElse: "Etwas anderes",
    worthMine: "Ein Foto hier ist von mir",
    worthSomethingElseQ: "Sag es uns in einem Satz.",
    worthSomethingElsePh: "Was bei uns falsch ist oder was uns fehlt",
    worthThanks: "Danke, wir sehen es uns an.",
    worthThanksDetail: "Danke, das hilft.",
    worthDetailLabel: "Etwas, das uns beim Prüfen hilft? (optional)",
    worthSend: "Senden",
    actions: "Aktionen",
    unknownAge: "Alter unbekannt",
    approxLocationChip: "Standort ungefähr",
    noPhotoLicence: "Wir haben noch kein Foto von diesem Baum.",
    addPhotoBtn: "Foto hinzufügen",
    addPhotoBtnQuiet: "Eigenes Foto hinzufügen",
    photoCanGoHere: "Wenn du selbst eines aufgenommen hast, kannst du es hier hinzuf\u00fcgen.",
    addPhotoSignIn: "Melde dich zuerst an und wähle dann dein Foto.",
    addPhotoSending: "Wird gesendet…",
    addPhotoBadFile: "Dieses Bild konnte nicht gelesen werden. Versuch ein anderes.",
    addPhotoThanks: "Danke. Wir sehen uns jedes Foto an, bevor es auf einer Seite erscheint, und du erfährst, was aus deinem geworden ist.",
    addPhotoFailed: "Das hat nicht geklappt. Versuch es gleich noch einmal.",
    addPhotoWaiting: "An uns gesendet",
    dayTripAway: "Ein Tagesausflug",
    dayTripWhere: (place, km, dir) => `${place}, ${km} km ${({"north": "nördlich", "north-east": "nordöstlich", "east": "östlich", "south-east": "südöstlich", "south": "südlich", "south-west": "südwestlich", "west": "westlich", "north-west": "nordwestlich"} as Record<string, string>)[dir] ?? dir}`,
    addPhotoOnPage: "Dein Foto ist auf dieser Seite",
    yourPhoto: "Dein Foto",
    yourPhotos: "Deine Fotos",
    photoMore: "Mehr",
    ownPhotoTitle: "Hast du dieses Foto selbst gemacht?",
    ownPhotoBody: "Es sieht wie ein Screenshot aus. Wir können nur Fotos verwenden, die du selbst gemacht hast.",
    ownPhotoYes: "Ja, selbst gemacht",
    ownPhotoNo: "Nein",
    photoDeleteTitle: "Dieses Foto löschen?",
    photoDeleteBody: "Es verschwindet aus deinen Bäumen. Steht es schon auf der Seite des Baums, bleibt es dort.",
    photoDeleteBtn: "Foto löschen",
    photoDeleted: "Foto gelöscht",
    addPhotoSeeMine: "In „Meine Bäume“ ansehen",
    addPhotoShare: "Dein Foto teilen",
    sharePhotoText: (tree, city) => `Mein Foto von ${tree} in ${city} ist auf Ancient Trees.`,
    shareAddedText: "Ich habe diesen Baum auf die Karte gebracht.",
    havePhotographed: "Hast du diesen Baum fotografiert?",
    havePhotographedLine: "Wenn deins den Baum besser zeigt, können wir es statt des Fotos oben oder daneben zeigen.",
    goNote: "Der Button oben öffnet die Route in deiner Karten-App.",
    approxNote: "Die Markierung zeigt den Bereich, nicht den Baum selbst. Schau dich hier also um.",
    knowExactly: "Weißt du genau, wo er steht?",
    couldUseHelp: "Wir können deine Hilfe gebrauchen.",
    researchedRemotely: "Wenn du diesen Baum kennst, kannst du uns sagen, was falsch ist oder fehlt.",
    knowMoreThanUs: "Weißt du mehr als wir?",
    ifOlderTree: (c) => `Wenn du in ${c} einen älteren Baum kennst oder hier einen Fehler siehst, sag es uns, dann korrigieren wir es.`,
    home: "Start",
    backToTrees: (n) => `\u2190 ${n === 1 ? "Der Baum" : `Die ${n} B\u00e4ume`}`,
    treesOnMap: (n) => `${n} ${n === 1 ? "Baum" : "B\u00e4ume"} auf der Karte`,
    heading: (c) => `Alte B\u00e4ume in ${c}`,
    readMore: "Mehr lesen",
    visitedOf: (n, city) => `in ${city} besucht`,
    seeCollection: "Deine ganze Sammlung ansehen",
    mappingAll: "Wir kartieren alle bemerkenswerten B\u00e4ume der Welt.",
    missingOrWrong: (city) => `Kennst du einen in ${city}, der hier fehlt, oder siehst du einen Fehler?`,
    tellUs: "Sag es uns",
    faqHeading: "H\u00e4ufige Fragen",
    moreOnOldest: "Mehr zum \u00e4ltesten Baum",
    nearbyCities: "Alte Bäume in Städten in der Nähe",
    allCities: "Alle Städte auf der Karte",
    oldestQuestion: (city) => `Welcher ist der \u00e4lteste Baum in ${city}?`,
    fullAnswer: "Die vollst\u00e4ndige Antwort, mit Karte und Anfahrt.",
    suggestTree: "Kennst du einen Baum, der auf diese Liste gehört?",
    sendIt: "Schick ihn uns",
    walkRoutes: "Routen zu Fuß",
    inTheApp: "in der App",
    appPitchTreeTitle: "Sammle die Bäume, die du besuchst",
    appPitchTreeBody: "Mit der App hakst du diesen ab, findest einen Spaziergang an ein paar weiteren vorbei und siehst deine Sammlung Stadt für Stadt wachsen.",
    appPitchCityTitle: "Besuch sie mit der App",
    appPitchCityBody: "Mit der App folgst du einem Spaziergang an diesen Bäumen vorbei, speicherst die, die du sehen willst, und hakst jeden ab, den du besuchst.",
    appPitchCityBodyNoWalks: "Mit der App speicherst du die Bäume, die du sehen willst, und hakst jeden ab, den du besuchst.",
    getTheApp: "App laden",
    whereAmI: "Wo bin ich",
    cardMore: "Mehr lesen und Anfahrt \u2192",
    cardSave: "Speichern",
    cardSaved: "Gespeichert",
    noteLike: "Dieser Notiz ein Herz geben",
    noteLiked: "Du hast dieser Notiz ein Herz gegeben",
    photoLike: "Diesem Foto ein Herz geben",
    photoLiked: "Du hast diesem Foto ein Herz gegeben",
    worthTheVisit: "Den Besuch wert",
    photoHeartsOne: "1 Herz",
    photoHeartsMany: "{n} Herzen",
    photoHeartsWho: "Sieh dir an, wer ein Herz gegeben hat",
    activityIntro: "Herzen für deine Fotos und neue Follower",
    activityEmpty: "Noch nichts. Wenn jemand einem deiner Fotos ein Herz gibt oder dir folgt, siehst du es hier.",
    activityOne: "{a} hat deinem Foto von {t} ein Herz gegeben.",
    activityTwo: "{a} und {b} haben deinem Foto von {t} ein Herz gegeben.",
    activityMore: "{a} und {n} weitere haben deinem Foto von {t} ein Herz gegeben.",
    activityNew: "Neu",
    activityEarlier: "Früher",
    activityFollow: "{a} folgt dir jetzt.",
    activityFollowBack: "Zurückfolgen",
    activityFollowing: "Gefolgt",
    walkMoreTrees: (c) => `Mehr B\u00e4ume in ${c} ablaufen`,
    whatElseStands: (c) => `Weißt du, was in ${c} sonst noch steht? Entdecke`,
    allTreesLink: (n, c) => `die ${n} alten B\u00e4ume von ${c}`,
    orDiscover: "oder finde heraus,",
    whichIsOldest: (c) => `welcher der \u00e4lteste Baum in ${c} ist`,
    moreTrees: "Mehr B\u00e4ume",
    oldestTreeCrumb: "Der \u00e4lteste Baum",
    fullStory: "Die ganze Geschichte dieses Baumes",
    cityHasMore: (c) => `${c} hat weitere B\u00e4ume, die den Weg lohnen:`,
    sentenceEnd: ".",
    photoCredit: (credit) => `Foto: ${credit}`,
    ambassadorRole: (place) => `Betreut die Liste für ${place}`,
    peopleSuggested: "Vorschläge",
    peoplePhotographed: (n, place) => n === 1 ? `1 Baum in ${place} fotografiert` : `${n} Bäume in ${place} fotografiert`,
    peoplePhotographedAny: (n) => n === 1 ? `1 Baum fotografiert` : `${n} Bäume fotografiert`,
    ageYears: (n) => `${n} Jahre`,
    seenChip: "Gesammelt",
    seasonChip: { bloom: "In Blüte", autumn: "Herbstfärbung", fruit: "Früchte", leaves: "Frisches Laub", catkins: "Kätzchen", winter: "Wintersilhouette", peak: "Jetzt am schönsten" },
    ambassadorBecomeThe: (place) => `Werde Botschafter für ${place}`,
    ambassadorBecomeA: (place) => `Werde auch Botschafter für ${place}`,
    ambassadorOf: (place) => `Botschafter für ${place}`,
    ambassadorBecomeOneToo: "Werde auch Botschafter",
    ambassadorApplied: "Anfrage gesendet.",
    ambassadorAskTitle: (place) => `Die Liste für ${place} betreuen?`,
    ambassadorJoinTitle: (place) => `Die Liste für ${place} betreuen?`,
    ambassadorsLabel: "Botschafter",
    ambassadorAskBody: "Ein Botschafter hilft uns, die B\u00e4ume dieses Ortes richtig darzustellen.",
    ambassadorAskPoints: ["Füge Fotos der Bäume hinzu", "Prüfe die Angaben und sag uns, welche Bäume fehlen", "Hilf mit, Spaziergänge zu den Bäumen zusammenzustellen"],
    ambassadorAskSend: "Bewerben",
    ambassadorNotNow: "Nicht jetzt",
    ambassadorSentTitle: "Anfrage gesendet",
    ambassadorSentBody: "Wir schreiben dir bald mit ein paar Fragen zur Liste.",
    ambassadorWriteTo: (email) => `Wir schreiben dir an ${email}.`,
    ambassadorDone: "Fertig",
    plusRowTitle: "Ancient Trees Plus",
    plusRow: "Hilf mit, Ancient Trees Plus zu gestalten",
    highlights: "Highlights",
    allTrees: (n) => (n === 1 ? "1 Baum" : `Alle ${n} Bäume`),
    treesInView: (n) => (n === 1 ? "1 Baum" : `${n} Bäume`),
    zoomForMore: "Zoom hinein, um die übrigen zu sehen",
    readInApp: "Lies seine Geschichte in der App",
    plusAskBody: "Wir arbeiten an Plus, damit Ancient Trees eine nachhaltige Plattform wird. Was soll Ancient Trees können, was es noch nicht kann?",
    plusIdeaPh: "Ich würde gern…",
    plusNext: "Weiter",
    plusSkip: "Überspringen",
    plusChoiceTitle: "Was hättest du am liebsten?",
    plusPickTwo: "Wähle bis zu zwei.",
    plusOptions: { walks: "Empfohlene Baumspaziergänge für eine Städtereise", offline: "Offline-Karten herunterladen", season: "Saisonhinweise, wenn Bäume am schönsten sind", log: "Ein ausführlicheres Logbuch aller Bäume, die du gesammelt hast" },
    plusOther: "Etwas anderes",
    plusOtherPh: "Was hättest du gern?",
    plusSend: "Senden",
    plusThanksTitle: "Danke",
    plusThanksBody: "Sollen wir dir Bescheid sagen, wenn es so weit ist?",
    plusTellMe: "Sag mir Bescheid",
    plusNoThanks: "Nein, danke",
    plusOnListTitle: "Du stehst auf der Liste",
    plusDone: "Fertig",
    photoOpen: "Foto öffnen",
    photoPrev: "Vorheriges Foto",
    photoNext: "Nächstes Foto",
    photoNumber: (n, total) => `Foto ${n} von ${total}`,
    appStoreBadge: "Ancient Trees im App Store laden",
    openInApp: "In der App öffnen",
    androidTitle: "Wir arbeiten an der Android-App",
    androidNote: "Es gibt noch keine Android-App. Hinterlasse deine E-Mail-Adresse und wir schreiben dir, sobald es sie gibt.",
    emailLabel: "E-Mail-Adresse",
    notifyMe: "Benachrichtigen",
    waitlistSent: "Du stehst auf der Liste. Wir sagen dir Bescheid, sobald die App auf Android da ist.",
    scanToOpen: "Scanne den Code mit deinem Handy, um die Seite dort zu öffnen.",
    photoClose: "Schließen",
    photoFull: "In voller Größe ansehen",
    etEdit: "Baum bearbeiten",
    etSuggest: "Änderung vorschlagen",
    etMore: "Mehr",
    etSave: "Speichern",
    etSend: "Senden",
    etPhotos: "Fotos",
    etAdd: "Hinzufügen",
    etWhere: "Wo er steht",
    etYourPin: "Deine Markierung",
    etMovePin: "Markierung verschieben",
    etPinHint: "Verschieb die Karte, bis die Markierung auf dem Baum sitzt.",
    etPinDone: "Fertig",
    etAbout: "Über den Baum",
    etName: "Name",
    etNamePh: "Wie nennst du ihn?",
    etSpecies: "Art",
    etSpeciesPh: "Weiß ich noch nicht",
    etAge: "Alter, ungefähr",
    etAgePh: "Wie alt ist er?",
    etGirth: "Umfang in Brusthöhe",
    etGirthPh: "In Metern. Eine Umarmung entspricht etwa 1,5 m.",
    etHeightPh: "In Metern, ungefähr",
    factsHint: "Ergänze oder korrigiere, was du weißt. Wir prüfen es, bevor es auf der Seite steht.",
    etDescription: "Beschreibung",
    etNote: "Was ihn besonders macht",
    etNotePh: "Eine Geschichte, was du gesehen hast, warum er den Weg wert ist",
    etNoteHint: "Dein Text erscheint mit deinem Profilnamen auf der Seite des Baums.",
    etRemove: "Diesen Baum entfernen",
    etRemoveBody: "Dein Foto kommt mit. Was du uns schon geschickt hast, bleibt bei uns.",
    etRemoveYes: "Entfernen",
    etKeepIt: "Behalten",
    etDiscardTitle: "Änderungen verwerfen?",
    etDiscard: "Verwerfen",
    etKeepEditing: "Weiter bearbeiten",
    etTakenIn: "Aufgenommen im",
    etDeletePhoto: "Foto löschen",
    etPhotoDeleteBody: "Es verschwindet aus deinen Bäumen. Steht es schon auf der Seite des Baums, bleibt es dort.",
    etPendingOwn: "Deine Änderungen werden geprüft",
    etPendingOwnSub: "Sie erscheinen auf der Seite des Baums, sobald sie freigegeben sind.",
    etPendingSuggest: "Dein Vorschlag wird geprüft",
    etPendingSuggestSub: "Er erscheint auf der Seite des Baums, sobald er freigegeben ist.",
    etThanks: "Danke, wir schauen es uns an.",
    etFailed: "Das hat nicht geklappt. Versuch es gleich noch einmal.",
    etRemoveTitle: (n) => `${n} aus deinen Bäumen entfernen?`,
  },
  pt: {
    homeVerbFind: "Encontra",
    homeVerbWalk: "Caminha",
    homeVerbCollect: "Coleciona",
    homeNearestChip: "O mais perto de ti",
    homeMinWalk: (n) => `${n} min a pé`,
    homeWalkChip: "Passeio de uma tarde",
    homeTreesCount: (n) => `${n} árvores`,
    homeAboutTime: "cerca de 1h 10m",
    homePhoneTitle: "As tuas árvores",
    homeStatTrees: "árvores",
    homeStatCities: "cidades",
    homeStatOldest: "anos",
    homeCollectedSpecies: "Espécies colecionadas",
    homeDirTopCities: "Cidades principais",
    homeDirCollections: "Coleções",
    homeDirOldest: "Árvores mais velhas",
    homeDirTopSpecies: "Espécies principais",
    homeAllCities: (n) => `Todas as ${n} cidades`,
    homeAllCollections: "Todas as coleções",
    homeOldestOfAll: "As mais velhas de todas",
    homeAllSpecies: (n) => `Todas as ${n} espécies`,
    homeFavH: "As nossas cidades de árvores preferidas",
    homeVisitorsH: "Novidades dos visitantes",
    homeOldestShelfH: "As árvores mais velhas que mapeamos",
    homeCountriesH: "Países",
    homeAllCountries: "Todos os países",
    homeSpeciesH: "Espécies",
    homeParksH: "Parques",
    homeAllParks: "Todos os parques",
    seeAll: "Ver tudo",
    visitorsIntro: "Fotografias que as pessoas tiraram junto às árvores, as mais recentes primeiro.",
    visitorsEnd: "Já viste todas as fotografias por agora.",
    visitorsJustShared: "partilhada agora",
    visitorsLoading: "A carregar mais fotografias",
    feedNav: "Feed",
    feedIntro: "Árvores que as pessoas adicionaram e fotografias que tiraram.",
    feedEveryone: "Todos",
    feedFollowingChip: "A seguir",
    feedNear: "Perto de ti",
    feedShowGrid: "Mostrar em grelha",
    feedShowOne: "Mostrar uma a uma",
    feedAddedTree: "adicionou uma árvore nova",
    feedPhotographed: "fotografou uma árvore",
    feedFirstFind: "Primeira descoberta",
    feedPeopleH: "Pessoas que talvez conheças",
    feedFindPeople: "Encontrar pessoas",
    feedFollow: "Seguir",
    feedJoinH: "Segue quem encontra árvores",
    feedSignIn: "Iniciar sessão",
    feedTreesOne: "Fotografou 1 árvore",
    feedTreesMany: "Fotografou {n} árvores",
    feedNotNow: "Agora não",
    feedEmptyAll: "Ainda nada de novo.",
    feedEmptyFollowing: "Ainda ninguém que segues adicionou nada.",
    feedEmptyNoOne: "Segue pessoas para veres aqui as árvores que adicionam.",
    feedEmptyNear: "Ainda nada de novo a menos de 100 km de ti.",
    feedLocationOff: "Ativa a tua localização para veres as árvores adicionadas a menos de 100 km.",
    feedEnd: "Já viste tudo por agora.",
    feedLoadFailed: "O feed não carregou. Tenta de novo daqui a pouco.",
    gettingThere: "Como chegar",
    readLess: "Ler menos",
    noPhotoAsk: "Já estiveste aqui? A tua seria a primeira desta página.",
    notesHeading: "De quem esteve aqui",
    notesNone: "Ainda ninguém escreveu sobre esta árvore.",
    noteTranslate: "Traduzir",
    notesBorrowed: "Aqui perto, em {tree}, um visitante deixou isto:",
    notesEmptyTitle: "Ainda sem notas",
    emptyPlaceTitle: "Ainda não há árvores no mapa em {place}",
    emptyHereTitle: "Ainda não há árvores no mapa aqui",
    emptyPlaceAsk: "Conheces uma árvore antiga aqui? Adiciona a primeira.",
    addTree: "Adicionar uma árvore",
    knowCloserTree: "Conheces uma árvore especial mais perto?",
    placeOnMap: "ver no mapa",
    nearestTree: "Árvore mais próxima",
    kmFrom: "a {km} km de {place}",
    searchNoMatch: "Nada corresponde a «{q}». Verifica a ortografia ou tenta uma localidade próxima.",
    searchRecent: "Recentes",
    searchClearAll: "Limpar tudo",
    searchPeople: "Pessoas",
    searchClear: "Limpar pesquisa",
    searchPlaces: "Lugares",
    searchTrees: "Árvores",
    searchNearYou: "Perto de ti",
    searchNearMe: "Árvores perto de mim",
    searchNearMeSub: "abrir o mapa na tua localização",
    searchStart: "Começa aqui",
    searchOneTree: "{n} árvore",
    searchNTrees: "{n} árvores",
    searchNCities: "{n} cidades",
    searchNPlaces: "{n} lugares",
    searchNMapped: "{n} no mapa",
    searchRemoveRecent: "Remover {name} dos recentes",
    notesEmptyAsk: "Visitaste a árvore? Deixa uma nota para o próximo visitante.",
    noteWrite: "Escrever uma nota",
    noteEditMine: "Editar a tua nota",
    photoAddTitle: "A tua foto aqui",
    photoAddAsk: "Viste esta árvore? Mostra ao próximo visitante como ela é.",
    seasonsHeading: "Estações",
    seasonsTally: (n) => `${n} de 4`,
    seasonNames: { spring: "Primavera", summer: "Verão", autumn: "Outono", winter: "Inverno" },
    seasonNow: "Agora",
    seasonsAll: "Fotografada nas quatro estações",
    seasonAddAria: (s) => `Adicionar uma foto de ${s.toLowerCase()}`,
    noteAsk: "Deixa uma nota para o próximo visitante",
    noteSheetTitle: "Uma nota para o próximo visitante",
    notePlaceholder: "O que devem saber? Onde ficar, quando vir, o que te chamou a atenção.",
    noteExamples: "Por exemplo: “Vê-se melhor do lado norte por volta das quatro, quando entra o sol.” Ou: “Nesta praça houve uma igreja até 1755.”",
    noteShownAs: (name) => `Aparece como ${name}.`,
    noteShownAnon: "Aparece como “Um visitante”.",
    noteAdd: "Adicionar nota",
    noteSave: "Guardar nota",
    noteDelete: "Apagar nota",
    noteSaving: "A guardar...",
    noteFailed: "Não foi possível enviar. Tenta de novo daqui a pouco.",
    noteSignIn: "Inicia sessão primeiro e depois escreve a tua nota.",
    noteYours: "A tua nota",
    noteVisitor: "Um visitante",
    homeShelfMeta: (n, country) => `${n} árvores \u00b7 ${country}`,
    citiesCrumb: "Cidades",
    citiesTitle: "Todas as cidades do mapa",
    citiesHeading: "Todas as cidades do mapa",
    citiesLead: (c, t) => `${c} cidades, ${t} árvores.`,
    citiesDescription: "Todas as cidades do mapa, por país: as árvores velhas e notáveis de cada uma, verificadas, com a sua história e o sítio exato.",
    exploreTitle: "Mapa de árvores antigas de todo o mundo",
    exploreDescription: "O mapa interativo de todas as árvores antigas verificadas do site, cada pin uma árvore que vale a pena ver de perto.",
    exploreHeading: "O mapa das árvores antigas",
    exploreHeadLead: "O {c} das árvores antigas",
    exploreHeadWord: "mapa",
    mapPill: "Mapa",
    exploreNote: "Cada pin é uma árvore que vale o passeio. Encontra uma perto de ti, ou no sítio para onde vais.",
    homeTitle: "Ancient Trees: árvores notáveis perto de ti, no mapa",
    homeDescription: "Encontra as árvores antigas à tua volta, cada uma com a sua história, as suas fontes, o sítio exato e o caminho a partir de onde estás.",
    homeHeroLead: "Árvores que valem o passeio,",
    homeHeroEm: "onde quer que estejas.",
    homeSub: "Feito para quem gosta de andar ao ar livre. Encontra árvores notáveis por perto, passa por algumas numa tarde, lê a história de cada uma e marca as que visitas.",
    homeFindH: "As árvores perto de ti, agora.",
    homeFindBody: "V\u00ea as \u00e1rvores not\u00e1veis mais próximas do sítio onde estás, com o tempo a p\u00e9 e o caminho at\u00e9 \u00e0 mais perto.",
    homeWalkH: "Um percurso pelas que valem a visita.",
    homeWalkBody: "As \u00e1rvores mais not\u00e1veis, ligadas num passeio de uma tarde, cada uma com a sua hist\u00f3ria e o m\u00eas em que est\u00e1 no seu melhor.",
    homeCollectH: "Marca as árvores que visitas.",
    homeCollectBody: "Marca cada árvore quando estiveres diante dela e vê a tua coleção crescer em \u00e1rvores, cidades e esp\u00e9cies. As \u00e1rvores mais raras e mais velhas contam mais.",
    homeDirectoryH: "Árvores antigas em qualquer lado",
    homeMission: "Estamos a mapear todas as árvores notáveis do mundo, e a tua ajuda seria bem-vinda. Se conheces uma boa árvore, ou queres mapear uma cidade inteira,",
    homeMissionLink: "diz-nos",
    mapFilterGroup: "Filtrar o mapa",
    mapFilterFav: "Quero visitar",
    wantAdded: "Adicionada a Quero visitar",
    wantRemoved: "Removida de Quero visitar",
    wantView: "Ver",
    wantUndo: "Desfazer",
    mapFilterMine: "Colecionadas",
    mapFilterSpecies: "Espécie",
    speciesSearchPrompt: "Que árvore é?",
    anySpecies: "Qualquer espécie",
    speciesNoMatch: "Nenhuma espécie com esse nome.",
    mapFilterFree: "Grátis",
    treeLabels: {
      "Youngest tree": "A mais nova",
      "Urban curiosity": "Curiosidade urbana",
      "Continuously renewed": "Renovada continuamente",
      "Young regrowth": "Rebento jovem",
      "Deliberately planted, not inherited": "Plantada de propósito, não herdada",
      "Young replacement": "Substituta jovem",
      "Ensemble": "Conjunto",
      "Recent planting, ancient provenance": "Plantação recente, origem antiga",
    },
    metaLead: (sp, age, where, size) => {
      const n = (v: number) => String(v).replace(".", ",");
      const m = size?.girth ? `com ${n(size.girth)} m de perímetro`
        : size?.height ? `com ${n(size.height)} m de altura` : "";
      return sp && age ? `${sp} com cerca de ${age} anos em ${where}.`
        : sp && m ? `${sp} ${m} em ${where}.`
        : sp ? `${sp} em ${where}.`
        : age ? `Árvore com cerca de ${age} anos em ${where}.`
        : m ? `Árvore ${m} em ${where}.` : `Árvore notável em ${where}.`;
    },
    distanceAway: (d) => `a ${d}`,
    labelSpecies: "Espécie",
    labelRegister: "No registo oficial",
    labelGirth: "Perímetro",
    labelHeight: "Altura",
    collectShort: "Colecionar",
    treesIn: (p) => `Árvores de ${p}`,
    notesAll: (n) => `Todas as ${n} notas`,
    labelAge: "Idade estimada",
    labelLocation: "Localização",
    labelAccess: "Acesso",
    labelGettingThere: "Como chegar",
    factAge: "Idade",
    factPin: "Localização",
    factYearsOld: "Anos",
    locApprox: "Localização aproximada.",
    ticketNeeded: "Precisas de bilhete para ver esta árvore",
    pinExact: "Exata",
    pinApproximate: "Aproximada",
    discoverMore: "Descobrir mais",
    sourcesHeading: "Fontes",
    sourcesLine: "As nossas histórias são escritas com IA, com base nas fontes abaixo e no que os visitantes nos contam.",
    howWeCheck: "Como escolhemos e verificamos as árvores",
    takeMeThere: "Como chegar",
    droppedPin: "Local marcado",
    droppedAdd: "Adicionar uma árvore aqui",
    droppedDirections: "Direções",
    showOnMap: "Ver no mapa",
    showPhoto: "Ver a fotografia",
    openFullMap: "Abrir o mapa completo",
    dirTitle: "Abrir o percurso em",
    noPhotoYet: "Ainda sem fotografia",
    pinShowUs: "Mostra-nos onde está",
    pinTitle: "Onde está realmente?",
    pinHelp: "Arrasta o mapa até o pin ficar sobre a árvore.",
    pinZoom: "Aproxima quanto quiseres. Podes enviar depois de moveres o pin.",
    pinMoved: (m) => `Fica a ${m} m de onde a temos.`,
    pinSend: "A árvore está aqui",
    pinSending: "A enviar",
    pinDone: "Vamos verificar e mover o pin.",
    pinFailed: "Não foi possível enviar. Tenta de novo daqui a pouco.",
    pinNeedsAccount: "Com uma conta podes enviar isto e ver o que a tua correção mudou.",
    cancel: "Cancelar",
    appleMaps: "Apple Maps",
    goBack: "Voltar",
    chipOldest: "Árvore mais antiga",
    googleMaps: "Google Maps",
    seenIt: "Colecionar esta árvore",
    worthItAsk: (n) => `Sim, ${n} valeu a visita`,
    worthItDone: (n) => `Achaste que ${n} valeu a visita. Toca para desfazer`,
    seenItDone: "Colecionada",
    collectTitle: (n) => `Colecionar ${n}`,
    collectLead: "Tira uma fotografia para a juntar às tuas árvores.",
    collectPhoto: "Escolher uma foto",
    collectCamera: "Tirar uma fotografia",
    collectLibrary: "Escolher das tuas fotos",
    collectNoPhoto: "Colecionar sem fotografia",
    collectedTitle: (n) => `Colecionaste ${n}`,
    collectedOn: (d) => `Em ${d}.`,
    uncollect: "Retirar das colecionadas",
    uncollected: "Retirada das colecionadas",
    uncollectQ: (n) => `Retirar ${n} das tuas árvores colecionadas?`,
    uncollectBody: "As tuas fotografias ficam guardadas. Sai de «As minhas árvores» até a colecionares de novo.",
    uncollectYes: "Retirar",
    keepIt: "Manter",
    nearbyTrees: "Árvores por perto",
    somethingWrong: "Há aqui um erro",
    suggestAnother: "Sugerir outra árvore",
    share: "Partilhar",
    shareCopied: "Link copiado",
    correctDetail: "Corrigir um detalhe desta página",
    worthVote: (n) => `Sim, ${n} valeu a visita`,
    worthReport: "Há aqui algo errado",
    worthWhatsWrong: "O que está errado?",
    worthDead: "Está morta ou desapareceu",
    worthDeadQ: "O que encontraste lá? (opcional)",
    worthDeadPh: "Um cepo, um tronco caído ou nada, e quando lá estiveste",
    worthWrongLoc: "Localização errada",
    worthWrongLocQ: "Onde está realmente? (opcional)",
    worthWrongLocPh: "Uma esquina, um ponto de referência ou um pin num mapa",
    worthWhichTree: "Não percebi qual era a árvore",
    worthWhichTreeQ: "Qual delas viste? (opcional)",
    worthWhichTreePh: "O tronco mais grosso, o mais perto do caminho, junto ao banco",
    worthCouldNotReach: "Não consegui lá chegar",
    worthCouldNotReachQ: "O que te impediu? (opcional)",
    worthCouldNotReachPh: "Um portão fechado, uma vedação, o horário, terreno privado",
    worthTwice: "Está duas vezes no mapa",
    worthTwiceQ: "Que outra árvore é? (opcional)",
    worthTwicePh: "O nome, ou onde está o outro pin",
    worthSomethingElse: "Outra coisa",
    worthMine: "Uma foto aqui é minha",
    worthSomethingElseQ: "Diz-nos numa linha.",
    worthSomethingElsePh: "O que temos mal, ou o que nos falta",
    worthThanks: "Obrigado, vamos verificar.",
    worthThanksDetail: "Obrigado, isso ajuda.",
    worthDetailLabel: "Algo que nos ajude a verificar? (opcional)",
    worthSend: "Enviar",
    actions: "Ações",
    unknownAge: "idade desconhecida",
    approxLocationChip: "localização aproximada",
    noPhotoLicence: "Ainda n\u00e3o temos uma fotografia desta \u00e1rvore.",
    addPhotoBtn: "Adicionar foto",
    addPhotoBtnQuiet: "Adiciona a tua própria foto",
    photoCanGoHere: "Se tiraste uma, podes acrescentá-la aqui.",
    addPhotoSignIn: "Inicia sessão primeiro e depois escolhe a tua foto.",
    addPhotoSending: "A enviar...",
    addPhotoBadFile: "Não foi possível ler essa imagem. Experimenta outra.",
    addPhotoThanks: "Obrigado. Vemos cada foto antes de ser publicada, e vais saber o que aconteceu à tua.",
    addPhotoFailed: "Não foi possível enviar. Tenta de novo daqui a pouco.",
    addPhotoWaiting: "Enviada para nós",
    dayTripAway: "Um passeio de um dia",
    dayTripWhere: (place, km, dir) => `${place}, a ${km} km ${({"north": "a norte", "north-east": "a nordeste", "east": "a leste", "south-east": "a sudeste", "south": "a sul", "south-west": "a sudoeste", "west": "a oeste", "north-west": "a noroeste"} as Record<string, string>)[dir] ?? dir}`,
    addPhotoOnPage: "A tua foto está nesta página",
    yourPhoto: "A tua fotografia",
    yourPhotos: "As tuas fotografias",
    photoMore: "Mais",
    ownPhotoTitle: "Foste tu que tiraste esta foto?",
    ownPhotoBody: "Parece uma captura de ecrã. Só podemos usar fotos tiradas por ti.",
    ownPhotoYes: "Sim, fui eu",
    ownPhotoNo: "Não",
    photoDeleteTitle: "Eliminar esta foto?",
    photoDeleteBody: "Sai das tuas árvores. Se já estiver na página da árvore, fica lá.",
    photoDeleteBtn: "Eliminar foto",
    photoDeleted: "Foto eliminada",
    addPhotoSeeMine: "Ver em «As minhas árvores»",
    addPhotoShare: "Partilhar a tua foto",
    sharePhotoText: (tree, city) => `A minha fotografia de ${tree} em ${city} está na Ancient Trees.`,
    shareAddedText: "Pus esta árvore no mapa.",
    havePhotographed: "Fotografaste esta árvore?",
    havePhotographedLine: "Se a tua mostrar melhor a árvore, podemos pô-la no lugar da foto acima, ou ao lado.",
    goNote: "O botão acima abre as direções na tua app de mapas.",
    approxNote: "O pin indica a zona, não a árvore em si, por isso procura por aqui.",
    knowExactly: "Sabes exatamente onde está?",
    couldUseHelp: "A tua ajuda seria bem-vinda.",
    researchedRemotely: "Se conheces esta árvore, podes dizer-nos o que está errado ou o que falta.",
    knowMoreThanUs: "Sabes mais do que nós?",
    ifOlderTree: (c) => `Se conheces uma árvore mais antiga em ${c}, ou vês aqui um erro, diz-nos e nós corrigimos.`,
    home: "In\u00edcio",
    backToTrees: (n) => `\u2190 ${n === 1 ? "A \u00e1rvore" : `As ${n} \u00e1rvores`}`,
    treesOnMap: (n) => `${n} ${n === 1 ? "\u00e1rvore" : "\u00e1rvores"} no mapa`,
    heading: (c) => `\u00c1rvores hist\u00f3ricas de ${c}`,
    readMore: "Ler mais",
    visitedOf: (n, city) => `visitadas em ${city}`,
    seeCollection: "Ver a tua coleção completa",
    mappingAll: "Estamos a mapear todas as \u00e1rvores not\u00e1veis do mundo.",
    missingOrWrong: (city) => `Conheces alguma em ${city} que nos falte, ou vês aqui um erro?`,
    tellUs: "Diz-nos",
    faqHeading: "Perguntas frequentes",
    moreOnOldest: "Mais sobre a \u00e1rvore mais antiga",
    nearbyCities: "Árvores antigas em cidades próximas",
    allCities: "Todas as cidades do mapa",
    oldestQuestion: (city) => `Qual \u00e9 a \u00e1rvore mais antiga de ${city}?`,
    fullAnswer: "A resposta completa, com mapa e como chegar.",
    suggestTree: "Conheces uma árvore que mereça estar nesta lista?",
    sendIt: "Envia-nos",
    walkRoutes: "Percursos a p\u00e9",
    inTheApp: "na app",
    appPitchTreeTitle: "Coleciona as árvores que visitas",
    appPitchTreeBody: "Com a app podes marcar esta, encontrar um percurso que passa por mais algumas e ver a tua coleção crescer cidade a cidade.",
    appPitchCityTitle: "Visita-as com a app",
    appPitchCityBody: "Com a app podes seguir um percurso a pé por estas árvores, guardar as que queres ver e marcar cada uma que visitas.",
    appPitchCityBodyNoWalks: "Com a app podes guardar as árvores que queres ver e marcar cada uma que visitas.",
    getTheApp: "Obter a app",
    whereAmI: "Onde estou",
    cardMore: "Ler mais e como chegar \u2192",
    cardSave: "Guardar",
    cardSaved: "Guardado",
    noteLike: "Dar um coração a esta nota",
    noteLiked: "Deste um coração a esta nota",
    photoLike: "Dar um coração a esta foto",
    photoLiked: "Deste um coração a esta foto",
    worthTheVisit: "Vale a visita",
    photoHeartsOne: "1 coração",
    photoHeartsMany: "{n} corações",
    photoHeartsWho: "Ver quem deu um coração",
    activityIntro: "Corações nas tuas fotos e novos seguidores",
    activityEmpty: "Ainda nada. Quando alguém der um coração a uma das tuas fotos ou te seguir, aparece aqui.",
    activityOne: "{a} deu um coração à tua foto de {t}.",
    activityTwo: "{a} e {b} deram um coração à tua foto de {t}.",
    activityMore: "{a} e mais {n} deram um coração à tua foto de {t}.",
    activityNew: "Novo",
    activityEarlier: "Anteriores",
    activityFollow: "{a} começou a seguir-te.",
    activityFollowBack: "Seguir também",
    activityFollowing: "A seguir",
    walkMoreTrees: (c) => `Percorre mais árvores em ${c}`,
    whatElseStands: (c) => `Queres saber o que mais continua de pé em ${c}? Vê`,
    allTreesLink: (n, c) => `as ${n} \u00e1rvores hist\u00f3ricas de ${c}`,
    orDiscover: "ou descobre",
    whichIsOldest: (c) => `qual \u00e9 a \u00e1rvore mais antiga de ${c}`,
    moreTrees: "Mais \u00e1rvores",
    oldestTreeCrumb: "A \u00e1rvore mais antiga",
    fullStory: "A hist\u00f3ria completa desta \u00e1rvore",
    cityHasMore: (c) => `${c} tem mais \u00e1rvores que valem a visita:`,
    sentenceEnd: ".",
    photoCredit: (credit) => `Foto: ${credit}`,
    ambassadorRole: (place) => `Cuida da lista de ${place}`,
    peopleSuggested: "Sugestões",
    peoplePhotographed: (n, place) => n === 1 ? `Fotografou 1 árvore em ${place}` : `Fotografou ${n} árvores em ${place}`,
    peoplePhotographedAny: (n) => n === 1 ? `Fotografou 1 árvore` : `Fotografou ${n} árvores`,
    ageYears: (n) => `${n} anos`,
    seenChip: "Colecionada",
    seasonChip: { bloom: "Em flor", autumn: "Cores de outono", fruit: "Com fruto", leaves: "Folhas novas", catkins: "Amentilhos", winter: "Silhueta de inverno", peak: "Na época" },
    ambassadorBecomeThe: (place) => `Torna-te o embaixador de ${place}`,
    ambassadorBecomeA: (place) => `Torna-te embaixador de ${place}`,
    ambassadorOf: (place) => `Embaixador de ${place}`,
    ambassadorBecomeOneToo: "Torna-te também um",
    ambassadorApplied: "Pedido enviado.",
    ambassadorAskTitle: (place) => `Queres cuidar da lista de ${place}?`,
    ambassadorJoinTitle: (place) => `Queres cuidar da lista de ${place}?`,
    ambassadorsLabel: "Embaixadores",
    ambassadorAskBody: "Um embaixador ajuda-nos a acertar nas \u00e1rvores deste lugar.",
    ambassadorAskPoints: ["Adicionar fotografias das árvores", "Verificar os factos e dizer-nos que árvores faltam", "Ajudar a montar passeios que passem por elas"],
    ambassadorAskSend: "Candidatar-me",
    ambassadorNotNow: "Agora não",
    ambassadorSentTitle: "Pedido enviado",
    ambassadorSentBody: "Vamos escrever-te em breve com algumas perguntas sobre a lista.",
    ambassadorWriteTo: (email) => `Vamos escrever para ${email}.`,
    ambassadorDone: "Concluído",
    plusRowTitle: "Ancient Trees Plus",
    plusRow: "Ajuda a criar o Ancient Trees Plus",
    highlights: "Destaques",
    allTrees: (n) => (n === 1 ? "1 árvore" : `Todas as ${n} árvores`),
    treesInView: (n) => (n === 1 ? "1 árvore" : `${n} árvores`),
    zoomForMore: "Aproxima o mapa para veres as restantes",
    readInApp: "Lê a história dela na app",
    plusAskBody: "Estamos a trabalhar no Plus para tornar a Ancient Trees uma plataforma sustentável. O que gostavas que fizesse e ainda não faz?",
    plusIdeaPh: "Gostava de…",
    plusNext: "Seguinte",
    plusSkip: "Saltar",
    plusChoiceTitle: "O que gostavas mais de ter?",
    plusPickTwo: "Escolhe até duas.",
    plusOptions: { walks: "Passeios de árvores recomendados para uma escapadinha à cidade", offline: "Descarregar mapas offline", season: "Alertas sazonais quando as árvores estão no seu melhor", log: "Um registo mais rico de cada árvore que colecionaste" },
    plusOther: "Outra coisa",
    plusOtherPh: "O que gostavas de ter?",
    plusSend: "Enviar",
    plusThanksTitle: "Obrigado",
    plusThanksBody: "Queres que te avisemos quando estiver pronto?",
    plusTellMe: "Avisem-me",
    plusNoThanks: "Não, obrigado",
    plusOnListTitle: "Estás na lista",
    plusDone: "Concluído",
    photoOpen: "Abrir a fotografia",
    photoPrev: "Fotografia anterior",
    photoNext: "Fotografia seguinte",
    photoNumber: (n, total) => `Fotografia ${n} de ${total}`,
    appStoreBadge: "Obter Ancient Trees na App Store",
    openInApp: "Abrir na app",
    androidTitle: "Estamos a trabalhar na app para Android",
    androidNote: "Ainda não existe uma app para Android. Deixa o teu email e escrevemos-te no dia em que houver.",
    emailLabel: "Endereço de email",
    notifyMe: "Avisem-me",
    waitlistSent: "Já estás na lista. Avisamos-te quando a app estiver no Android.",
    scanToOpen: "Digitaliza isto com o teu telemóvel para o abrires aí.",
    photoClose: "Fechar",
    photoFull: "Ver em tamanho real",
    etEdit: "Editar árvore",
    etSuggest: "Sugerir uma alteração",
    etMore: "Mais",
    etSave: "Guardar",
    etSend: "Enviar",
    etPhotos: "Fotos",
    etAdd: "Adicionar",
    etWhere: "Onde está",
    etYourPin: "O teu pin",
    etMovePin: "Mover o pin",
    etPinHint: "Arrasta o mapa até o pin ficar sobre a árvore.",
    etPinDone: "Concluído",
    etAbout: "Sobre a árvore",
    etName: "Nome",
    etNamePh: "Como lhe chamas?",
    etSpecies: "Espécie",
    etSpeciesPh: "Ainda não sei",
    etAge: "Idade, mais ou menos",
    etAgePh: "Quantos anos tem?",
    etGirth: "Perímetro à altura do peito",
    etGirthPh: "Em metros. Um abraço são cerca de 1,5 m.",
    etHeightPh: "Em metros, mais ou menos",
    factsHint: "Acrescenta ou corrige o que souberes. Verificamos antes de publicar.",
    etDescription: "Descrição",
    etNote: "O que a torna especial",
    etNotePh: "Uma história, o que viste, porque vale o passeio",
    etNoteHint: "As tuas palavras aparecem na página da árvore com o teu nome de perfil.",
    etRemove: "Remover esta árvore",
    etRemoveBody: "A tua foto vai com ela. O que já nos enviaste fica connosco.",
    etRemoveYes: "Remover",
    etKeepIt: "Manter",
    etDiscardTitle: "Descartar as alterações?",
    etDiscard: "Descartar",
    etKeepEditing: "Continuar a editar",
    etTakenIn: "Tirada em",
    etDeletePhoto: "Eliminar foto",
    etPhotoDeleteBody: "Sai das tuas árvores. Se já estiver na página da árvore, fica lá.",
    etPendingOwn: "As tuas alterações estão pendentes",
    etPendingOwnSub: "Aparecem na página da árvore depois de aprovadas.",
    etPendingSuggest: "A tua sugestão está pendente",
    etPendingSuggestSub: "Aparece na página da árvore depois de aprovada.",
    etThanks: "Obrigado, vamos ver.",
    etFailed: "Não foi possível enviar. Tenta de novo daqui a pouco.",
    etRemoveTitle: (n) => `Remover ${n} das tuas árvores?`,
  },
  fr: {
    homeVerbFind: "Trouvez",
    homeVerbWalk: "Marchez",
    homeVerbCollect: "Collectionnez",
    homeNearestChip: "Le plus proche de vous",
    homeMinWalk: (n) => `${n} min à pied`,
    homeWalkChip: "Balade d'un après-midi",
    homeTreesCount: (n) => `${n} arbres`,
    homeAboutTime: "environ 1 h 10",
    homePhoneTitle: "Vos arbres",
    homeStatTrees: "arbres",
    homeStatCities: "villes",
    homeStatOldest: "ans",
    homeCollectedSpecies: "Espèces collectionnées",
    homeDirTopCities: "Villes principales",
    homeDirCollections: "Collections",
    homeDirOldest: "Arbres les plus vieux",
    homeDirTopSpecies: "Espèces principales",
    homeAllCities: (n) => `Les ${n} villes`,
    homeAllCollections: "Toutes les collections",
    homeOldestOfAll: "Les plus vieux de tous",
    homeAllSpecies: (n) => `Les ${n} espèces`,
    homeFavH: "Nos villes d'arbres préférées",
    homeVisitorsH: "Nouveautés des visiteurs",
    homeOldestShelfH: "Les arbres les plus vieux que nous cartographions",
    homeCountriesH: "Pays",
    homeAllCountries: "Tous les pays",
    homeSpeciesH: "Espèces",
    homeParksH: "Parcs",
    homeAllParks: "Tous les parcs",
    seeAll: "Tout voir",
    visitorsIntro: "Les photos prises par les visiteurs au pied des arbres, les plus récentes d'abord.",
    visitorsEnd: "Vous avez vu toutes les photos pour l'instant.",
    visitorsJustShared: "vient d'être partagé",
    visitorsLoading: "Chargement d'autres photos",
    feedNav: "Fil",
    feedIntro: "Les arbres que les visiteurs ont ajoutés et les photos qu'ils ont prises.",
    feedEveryone: "Tout le monde",
    feedFollowingChip: "Abonnements",
    feedNear: "Près de vous",
    feedShowGrid: "Afficher en grille",
    feedShowOne: "Afficher un par un",
    feedAddedTree: "a ajouté un nouvel arbre",
    feedPhotographed: "a photographié un arbre",
    feedFirstFind: "Première trouvaille",
    feedPeopleH: "Personnes que vous connaissez peut-être",
    feedFindPeople: "Trouver des personnes",
    feedFollow: "Suivre",
    feedJoinH: "Suivez ceux qui trouvent des arbres",
    feedSignIn: "Se connecter",
    feedTreesOne: "A photographié 1 arbre",
    feedTreesMany: "A photographié {n} arbres",
    feedNotNow: "Pas maintenant",
    feedEmptyAll: "Rien de nouveau pour l'instant.",
    feedEmptyFollowing: "Personne parmi vos abonnements n'a encore rien ajouté.",
    feedEmptyNoOne: "Suivez des personnes pour voir ici les arbres qu'elles ajoutent.",
    feedEmptyNear: "Rien de nouveau à moins de 100 km de vous.",
    feedLocationOff: "Activez votre position pour voir les arbres ajoutés à moins de 100 km.",
    feedEnd: "Vous avez tout vu pour l'instant.",
    feedLoadFailed: "Le fil ne s'est pas chargé. Réessayez dans un instant.",
    gettingThere: "Y aller",
    readLess: "Lire moins",
    noPhotoAsk: "Vous êtes passé par ici ? Votre photo serait la première de cette page.",
    notesHeading: "De ceux qui sont venus ici",
    notesNone: "Personne n'a encore écrit sur cet arbre.",
    noteTranslate: "Traduire",
    notesBorrowed: "Tout près, à {tree}, un visiteur a laissé ceci :",
    notesEmptyTitle: "Pas encore de notes",
    emptyPlaceTitle: "Aucun arbre encore sur la carte à {place}",
    emptyHereTitle: "Aucun arbre encore sur la carte ici",
    emptyPlaceAsk: "Vous connaissez un vieil arbre ici ? Ajoutez le premier.",
    addTree: "Ajouter un arbre",
    knowCloserTree: "Vous connaissez un arbre remarquable plus près ?",
    placeOnMap: "voir sur la carte",
    nearestTree: "Arbre le plus proche",
    kmFrom: "à {km} km de {place}",
    searchNoMatch: "Aucun résultat pour « {q} ». Vérifiez l’orthographe ou essayez une ville voisine.",
    searchRecent: "Récents",
    searchClearAll: "Tout effacer",
    searchPeople: "Personnes",
    searchClear: "Effacer la recherche",
    searchPlaces: "Lieux",
    searchTrees: "Arbres",
    searchNearYou: "Près de vous",
    searchNearMe: "Arbres près de moi",
    searchNearMeSub: "ouvrir la carte à votre position",
    searchStart: "Commencez ici",
    searchOneTree: "{n} arbre",
    searchNTrees: "{n} arbres",
    searchNCities: "{n} villes",
    searchNPlaces: "{n} lieux",
    searchNMapped: "{n} sur la carte",
    searchRemoveRecent: "Retirer {name} des récents",
    notesEmptyAsk: "Vous avez vu l'arbre ? Laissez une note au prochain visiteur.",
    noteWrite: "Écrire une note",
    noteEditMine: "Modifier votre note",
    photoAddTitle: "Votre photo ici",
    photoAddAsk: "Vous avez vu cet arbre ? Montrez au prochain visiteur à quoi il ressemble.",
    seasonsHeading: "Saisons",
    seasonsTally: (n) => `${n} sur 4`,
    seasonNames: { spring: "Printemps", summer: "Été", autumn: "Automne", winter: "Hiver" },
    seasonNow: "Maintenant",
    seasonsAll: "Photographié aux quatre saisons",
    seasonAddAria: (s) => `Ajouter une photo (${s.toLowerCase()})`,
    noteAsk: "Laissez une note au prochain visiteur",
    noteSheetTitle: "Une note pour le prochain visiteur",
    notePlaceholder: "Que faut-il savoir ? Où se placer, quand venir, ce que vous avez remarqué.",
    noteExamples: "Par exemple : « Le plus beau depuis le côté nord vers seize heures, quand le soleil passe. » Ou : « Il y avait une église sur cette place jusqu'en 1755. »",
    noteShownAs: (name) => `Affichée comme ${name}.`,
    noteShownAnon: "Affichée comme « Un visiteur ».",
    noteAdd: "Ajouter la note",
    noteSave: "Enregistrer la note",
    noteDelete: "Supprimer la note",
    noteSaving: "Enregistrement...",
    noteFailed: "Cela n'a pas abouti. Réessayez dans un instant.",
    noteSignIn: "Connectez-vous d'abord, puis écrivez votre note.",
    noteYours: "Votre note",
    noteVisitor: "Un visiteur",
    homeShelfMeta: (n, country) => `${n} arbres \u00b7 ${country}`,
    citiesCrumb: "Villes",
    citiesTitle: "Toutes les villes de la carte",
    citiesHeading: "Toutes les villes de la carte",
    citiesLead: (c, t) => `${c} villes, ${t} arbres.`,
    citiesDescription: "Toutes les villes de la carte, par pays : les arbres anciens et remarquables de chacune, vérifiés, avec leur histoire et leur emplacement exact.",
    exploreTitle: "Carte des arbres remarquables du monde",
    exploreDescription: "La carte interactive de tous les arbres remarquables vérifiés du site, chaque point un arbre devant lequel il vaut la peine de s'arrêter.",
    exploreHeading: "La carte des arbres remarquables",
    exploreHeadLead: "La {c} des arbres remarquables",
    exploreHeadWord: "carte",
    mapPill: "Carte",
    exploreNote: "Chaque point est un arbre qui vaut le détour. Trouvez-en un près de vous, ou là où vous allez.",
    homeTitle: "Ancient Trees : arbres remarquables près de vous",
    homeDescription: "Trouvez les vieux arbres remarquables autour de vous, chacun avec son histoire, ses sources, son emplacement exact et l'itinéraire depuis où vous êtes.",
    homeHeroLead: "Des arbres qui valent le détour,",
    homeHeroEm: "où que vous soyez.",
    homeSub: "Fait pour ceux qui aiment \u00eatre dehors. Trouvez des arbres remarquables \u00e0 c\u00f4t\u00e9, passez en voir quelques-uns en un apr\u00e8s-midi, lisez l'histoire de chacun et cochez ceux que vous visitez.",
    homeFindH: "Les arbres près de vous, tout de suite.",
    homeFindBody: "Vous voyez les vieux arbres remarquables les plus proches de l'endroit o\u00f9 vous \u00eates, avec le temps de marche et l'itin\u00e9raire jusqu'au plus proche.",
    homeWalkH: "Un parcours qui passe par ceux qui comptent.",
    homeWalkBody: "Les arbres les plus remarquables, reli\u00e9s en une promenade d'un apr\u00e8s-midi, chacun avec son histoire et le mois o\u00f9 il est au mieux.",
    homeCollectH: "Cochez les arbres que vous visitez.",
    homeCollectBody: "Cochez chaque arbre une fois sur place et regardez grandir votre collection d'arbres, de villes et d'esp\u00e8ces. Les arbres plus rares et plus vieux comptent davantage.",
    homeDirectoryH: "Des arbres remarquables partout",
    homeMission: "Nous cartographions tous les arbres remarquables du monde, et votre aide nous serait utile. Si vous connaissez un bel arbre, ou si vous voulez cartographier une ville entière,",
    homeMissionLink: "dites-le-nous",
    mapFilterGroup: "Filtrer la carte",
    mapFilterFav: "À visiter",
    wantAdded: "Ajouté à À visiter",
    wantRemoved: "Retiré de À visiter",
    wantView: "Voir",
    wantUndo: "Annuler",
    mapFilterMine: "Collectionnés",
    mapFilterSpecies: "Espèce",
    speciesSearchPrompt: "Quel arbre est-ce ?",
    anySpecies: "Toutes les espèces",
    speciesNoMatch: "Aucune espèce de ce nom.",
    mapFilterFree: "Gratuit",
    treeLabels: {
      "Youngest tree": "Le plus jeune",
      "Urban curiosity": "Curiosité urbaine",
      "Continuously renewed": "Renouvelé en continu",
      "Young regrowth": "Jeune rejet",
      "Deliberately planted, not inherited": "Planté exprès, non hérité",
      "Young replacement": "Jeune remplaçant",
      "Ensemble": "Ensemble",
      "Recent planting, ancient provenance": "Plantation récente, origine ancienne",
    },
    metaLead: (sp, age, where, size) => {
      const n = (v: number) => String(v).replace(".", ",");
      const m = size?.girth ? `de ${n(size.girth)} m de circonférence`
        : size?.height ? `de ${n(size.height)} m de haut` : "";
      return sp && age ? `${sp} d'environ ${age} ans à ${where}.`
        : sp && m ? `${sp} ${m} à ${where}.`
        : sp ? `${sp} à ${where}.`
        : age ? `Arbre d'environ ${age} ans à ${where}.`
        : m ? `Arbre ${m} à ${where}.` : `Arbre remarquable à ${where}.`;
    },
    distanceAway: (d) => `\u00e0 ${d}`,
    labelSpecies: "Espèce",
    labelRegister: "Au registre officiel",
    labelGirth: "Circonférence",
    labelHeight: "Hauteur",
    collectShort: "Collectionner",
    treesIn: (p) => `Arbres de ${p}`,
    notesAll: (n) => `Les ${n} notes`,
    labelAge: "Âge estimé",
    labelLocation: "Emplacement",
    labelAccess: "Accès",
    labelGettingThere: "Y aller",
    factAge: "Âge",
    factPin: "Position",
    factYearsOld: "Ans",
    locApprox: "Emplacement approximatif.",
    ticketNeeded: "Il faut un billet pour voir cet arbre",
    pinExact: "Exacte",
    pinApproximate: "Approximative",
    discoverMore: "En découvrir plus",
    sourcesHeading: "Sources",
    sourcesLine: "Nos histoires sont écrites avec l’IA, à partir des sources ci-dessous et de ce que nous racontent les visiteurs.",
    howWeCheck: "Comment nous choisissons et vérifions les arbres",
    takeMeThere: "M'y emmener",
    droppedPin: "Repère placé",
    droppedAdd: "Ajouter un arbre ici",
    droppedDirections: "Itinéraire",
    showOnMap: "Voir sur la carte",
    showPhoto: "Voir la photo",
    openFullMap: "Ouvrir la carte complète",
    dirTitle: "Ouvrir l'itinéraire dans",
    noPhotoYet: "Pas encore de photo",
    pinShowUs: "Montrez-nous où il se trouve",
    pinTitle: "Où est-il vraiment ?",
    pinHelp: "Faites glisser la carte jusqu'à ce que le repère soit sur l'arbre.",
    pinZoom: "Zoomez autant que vous voulez. Vous pourrez envoyer d\u00e8s que vous aurez d\u00e9plac\u00e9 le rep\u00e8re.",
    pinMoved: (m) => `C'est à ${m} m de notre repère.`,
    pinSend: "L'arbre est ici",
    pinSending: "Envoi en cours",
    pinDone: "Nous allons vérifier et déplacer le repère.",
    pinFailed: "L'envoi n'a pas abouti. Réessayez dans un instant.",
    pinNeedsAccount: "Avec un compte, vous pouvez l'envoyer et voir ce que votre correction a changé.",
    cancel: "Annuler",
    appleMaps: "Apple Maps",
    goBack: "Retour",
    chipOldest: "Arbre le plus vieux",
    googleMaps: "Google Maps",
    seenIt: "Collectionner cet arbre",
    worthItAsk: (n) => `Oui, ${n} valait le détour`,
    worthItDone: (n) => `Vous avez trouvé que ${n} valait le détour. Touchez pour annuler`,
    seenItDone: "Collectionné",
    collectTitle: (n) => `Collectionner ${n}`,
    collectLead: "Prenez une photo pour l'ajouter à vos arbres.",
    collectPhoto: "Choisir une photo",
    collectCamera: "Prendre une photo",
    collectLibrary: "Choisir dans vos photos",
    collectNoPhoto: "Collectionner sans photo",
    collectedTitle: (n) => `Vous avez collectionné ${n}`,
    collectedOn: (d) => `Le ${d}.`,
    uncollect: "Retirer des collectionnés",
    uncollected: "Retiré des collectionnés",
    uncollectQ: (n) => `Retirer ${n} de vos arbres collectionnés ?`,
    uncollectBody: "Vos photos restent enregistrées. Il quitte Mes arbres jusqu’à ce que vous le collectionniez à nouveau.",
    uncollectYes: "Retirer",
    keepIt: "Le garder",
    nearbyTrees: "Arbres à proximité",
    somethingWrong: "Quelque chose ne va pas ici",
    suggestAnother: "Proposer un autre arbre",
    share: "Partager",
    shareCopied: "Lien copié",
    correctDetail: "Corriger un détail de cette page",
    worthVote: (n) => `Oui, ${n} valait le détour`,
    worthReport: "Quelque chose ne va pas",
    worthWhatsWrong: "Qu'est-ce qui ne va pas ?",
    worthDead: "Il est mort ou a disparu",
    worthDeadQ: "Qu'avez-vous trouvé sur place ? (facultatif)",
    worthDeadPh: "Une souche, un tronc tombé, rien du tout, et quand vous y étiez",
    worthWrongLoc: "Mauvais emplacement",
    worthWrongLocQ: "Où se trouve-t-il vraiment ? (facultatif)",
    worthWrongLocPh: "Un coin de rue, un lieu connu, ou collez un lien de carte",
    worthWhichTree: "Je ne savais pas lequel",
    worthWhichTreeQ: "Lequel avez-vous regardé ? (facultatif)",
    worthWhichTreePh: "Le tronc le plus épais, celui près du chemin, celui près du banc",
    worthCouldNotReach: "Je n'ai pas pu y accéder",
    worthCouldNotReachQ: "Qu'est-ce qui vous a arrêté ? (facultatif)",
    worthCouldNotReachPh: "Un portail fermé, une clôture, les horaires, un terrain privé",
    worthTwice: "Il est deux fois sur la carte",
    worthTwiceQ: "Quel autre arbre est-ce ? (facultatif)",
    worthTwicePh: "Son nom, ou l'emplacement de l'autre repère",
    worthSomethingElse: "Autre chose",
    worthMine: "Une de ces photos est à moi",
    worthSomethingElseQ: "Dites-le-nous en une ligne.",
    worthSomethingElsePh: "Ce qui est faux, ou ce qui nous manque",
    worthThanks: "Merci, nous allons vérifier.",
    worthThanksDetail: "Merci, cela nous aide.",
    worthDetailLabel: "Quelque chose qui nous aide à vérifier ? (facultatif)",
    worthSend: "Envoyer",
    actions: "Actions",
    unknownAge: "âge inconnu",
    approxLocationChip: "position approximative",
    noPhotoLicence: "Nous n'avons pas encore de photographie de cet arbre.",
    addPhotoBtn: "Ajouter une photo",
    addPhotoBtnQuiet: "Ajoutez votre propre photo",
    photoCanGoHere: "Si vous en avez pris une, vous pouvez l'ajouter ici.",
    addPhotoSignIn: "Connectez-vous d'abord, puis choisissez votre photo.",
    addPhotoSending: "Envoi en cours...",
    addPhotoBadFile: "Cette image n'a pas pu être lue. Essayez-en une autre.",
    addPhotoThanks: "Merci. Nous regardons chaque photo avant qu'elle ne soit publiée, et vous saurez ce qu'il est advenu de la vôtre.",
    addPhotoFailed: "Cela n'a pas fonctionné. Réessayez dans un instant.",
    addPhotoWaiting: "Envoyée",
    dayTripAway: "Une excursion d’une journée",
    dayTripWhere: (place, km, dir) => `${place}, à ${km} km ${({"north": "au nord", "north-east": "au nord-est", "east": "à l’est", "south-east": "au sud-est", "south": "au sud", "south-west": "au sud-ouest", "west": "à l’ouest", "north-west": "au nord-ouest"} as Record<string, string>)[dir] ?? dir}`,
    addPhotoOnPage: "Votre photo est sur cette page",
    yourPhoto: "Votre photo",
    yourPhotos: "Vos photos",
    photoMore: "Plus",
    ownPhotoTitle: "Avez-vous pris cette photo vous-même ?",
    ownPhotoBody: "On dirait une capture d'écran. Nous ne pouvons utiliser que des photos prises par vous.",
    ownPhotoYes: "Oui, c'est ma photo",
    ownPhotoNo: "Non",
    photoDeleteTitle: "Supprimer cette photo ?",
    photoDeleteBody: "Elle quitte vos arbres. Si elle est déjà sur la page de l'arbre, elle y reste.",
    photoDeleteBtn: "Supprimer la photo",
    photoDeleted: "Photo supprimée",
    addPhotoSeeMine: "La voir dans Mes arbres",
    addPhotoShare: "Partager votre photo",
    sharePhotoText: (tree, city) => `Ma photo de ${tree} à ${city} est sur Ancient Trees.`,
    shareAddedText: "J’ai mis cet arbre sur la carte.",
    havePhotographed: "Avez-vous photographié cet arbre ?",
    havePhotographedLine: "Si la v\u00f4tre montre mieux l'arbre, nous pouvons la mettre \u00e0 la place de la photo ci-dessus, ou \u00e0 c\u00f4t\u00e9.",
    goNote: "Le bouton ci-dessus ouvre l'itinéraire dans votre application de cartes.",
    approxNote: "Le rep\u00e8re indique la zone, pas l'arbre lui-m\u00eame : cherchez autour de cet endroit.",
    knowExactly: "Vous savez exactement où il se trouve ?",
    couldUseHelp: "Votre aide nous serait utile.",
    researchedRemotely: "Si vous connaissez cet arbre, vous pouvez nous dire ce qui est faux ou ce qui manque.",
    knowMoreThanUs: "Vous en savez plus que nous ?",
    ifOlderTree: (c) => `Si vous connaissez un arbre plus vieux à ${c}, ou si vous voyez une erreur ici, dites-le-nous et nous la corrigerons.`,
    home: "Accueil",
    backToTrees: (n) => `\u2190 ${n === 1 ? "L\u2019arbre" : `Les ${n} arbres`}`,
    treesOnMap: (n) => `${n} ${n === 1 ? "arbre" : "arbres"} sur la carte`,
    heading: (c) => `Arbres remarquables de ${c}`,
    readMore: "Lire la suite",
    visitedOf: (n, city) => `visit\u00e9s \u00e0 ${city}`,
    seeCollection: "Voir toute votre collection",
    mappingAll: "Nous cartographions tous les arbres remarquables du monde.",
    missingOrWrong: (city) => `Vous en connaissez un \u00e0 ${city} qui manque ici, ou vous voyez une erreur ?`,
    tellUs: "Dites-le-nous",
    faqHeading: "Questions fr\u00e9quentes",
    moreOnOldest: "En savoir plus sur l'arbre le plus vieux",
    nearbyCities: "Arbres anciens dans les villes voisines",
    allCities: "Toutes les villes de la carte",
    oldestQuestion: (city) => `Quel est l'arbre le plus vieux de ${city} ?`,
    fullAnswer: "La r\u00e9ponse compl\u00e8te, avec une carte et l'acc\u00e8s.",
    suggestTree: "Vous connaissez un arbre qui a sa place dans cette liste ?",
    sendIt: "Envoyez-le-nous",
    walkRoutes: "Itin\u00e9raires \u00e0 pied",
    inTheApp: "dans l'application",
    appPitchTreeTitle: "Collectionnez les arbres que vous visitez",
    appPitchTreeBody: "Avec l'application, vous pouvez cocher celui-ci, trouver une balade qui passe par quelques autres et voir votre collection grandir ville après ville.",
    appPitchCityTitle: "Visitez-les avec l'application",
    appPitchCityBody: "Avec l'application, vous pouvez suivre une balade qui passe par ces arbres, enregistrer ceux que vous voulez voir et cocher chacun de ceux que vous visitez.",
    appPitchCityBodyNoWalks: "Avec l'application, vous pouvez enregistrer les arbres que vous voulez voir et cocher chacun de ceux que vous visitez.",
    getTheApp: "Obtenir l'application",
    whereAmI: "O\u00f9 suis-je",
    cardMore: "Lire la suite et l’acc\u00e8s \u2192",
    cardSave: "Enregistrer",
    cardSaved: "Enregistr\u00e9",
    noteLike: "J\u2019aime cette note",
    noteLiked: "Vous aimez cette note",
    photoLike: "J\u2019aime cette photo",
    photoLiked: "Vous aimez cette photo",
    worthTheVisit: "Vaut la visite",
    photoHeartsOne: "1 cœur",
    photoHeartsMany: "{n} cœurs",
    photoHeartsWho: "Voir qui a aimé",
    activityIntro: "Les cœurs sur vos photos et les nouveaux abonnés",
    activityEmpty: "Rien pour l'instant. Quand quelqu'un aime l'une de vos photos ou commence à vous suivre, cela s'affiche ici.",
    activityOne: "{a} a aimé votre photo de {t}.",
    activityTwo: "{a} et {b} ont aimé votre photo de {t}.",
    activityMore: "{a} et {n} autres ont aimé votre photo de {t}.",
    activityNew: "Nouveau",
    activityEarlier: "Plus tôt",
    activityFollow: "{a} a commencé à vous suivre.",
    activityFollowBack: "Suivre en retour",
    activityFollowing: "Abonné",
    walkMoreTrees: (c) => `Parcourez d'autres arbres \u00e0 ${c}`,
    whatElseStands: (c) => `Envie de savoir ce qui tient encore debout \u00e0 ${c} ? Voyez`,
    allTreesLink: (n, c) => `les ${n} arbres remarquables de ${c}`,
    orDiscover: "ou d\u00e9couvrez",
    whichIsOldest: (c) => `quel est l'arbre le plus vieux de ${c}`,
    moreTrees: "Plus d'arbres",
    oldestTreeCrumb: "L'arbre le plus vieux",
    fullStory: "L'histoire compl\u00e8te de cet arbre",
    cityHasMore: (c) => `${c} compte d'autres arbres qui valent le d\u00e9tour :`,
    sentenceEnd: ".",
    photoCredit: (credit) => `Photo\u00a0: ${credit}`,
    ambassadorRole: (place) => `Veille sur la liste de ${place}`,
    peopleSuggested: "Suggestions",
    peoplePhotographed: (n, place) => n === 1 ? `A photographié 1 arbre à ${place}` : `A photographié ${n} arbres à ${place}`,
    peoplePhotographedAny: (n) => n === 1 ? `A photographié 1 arbre` : `A photographié ${n} arbres`,
    ageYears: (n) => `${n} ans`,
    seenChip: "Collectionné",
    seasonChip: { bloom: "En fleurs", autumn: "Couleurs d'automne", fruit: "En fruits", leaves: "Jeunes feuilles", catkins: "Chatons", winter: "Silhouette d'hiver", peak: "De saison" },
    ambassadorBecomeThe: (place) => `Devenez l’ambassadeur de ${place}`,
    ambassadorBecomeA: (place) => `Devenez ambassadeur de ${place}`,
    ambassadorOf: (place) => `Ambassadeur de ${place}`,
    ambassadorBecomeOneToo: "Devenez-le aussi",
    ambassadorApplied: "Demande envoyée.",
    ambassadorAskTitle: (place) => `Veiller sur la liste de ${place}\u00a0?`,
    ambassadorJoinTitle: (place) => `Veiller sur la liste de ${place}\u00a0?`,
    ambassadorsLabel: "Ambassadeurs",
    ambassadorAskBody: "Un ambassadeur nous aide \u00e0 bien pr\u00e9senter les arbres de ce lieu.",
    ambassadorAskPoints: ["Ajoutez des photos des arbres", "Vérifiez les faits et dites-nous quels arbres manquent", "Aidez à créer des balades qui passent par eux"],
    ambassadorAskSend: "Postuler",
    ambassadorNotNow: "Pas maintenant",
    ambassadorSentTitle: "Demande envoyée",
    ambassadorSentBody: "Nous vous écrirons bientôt avec quelques questions sur la liste.",
    ambassadorWriteTo: (email) => `Nous vous écrirons à ${email}.`,
    ambassadorDone: "OK",
    plusRowTitle: "Ancient Trees Plus",
    plusRow: "Aidez-nous à créer Ancient Trees Plus",
    highlights: "À ne pas manquer",
    allTrees: (n) => (n === 1 ? "1 arbre" : `Les ${n} arbres`),
    treesInView: (n) => (n === 1 ? "1 arbre" : `${n} arbres`),
    zoomForMore: "Zoomez pour voir les autres",
    readInApp: "Lisez son histoire dans l'app",
    plusAskBody: "Nous préparons Plus pour faire d'Ancient Trees une plateforme durable. Que voudriez-vous qu'il fasse et qu'il ne fait pas encore ?",
    plusIdeaPh: "J'aimerais…",
    plusNext: "Suivant",
    plusSkip: "Passer",
    plusChoiceTitle: "Que voudriez-vous le plus ?",
    plusPickTwo: "Choisissez-en deux au maximum.",
    plusOptions: { walks: "Des balades d'arbres conseillées pour un séjour en ville", offline: "Télécharger des cartes hors ligne", season: "Des alertes de saison quand les arbres sont à leur plus beau", log: "Un carnet plus riche de chaque arbre que vous avez collectionné" },
    plusOther: "Autre chose",
    plusOtherPh: "Qu'aimeriez-vous ?",
    plusSend: "Envoyer",
    plusThanksTitle: "Merci",
    plusThanksBody: "Voulez-vous qu'on vous prévienne quand ce sera prêt ?",
    plusTellMe: "Prévenez-moi",
    plusNoThanks: "Non merci",
    plusOnListTitle: "Vous êtes sur la liste",
    plusDone: "OK",
    photoOpen: "Ouvrir la photo",
    photoPrev: "Photo précédente",
    photoNext: "Photo suivante",
    photoNumber: (n, total) => `Photo ${n} sur ${total}`,
    appStoreBadge: "Télécharger Ancient Trees sur l'App Store",
    openInApp: "Ouvrir dans l'app",
    androidTitle: "Nous travaillons sur l'application Android",
    androidNote: "Il n'y a pas encore d'application Android. Laissez votre adresse e-mail et nous vous écrirons le jour où elle existera.",
    emailLabel: "Adresse e-mail",
    notifyMe: "Prévenez-moi",
    waitlistSent: "Vous \u00eates sur la liste. Nous vous pr\u00e9viendrons quand l'application sera sur Android.",
    scanToOpen: "Scannez ceci avec votre téléphone pour l'ouvrir là-bas.",
    photoClose: "Fermer",
    photoFull: "La voir en taille réelle",
    etEdit: "Modifier l'arbre",
    etSuggest: "Suggérer une modification",
    etMore: "Plus",
    etSave: "Enregistrer",
    etSend: "Envoyer",
    etPhotos: "Photos",
    etAdd: "Ajouter",
    etWhere: "Où il se trouve",
    etYourPin: "Votre repère",
    etMovePin: "Déplacer le repère",
    etPinHint: "Faites glisser la carte jusqu'à ce que le repère soit sur l'arbre.",
    etPinDone: "OK",
    etAbout: "À propos de l'arbre",
    etName: "Nom",
    etNamePh: "Comment l'appelez-vous ?",
    etSpecies: "Espèce",
    etSpeciesPh: "Je ne sais pas encore",
    etAge: "Âge approximatif",
    etAgePh: "Quel âge a-t-il ?",
    etGirth: "Circonférence à hauteur de poitrine",
    etGirthPh: "En mètres. Une étreinte fait environ 1,5 m.",
    etHeightPh: "En mètres, environ",
    factsHint: "Ajoutez ou corrigez ce que vous savez. Nous vérifions avant de publier.",
    etDescription: "Description",
    etNote: "Ce qui le rend spécial",
    etNotePh: "Une histoire, ce que vous avez vu, pourquoi il vaut le détour",
    etNoteHint: "Vos mots apparaissent sur la page de l'arbre avec votre nom de profil.",
    etRemove: "Retirer cet arbre",
    etRemoveBody: "Votre photo part avec lui. Ce que vous nous avez déjà envoyé reste chez nous.",
    etRemoveYes: "Retirer",
    etKeepIt: "Le garder",
    etDiscardTitle: "Abandonner vos modifications ?",
    etDiscard: "Abandonner",
    etKeepEditing: "Continuer à modifier",
    etTakenIn: "Prise en",
    etDeletePhoto: "Supprimer la photo",
    etPhotoDeleteBody: "Elle quitte vos arbres. Si elle est déjà sur la page de l'arbre, elle y reste.",
    etPendingOwn: "Vos modifications sont en attente",
    etPendingOwnSub: "Elles apparaissent sur la page de l'arbre une fois approuvées.",
    etPendingSuggest: "Votre suggestion est en attente",
    etPendingSuggestSub: "Elle apparaît sur la page de l'arbre une fois approuvée.",
    etThanks: "Merci, nous allons regarder.",
    etFailed: "Cela n'a pas abouti. Réessayez dans un instant.",
    etRemoveTitle: (n) => `Retirer ${n} de vos arbres ?`,
  },
  ja: {
    homeVerbFind: "見つける",
    homeVerbWalk: "歩く",
    homeVerbCollect: "集める",
    homeNearestChip: "いちばん近い木",
    homeMinWalk: (n) => `徒歩${n}分`,
    homeWalkChip: "午後の散歩",
    homeTreesCount: (n) => `${n}本`,
    homeAboutTime: "約1時間10分",
    homePhoneTitle: "あなたの木",
    homeStatTrees: "本",
    homeStatCities: "都市",
    homeStatOldest: "年",
    homeCollectedSpecies: "集めた樹種",
    homeDirTopCities: "主な都市",
    homeDirCollections: "コレクション",
    homeDirOldest: "最も古い木",
    homeDirTopSpecies: "主な樹種",
    homeAllCities: (n) => `${n}都市すべて`,
    homeAllCollections: "コレクション一覧",
    homeOldestOfAll: "すべての中で最も古い木",
    homeAllSpecies: (n) => `${n}種すべて`,
    homeFavH: "おすすめの木の街",
    homeVisitorsH: "訪れた人の新着",
    homeOldestShelfH: "地図上で最も古い木",
    homeCountriesH: "国",
    homeAllCountries: "国一覧",
    homeSpeciesH: "樹種",
    homeParksH: "公園",
    homeAllParks: "公園一覧",
    seeAll: "すべて見る",
    visitorsIntro: "訪れた人が木のそばで撮った写真です。新しい順に並んでいます。",
    visitorsEnd: "これまでの写真はすべて見ました。",
    visitorsJustShared: "共有されたばかり",
    visitorsLoading: "写真をさらに読み込んでいます",
    feedNav: "フィード",
    feedIntro: "みんなが追加した木と撮った写真。",
    feedEveryone: "すべて",
    feedFollowingChip: "フォロー中",
    feedNear: "この近く",
    feedShowGrid: "グリッドで表示",
    feedShowOne: "1枚ずつ表示",
    feedAddedTree: "新しい木を追加しました",
    feedPhotographed: "木を撮影しました",
    feedFirstFind: "初発見",
    feedPeopleH: "知り合いかも",
    feedFindPeople: "ユーザーを探す",
    feedFollow: "フォロー",
    feedJoinH: "木を見つける人をフォロー",
    feedSignIn: "ログイン",
    feedTreesOne: "1本の木を撮影",
    feedTreesMany: "{n}本の木を撮影",
    feedNotNow: "今はしない",
    feedEmptyAll: "まだ新しい投稿はありません。",
    feedEmptyFollowing: "フォロー中の人はまだ何も追加していません。",
    feedEmptyNoOne: "人をフォローすると、その人が追加した木がここに表示されます。",
    feedEmptyNear: "100 km以内にはまだ新しい投稿はありません。",
    feedLocationOff: "位置情報をオンにすると、100 km以内に追加された木が表示されます。",
    feedEnd: "これまでの投稿はすべて見ました。",
    feedLoadFailed: "フィードを読み込めませんでした。少し待ってからもう一度お試しください。",
    gettingThere: "行き方",
    readLess: "閉じる",
    noPhotoAsk: "ここに来たことがありますか？あなたの写真がこのページの最初の一枚になります。",
    notesHeading: "ここを訪れた人から",
    notesNone: "この木について書いた人はまだいません。",
    noteTranslate: "翻訳",
    notesBorrowed: "近くの{tree}に、訪れた人がこんなメモを残しています：",
    notesEmptyTitle: "まだメモはありません",
    emptyPlaceTitle: "{place}にはまだ木が登録されていません",
    emptyHereTitle: "ここにはまだ木が登録されていません",
    emptyPlaceAsk: "この辺りで古い木をご存じですか？最初の1本を追加しましょう。",
    addTree: "木を追加",
    knowCloserTree: "もっと近くに特別な木を知っていますか？",
    placeOnMap: "地図で見る",
    nearestTree: "いちばん近い木",
    kmFrom: "{place}から{km} km",
    searchNoMatch: "「{q}」に一致するものはありません。綴りを確認するか、近くの町名で検索してください。",
    searchRecent: "最近の検索",
    searchClearAll: "すべてクリア",
    searchPeople: "ユーザー",
    searchClear: "検索をクリア",
    searchPlaces: "場所",
    searchTrees: "木",
    searchNearYou: "この近く",
    searchNearMe: "現在地の近くの木",
    searchNearMeSub: "現在地で地図を開く",
    searchStart: "まずはここから",
    searchOneTree: "{n}本",
    searchNTrees: "{n}本",
    searchNCities: "{n}都市",
    searchNPlaces: "{n}か所",
    searchNMapped: "地図に{n}本",
    searchRemoveRecent: "{name}を履歴から削除",
    notesEmptyAsk: "この木を訪れましたか？次に訪れる人にメモを残しましょう。",
    noteWrite: "メモを書く",
    noteEditMine: "メモを編集",
    photoAddTitle: "あなたの写真をここに",
    photoAddAsk: "この木を見ましたか？次に訪れる人にその姿を見せてください。",
    seasonsHeading: "四季",
    seasonsTally: (n) => `${n}/4`,
    seasonNames: { spring: "春", summer: "夏", autumn: "秋", winter: "冬" },
    seasonNow: "今",
    seasonsAll: "四季すべての写真があります",
    seasonAddAria: (s) => `${s}の写真を追加`,
    noteAsk: "次に訪れる人にメモを残す",
    noteSheetTitle: "次に訪れる人へのメモ",
    notePlaceholder: "何を伝えますか？どこから見るか、いつ来るか、気づいたこと。",
    noteExamples: "例：「北側から午後4時ごろ、日が差すときがいちばんきれいです」「この広場には1755年まで教会がありました」",
    noteShownAs: (name) => `${name}として表示されます。`,
    noteShownAnon: "「訪問者」として表示されます。",
    noteAdd: "メモを追加",
    noteSave: "メモを保存",
    noteDelete: "メモを削除",
    noteSaving: "保存中…",
    noteFailed: "送信できませんでした。しばらくしてからもう一度お試しください。",
    noteSignIn: "メモを書くにはログインしてください。",
    noteYours: "あなたのメモ",
    noteVisitor: "訪問者",
    homeShelfMeta: (n, country) => `${n}本 \u00b7 ${country}`,
    citiesCrumb: "都市一覧",
    citiesTitle: "地図に載せたすべての都市",
    citiesHeading: "地図に載せたすべての都市",
    citiesLead: (c, t) => `${c}都市、${t}本。`,
    citiesDescription: "地図に載せたすべての都市を国別に。各都市の古木と名木を、裏づけを取ったうえで、その由来と正確な場所とともに紹介します。",
    exploreTitle: "古木の地図：見に行く価値のある木を一枚の地図に",
    exploreDescription: "裏づけを取った古木と名木をすべて載せた地図です。ピンの一つひとつが、足を運んで見上げる価値のある木です。",
    exploreHeading: "古木の地図",
    exploreHeadLead: "古木の{c}",
    exploreHeadWord: "地図",
    mapPill: "地図",
    exploreNote: "どのピンも、歩いて見に行く価値のある木です。近くの一本も、これから行く街の一本も探せます。",
    homeTitle: "Ancient Trees：近くの古木と名木を地図で",
    homeDescription: "身のまわりにある古木と名木を探せます。どれも由来と出典、正確な場所、いまいる場所からの行き方をつけています。",
    homeHeroLead: "どこにいても、",
    homeHeroEm: "歩いて会いに行く価値のある木を。",
    homeSub: "外を歩くのが好きな人のためにつくりました。近くの古木や名木を見つけ、午後のうちに何本かを回り、それぞれの由来を読み、訪れた木をチェックしていけます。",
    homeFindH: "いまいる場所のすぐ近くの木。",
    homeFindBody: "\u3044\u307e\u7acb\u3063\u3066\u3044\u308b\u5834\u6240\u306b\u3044\u3061\u3070\u3093\u8fd1\u3044\u53e4\u6728\u3084\u540d\u6728\u304c\u3001\u5f92\u6b69\u306e\u6240\u8981\u6642\u9593\u3068\u6700\u5bc4\u308a\u306e\u4e00\u672c\u307e\u3067\u306e\u9053\u9806\u3068\u4e00\u7dd2\u306b\u8868\u793a\u3055\u308c\u307e\u3059\u3002",
    homeWalkH: "見る価値のある木をつないだ道。",
    homeWalkBody: "\u9078\u3073\u629c\u3044\u305f\u6728\u3092\u3001\u5348\u5f8c\u306e\u3046\u3061\u306b\u6b69\u3051\u308b\u4e00\u672c\u306e\u6563\u6b69\u9053\u306b\u3064\u306a\u3044\u3067\u3044\u307e\u3059\u3002\u305d\u308c\u305e\u308c\u306b\u7531\u6765\u3068\u3001\u3044\u3061\u3070\u3093\u898b\u3054\u308d\u306b\u306a\u308b\u6708\u3092\u3064\u3051\u3066\u3044\u307e\u3059\u3002",
    homeCollectH: "訪れた木をチェックする。",
    homeCollectBody: "\u6728\u306e\u524d\u306b\u7acb\u3063\u305f\u3089\u30c1\u30a7\u30c3\u30af\u3092\u5165\u308c\u3066\u3001\u6728\u3001\u8857\u3001\u6a39\u7a2e\u306e\u30b3\u30ec\u30af\u30b7\u30e7\u30f3\u304c\u5897\u3048\u3066\u3044\u304f\u306e\u3092\u773a\u3081\u3066\u304f\u3060\u3055\u3044\u3002\u73cd\u3057\u3044\u6728\u3084\u53e4\u3044\u6728\u307b\u3069\u91cd\u304f\u6570\u3048\u307e\u3059\u3002",
    homeDirectoryH: "世界中の古木",
    homeMission: "世界中の名木を地図にしていきます。力を貸してもらえると助かります。いい木を知っている方、街ごと地図にしたい方は、",
    homeMissionLink: "お知らせください",
    mapFilterGroup: "地図をしぼり込む",
    mapFilterFav: "行きたい木",
    wantAdded: "「行きたい木」に追加しました",
    wantRemoved: "「行きたい木」から外しました",
    wantView: "見る",
    wantUndo: "元に戻す",
    mapFilterMine: "集めた木",
    mapFilterSpecies: "樹種",
    speciesSearchPrompt: "どんな木ですか？",
    anySpecies: "すべての樹種",
    speciesNoMatch: "その名前の樹種はありません。",
    mapFilterFree: "入場無料",
    treeLabels: {
      "Youngest tree": "最も若い木",
      "Urban curiosity": "街の変わり種",
      "Continuously renewed": "更新され続けている",
      "Young regrowth": "若い萌芽",
      "Deliberately planted, not inherited": "受け継いだのではなく植えられた",
      "Young replacement": "若い後継",
      "Ensemble": "木立",
      "Recent planting, ancient provenance": "植えたのは最近、血筋は古い",
    },
    metaLead: (sp, age, where, size) => {
      const m = size?.girth ? `幹回り約${size.girth}mの`
        : size?.height ? `高さ約${size.height}mの` : "";
      return sp && age ? `${where}にある樹齢約${age}年の${sp}。`
        : sp && m ? `${where}にある${m}${sp}。`
        : sp ? `${where}にある${sp}。`
        : age ? `${where}にある樹齢約${age}年の木。`
        : m ? `${where}にある${m}木。` : `${where}にある巨木。`;
    },
    distanceAway: (d) => `${d}\u5148`,
    labelSpecies: "樹種",
    labelRegister: "公式登録",
    labelGirth: "幹回り",
    labelHeight: "高さ",
    collectShort: "集める",
    treesIn: (p) => `${p}の木`,
    notesAll: (n) => `${n}件のメモをすべて見る`,
    labelAge: "推定樹齢",
    labelLocation: "場所",
    labelAccess: "見学",
    labelGettingThere: "行き方",
    factAge: "樹齢",
    factPin: "位置",
    factYearsOld: "樹齢",
    locApprox: "おおよその位置です。",
    ticketNeeded: "この木を見るにはチケットが必要です",
    pinExact: "正確",
    pinApproximate: "おおよそ",
    discoverMore: "もっと見る",
    sourcesHeading: "出典",
    sourcesLine: "ストーリーは、下記の出典と訪れた方々からの情報をもとにAIが書いています。",
    howWeCheck: "木の選び方と確認の方法",
    takeMeThere: "ここへ行く",
    droppedPin: "ドロップされたピン",
    droppedAdd: "ここに木を追加",
    droppedDirections: "経路",
    showOnMap: "地図で見る",
    showPhoto: "写真を見る",
    openFullMap: "大きな地図で見る",
    dirTitle: "経路を開くアプリ",
    noPhotoYet: "まだ写真がありません",
    pinShowUs: "正しい場所を教えてください",
    pinTitle: "本当はどこにありますか？",
    pinHelp: "ピンが木の上に来るまで地図を動かしてください。",
    pinZoom: "好きなだけ拡大できます。ピンを動かすと送信できます。",
    pinMoved: (m) => `登録されている位置から${m} m離れています。`,
    pinSend: "木はここにあります",
    pinSending: "送信中",
    pinDone: "確認してピンを移動します。",
    pinFailed: "送信できませんでした。少し経ってからもう一度お試しください。",
    pinNeedsAccount: "アカウントがあれば送信でき、あなたの修正で何が変わったかも確認できます。",
    cancel: "キャンセル",
    appleMaps: "Apple マップ",
    goBack: "戻る",
    chipOldest: "最古の木",
    googleMaps: "Google マップ",
    seenIt: "この木を集める",
    worthItAsk: (n) => `はい、${n}は訪れる価値がありました`,
    worthItDone: (n) => `${n}に「訪れる価値あり」と評価しました。タップで取り消し`,
    seenItDone: "集めた木",
    collectTitle: (n) => `${n}を集める`,
    collectLead: "写真を撮って、あなたの木に加えましょう。",
    collectPhoto: "写真を選ぶ",
    collectCamera: "写真を撮る",
    collectLibrary: "写真から選ぶ",
    collectNoPhoto: "写真なしで集める",
    collectedTitle: (n) => `${n}を集めました`,
    collectedOn: (d) => `${d}`,
    uncollect: "集めた木から外す",
    uncollected: "集めた木から外しました",
    uncollectQ: (n) => `${n}を集めた木から外しますか？`,
    uncollectBody: "この木の写真は保存されたままです。もう一度集めるまで、あなたの木には表示されません。",
    uncollectYes: "外す",
    keepIt: "そのままにする",
    nearbyTrees: "近くの木",
    somethingWrong: "ここに問題がある",
    suggestAnother: "別の木を教える",
    share: "共有",
    shareCopied: "リンクをコピーしました",
    correctDetail: "このページの情報を直す",
    worthVote: (n) => `${n}は訪れる価値がありました`,
    worthReport: "問題がある",
    worthWhatsWrong: "何が問題ですか",
    worthDead: "枯れた・なくなった",
    worthDeadQ: "そこで何を見ましたか（任意）",
    worthDeadPh: "切り株、倒れた幹、何もなかったなど。行った時期も",
    worthWrongLoc: "位置が違う",
    worthWrongLocQ: "本当はどこにありますか（任意）",
    worthWrongLocPh: "交差点、目印、または地図のピン",
    worthWhichTree: "どの木かわからなかった",
    worthWhichTreeQ: "どの木を見ましたか（任意）",
    worthWhichTreePh: "太いほうの幹、道に近いほう、ベンチのそば",
    worthCouldNotReach: "たどり着けなかった",
    worthCouldNotReachQ: "行けなかった理由（任意）",
    worthCouldNotReachPh: "施錠された門、柵、開園時間、私有地",
    worthTwice: "地図に二重に載っている",
    worthTwiceQ: "どの木と同じですか（任意）",
    worthTwicePh: "その木の名前、またはもう一方のピンの場所",
    worthSomethingElse: "その他",
    worthMine: "ここの写真は私が撮ったものです",
    worthSomethingElseQ: "一行で教えてください",
    worthSomethingElsePh: "間違っている点、または足りない点",
    worthThanks: "ありがとうございます。確認します。",
    worthThanksDetail: "ありがとうございます。助かります。",
    worthDetailLabel: "確認の手がかりになることはありますか（任意）",
    worthSend: "送信",
    actions: "操作",
    unknownAge: "樹齢不明",
    approxLocationChip: "位置は目安",
    noPhotoLicence: "\u3053\u306e\u6728\u306e\u5199\u771f\u306f\u307e\u3060\u3042\u308a\u307e\u305b\u3093\u3002",
    addPhotoBtn: "写真を追加",
    addPhotoBtnQuiet: "自分の写真を追加",
    photoCanGoHere: "ご自身で撮った写真があれば、ここに載せられます。",
    addPhotoSignIn: "写真を追加するにはログインしてください。",
    addPhotoSending: "送信中…",
    addPhotoBadFile: "その画像を読み込めませんでした。別の画像でお試しください。",
    addPhotoThanks: "ありがとうございます。掲載前にすべての写真を確認し、その後どうなったかをお知らせします。",
    addPhotoFailed: "送信できませんでした。少し経ってからもう一度お試しください。",
    addPhotoWaiting: "送信済み",
    dayTripAway: "日帰りで行ける木",
    dayTripWhere: (place, km, dir) => `${place}（中心から${({"north": "北", "north-east": "北東", "east": "東", "south-east": "南東", "south": "南", "south-west": "南西", "west": "西", "north-west": "北西"} as Record<string, string>)[dir] ?? dir}へ${km}km）`,
    addPhotoOnPage: "あなたの写真がこのページに載っています",
    yourPhoto: "あなたの写真",
    yourPhotos: "あなたの写真",
    photoMore: "その他",
    ownPhotoTitle: "この写真はご自身で撮影しましたか？",
    ownPhotoBody: "スクリーンショットのようです。掲載できるのは、ご自身で撮影した写真だけです。",
    ownPhotoYes: "はい、自分で撮りました",
    ownPhotoNo: "いいえ",
    photoDeleteTitle: "この写真を削除しますか？",
    photoDeleteBody: "あなたの木から外れます。すでに木のページに載っている場合は、そのまま残ります。",
    photoDeleteBtn: "写真を削除",
    photoDeleted: "写真を削除しました",
    addPhotoSeeMine: "アカウントで見る",
    addPhotoShare: "写真を共有する",
    sharePhotoText: (tree, city) => `${city}にある${tree}の写真をAncient Treesに載せました。`,
    shareAddedText: "この木を地図に載せました。",
    havePhotographed: "この木を撮影しましたか？",
    havePhotographedLine: "上の写真より良く撮れていれば、それに差し替えるか、並べて掲載します。",
    goNote: "上のボタンを押すと、地図アプリで経路が開きます。",
    approxNote: "\u3053\u306e\u76ee\u5370\u304c\u793a\u3059\u306e\u306f\u6728\u305d\u306e\u3082\u306e\u3067\u306f\u306a\u304f\u3001\u304a\u304a\u3088\u305d\u306e\u5834\u6240\u3067\u3059\u3002\u3053\u306e\u3042\u305f\u308a\u3092\u63a2\u3057\u3066\u307f\u3066\u304f\u3060\u3055\u3044\u3002",
    knowExactly: "正確な場所をご存じですか？",
    couldUseHelp: "ご協力をお願いします。",
    researchedRemotely: "\u3053\u306e\u6728\u3092\u77e5\u3063\u3066\u3044\u308b\u306a\u3089\u3001\u9593\u9055\u3063\u3066\u3044\u308b\u70b9\u3084\u8db3\u308a\u306a\u3044\u70b9\u3092\u6559\u3048\u3066\u304f\u3060\u3055\u3044\u3002",
    knowMoreThanUs: "この木に詳しいですか？",
    ifOlderTree: (c) => `${c}にもっと古い木があれば、またはここに誤りがあれば、教えてください。修正します。`,
    home: "\u30db\u30fc\u30e0",
    backToTrees: (n) => `\u2190 ${n}本の木`,
    treesOnMap: (n) => `\u5730\u56f3\u4e0a\u306e${n}\u672c`,
    heading: (c) => `${c}の古木`,
    readMore: "\u7d9a\u304d\u3092\u8aad\u3080",
    visitedOf: (n, city) => `${city}\u3067\u8a2a\u308c\u305f\u6570`,
    seeCollection: "\u30b3\u30ec\u30af\u30b7\u30e7\u30f3\u3092\u3059\u3079\u3066\u898b\u308b",
    mappingAll: "世界中の貴重な木を地図にしています。",
    missingOrWrong: (city) => `${city}で抜けている木をご存じですか？誤りを見つけましたか？`,
    tellUs: "\u304a\u77e5\u3089\u305b\u304f\u3060\u3055\u3044",
    faqHeading: "\u3088\u304f\u3042\u308b\u8cea\u554f",
    moreOnOldest: "最も古い木について",
    nearbyCities: "近くの都市の古木",
    allCities: "地図上のすべての都市",
    oldestQuestion: (city) => `${city}で最も古い木はどれですか？`,
    fullAnswer: "地図と行き方つきの詳しい答えです。",
    suggestTree: "このリストに加えたい木をご存じですか？",
    sendIt: "\u304a\u9001\u308a\u304f\u3060\u3055\u3044",
    walkRoutes: "\u5f92\u6b69\u30eb\u30fc\u30c8",
    inTheApp: "\u30a2\u30d7\u30ea\u3067",
    appPitchTreeTitle: "訪れた木を集める",
    appPitchTreeBody: "アプリでは、この木にチェックを入れ、ほかの木も巡る散歩を見つけ、街ごとに増えていくコレクションを眺められます。",
    appPitchCityTitle: "アプリを持って歩く",
    appPitchCityBody: "アプリでは、これらの木を巡る散歩コースをたどり、見たい木を保存し、訪れた木にチェックを入れられます。",
    appPitchCityBodyNoWalks: "アプリでは、見たい木を保存し、訪れた木にチェックを入れられます。",
    getTheApp: "アプリを入手",
    whereAmI: "\u73fe\u5728\u5730",
    cardMore: "\u8a73\u3057\u304f\u898b\u308b\u30fb\u884c\u304d\u65b9 \u2192",
    cardSave: "\u4fdd\u5b58",
    cardSaved: "\u4fdd\u5b58\u6e08\u307f",
    noteLike: "このメモにハートを付ける",
    noteLiked: "ハートを付けました",
    photoLike: "この写真にハートを付ける",
    photoLiked: "ハートを付けました",
    worthTheVisit: "訪れる価値あり",
    photoHeartsOne: "ハート1件",
    photoHeartsMany: "ハート{n}件",
    photoHeartsWho: "ハートを付けた人を見る",
    activityIntro: "あなたの写真へのハートと新しいフォロワー",
    activityEmpty: "まだありません。誰かがあなたの写真にハートを付けたり、あなたをフォローしたりすると、ここに表示されます。",
    activityOne: "{a}さんが{t}の写真にハートを付けました。",
    activityTwo: "{a}さんと{b}さんが{t}の写真にハートを付けました。",
    activityMore: "{a}さんと他{n}人が{t}の写真にハートを付けました。",
    activityNew: "新着",
    activityEarlier: "以前",
    activityFollow: "{a}さんがあなたをフォローしました。",
    activityFollowBack: "フォローバック",
    activityFollowing: "フォロー中",
    walkMoreTrees: (c) => `${c}のほかの木をめぐる`,
    whatElseStands: (c) => `${c}にほかにどんな木があるかは、こちら：`,
    allTreesLink: (n, c) => `${c}の古木${n}本`,
    orDiscover: "\u307e\u305f\u306f",
    whichIsOldest: (c) => `${c}で最も古い木`,
    moreTrees: "ほかの木",
    oldestTreeCrumb: "最も古い木",
    fullStory: "この木の詳しい物語",
    cityHasMore: (c) => `${c}には、訪れる価値のある木がまだあります：`,
    sentenceEnd: "\u3002",
    photoCredit: (credit) => `\u5199\u771f\uff1a${credit}`,
    ambassadorRole: (place) => `${place}のアンバサダー`,
    peopleSuggested: "おすすめ",
    peoplePhotographed: (n, place) => `${place}で${n}本の木を撮影`,
    peoplePhotographedAny: (n) => `${n}本の木を撮影`,
    ageYears: (n) => `${n}年`,
    seenChip: "集めた",
    seasonChip: { bloom: "開花中", autumn: "紅葉", fruit: "実り", leaves: "新緑", catkins: "尾状花序", winter: "冬の樹形", peak: "見頃" },
    ambassadorBecomeThe: (place) => `${place}のアンバサダーになる`,
    ambassadorBecomeA: (place) => `${place}のアンバサダーに加わる`,
    ambassadorOf: (place) => `${place}のアンバサダー`,
    ambassadorBecomeOneToo: "あなたも加わる",
    ambassadorApplied: "申請を送信しました。",
    ambassadorAskTitle: (place) => `${place}のアンバサダーになりますか？`,
    ambassadorJoinTitle: (place) => `${place}のアンバサダーになりますか？`,
    ambassadorsLabel: "アンバサダー",
    ambassadorAskBody: "\u30a2\u30f3\u30d0\u30b5\u30c0\u30fc\u306f\u3001\u3053\u306e\u5834\u6240\u306e\u6728\u3092\u6b63\u3057\u304f\u4f1d\u3048\u308b\u624b\u52a9\u3051\u3092\u3057\u3066\u304f\u308c\u307e\u3059\u3002",
    ambassadorAskPoints: ["木の写真を追加する", "情報を確かめ、足りない木を教える", "木をめぐる散歩コースづくりを手伝う"],
    ambassadorAskSend: "応募する",
    ambassadorNotNow: "今はしない",
    ambassadorSentTitle: "申請を送信しました",
    ambassadorSentBody: "リストについていくつか質問をメールでお送りします。",
    ambassadorWriteTo: (email) => `${email}宛てにご連絡します。`,
    ambassadorDone: "完了",
    plusRowTitle: "Ancient Trees Plus",
    plusRow: "Ancient Trees Plus づくりに協力する",
    highlights: "注目の木",
    allTrees: (n) => (n === 1 ? "1本の木" : `${n}本の木すべて`),
    treesInView: (n) => (`${n}本の木`),
    zoomForMore: "拡大すると残りの木が表示されます",
    readInApp: "アプリでこの木の物語を読む",
    plusAskBody: "Ancient Trees を持続可能なプラットフォームにするために、Plus を準備しています。まだできないことで、できるようになってほしいことは何ですか？",
    plusIdeaPh: "こんなことができたら…",
    plusNext: "次へ",
    plusSkip: "スキップ",
    plusChoiceTitle: "いちばん欲しいのはどれですか？",
    plusPickTwo: "2つまで選べます。",
    plusOptions: { walks: "街歩きにおすすめの木めぐりコース", offline: "オフライン地図のダウンロード", season: "木の見頃のお知らせ", log: "集めた木をもっと詳しく記録" },
    plusOther: "その他",
    plusOtherPh: "どんな機能がほしいですか？",
    plusSend: "送信",
    plusThanksTitle: "ありがとうございます",
    plusThanksBody: "準備ができたらお知らせしましょうか？",
    plusTellMe: "お知らせを受け取る",
    plusNoThanks: "結構です",
    plusOnListTitle: "リストに登録されました",
    plusDone: "完了",
    photoOpen: "写真を開く",
    photoPrev: "前の写真",
    photoNext: "次の写真",
    photoNumber: (n, total) => `写真 ${n}/${total}`,
    appStoreBadge: "App StoreでAncient Treesを入手",
    openInApp: "アプリで開く",
    androidTitle: "Android版を開発中です",
    androidNote: "Android版はまだありません。メールアドレスを残していただければ、公開日にお知らせします。",
    emailLabel: "メールアドレス",
    notifyMe: "お知らせを受け取る",
    waitlistSent: "\u30ea\u30b9\u30c8\u306b\u767b\u9332\u3055\u308c\u307e\u3057\u305f\u3002Android\u7248\u304c\u51fa\u305f\u3089\u304a\u77e5\u3089\u305b\u3057\u307e\u3059\u3002",
    scanToOpen: "スマートフォンでスキャンすると、そちらで開けます。",
    photoClose: "閉じる",
    photoFull: "原寸で見る",
    etEdit: "木を編集",
    etSuggest: "修正を提案",
    etMore: "その他",
    etSave: "保存",
    etSend: "送信",
    etPhotos: "写真",
    etAdd: "追加",
    etWhere: "木のある場所",
    etYourPin: "あなたのピン",
    etMovePin: "ピンを動かす",
    etPinHint: "ピンが木の上に来るまで地図を動かしてください。",
    etPinDone: "完了",
    etAbout: "この木について",
    etName: "名前",
    etNamePh: "何と呼んでいますか？",
    etSpecies: "樹種",
    etSpeciesPh: "まだわからない",
    etAge: "おおよその樹齢",
    etAgePh: "樹齢はどれくらいですか？",
    etGirth: "胸の高さの幹回り",
    etGirthPh: "メートルで。ひと抱えは約1.5 mです。",
    etHeightPh: "メートルで、おおよそ",
    factsHint: "わかることを追加、または修正してください。確認してからページに載せます。",
    etDescription: "説明",
    etNote: "この木の特別なところ",
    etNotePh: "物語、見たこと、歩いて行く価値がある理由",
    etNoteHint: "あなたの言葉はプロフィール名とともに木のページに表示されます。",
    etRemove: "この木を削除",
    etRemoveBody: "写真も一緒に削除されます。すでに送っていただいたものは、こちらで保管します。",
    etRemoveYes: "削除",
    etKeepIt: "残す",
    etDiscardTitle: "変更を破棄しますか？",
    etDiscard: "破棄",
    etKeepEditing: "編集を続ける",
    etTakenIn: "撮影月",
    etDeletePhoto: "写真を削除",
    etPhotoDeleteBody: "あなたの木から外れます。すでに木のページに載っている場合は、そのまま残ります。",
    etPendingOwn: "変更は承認待ちです",
    etPendingOwnSub: "承認されると木のページに表示されます。",
    etPendingSuggest: "提案は承認待ちです",
    etPendingSuggestSub: "承認されると木のページに表示されます。",
    etThanks: "ありがとうございます。確認します。",
    etFailed: "送信できませんでした。少し待ってからもう一度お試しください。",
    etRemoveTitle: (n) => `${n}をあなたの木から外しますか？`,
  },
};

/** Chrome strings for `lang`, English wherever that language has no entry. */
export function ui(lang: string): UIStrings {
  return { ...EN, ...(TABLE[lang] ?? {}) };
}

/** The autonym: each language's name written in that language.
 *
 * Was a link phrase ("en espa\u00f1ol", "in het Nederlands") for the sentence
 * this replaces. A picker wants bare names, which is what AllTrails and komoot
 * both show, and which is why a list of them does not read as mixed language:
 * "English \u00b7 Deutsch \u00b7 \u65e5\u672c\u8a9e" is a set of labels, not prose. */
export const LANG_NAME: Record<string, string> = {
  en: "English",
  es: "Espa\u00f1ol",
  it: "Italiano",
  nl: "Nederlands",
  de: "Deutsch",
  pt: "Portugu\u00eas",
  fr: "Fran\u00e7ais",
  ja: "\u65e5\u672c\u8a9e",
};

/** Reciprocal hreflang link tags for a page that exists in English and in
 * `lang`. x-default points at English, the language most of our audience
 * searches in. Both pages must emit the same pair, or Google ignores the
 * annotation entirely: hreflang is only honoured when it is reciprocal. */
export function hreflangLinks(lang: string, enPath: string, langPath: string): string {
  return hreflangSet(enPath, { [lang]: langPath });
}

/** Every language that has an overlay for this city. */
export function languagesForCity(slug: string): string[] {
  return translatedLanguages()
    .filter((l) => fs.existsSync(path.join(DATA, "i18n", l, `${slug}.json`)) && overlayBuilt(l, slug))
    .sort();
}

/** Reciprocal hreflang for the WHOLE set of variants of one page.
 *
 * The single-alternate version this replaces was correct for exactly as long
 * as there was one translated language. hreflang is only honoured when the
 * annotation is reciprocal AND complete: every variant must list every other
 * variant, itself included. With Spanish alone, "English plus Spanish plus
 * x-default" satisfied that. The moment a city exists in two languages, a
 * page emitting only itself and English describes a set that the other
 * variant contradicts, and Google drops the whole annotation rather than
 * guessing, which is worse than having none.
 *
 * That is not hypothetical at seven languages: Brussels is a Dutch and a
 * French city, Barcelona a Spanish and arguably an Italian-market one. Fixed
 * before the first of them ships rather than after, because a broken
 * annotation is invisible from our side and only shows up as pages quietly
 * not ranking in their own language.
 *
 * `variants` maps language code to that language's path for this same page.
 * The self-referencing tag is included by construction, since the page's own
 * language is one of the keys.
 */
export function hreflangSet(enPath: string, variants: Record<string, string>): string {
  const out = [`<link rel="alternate" hreflang="en" href="${BASE_URL}${enPath}">`];
  for (const lang of Object.keys(variants).sort()) {
    out.push(`<link rel="alternate" hreflang="${lang}" href="${BASE_URL}${variants[lang]}">`);
  }
  out.push(`<link rel="alternate" hreflang="x-default" href="${BASE_URL}${enPath}">`);
  return out.join("\n");
}

/** The full hreflang block for a city page, tree page or question page,
 * covering every language that actually has an overlay for that city. `kind`
 * decides the path shape; the question page is the one whose last segment
 * differs per language, which is why QUESTION_SLUG is consulted here rather
 * than at each call site. */
/** A translated page's own path, converted back to its English one.
 *
 * Stripping the /[lang] prefix is not enough and that cost a build to learn.
 * The question page's last segment is localised on purpose (Contract J: the
 * URL carries the phrase people actually search), so /de/aachen/aeltester-baum
 * strips to /aachen/aeltester-baum, which is not an English path at all. The
 * language picker then pasted the German slug into all seven URLs and qa found
 * 29,686 dead links.
 *
 * Tree and city slugs are identical across languages by design, so the
 * question slug is the only segment that needs translating back. */
export function toEnglishPath(pathname: string, lang: string): string {
  const clean = (pathname.replace(/\/index\.html$/, "").replace(/\.html$/, "") || "/");
  if (lang === "en") return clean;
  const stripped = clean.replace(new RegExp(`^/${lang}(?=/|$)`), "") || "/";
  const seg = stripped.split("/").filter(Boolean);
  if (seg.length === 2 && seg[1] === (QUESTION_SLUG[lang] ?? "")) {
    return `/${seg[0]}/oldest-tree`;
  }
  return stripped;
}

/** Which page types exist under /[lang]/. The single place that knows.
 *
 * Future-proofing, 2026-09-17: when a new page type ships in the seven
 * languages, it is added HERE and the language picker starts offering it on
 * every one of those pages at once. Nothing else needs touching, and no page
 * has to remember whether it has translations.
 *
 * "city" covers a city, its trees and its question page, which is why it is
 * matched last: those paths are one and two segments deep and would otherwise
 * swallow every standing page above them. */
const TRANSLATED_STANDING = new Set(["/", "/cities", "/explore"]);

/** Where this page lives in every language, for the PICKER.
 *
 * Deliberately NOT the same function as hreflangForCity, and the difference is
 * the point. hreflang advertises real translations to Google, so it lists only
 * the languages with an overlay. The picker offers a HUMAN every URL they can
 * actually reach, and since 2026-09-17 that is all seven everywhere, because
 * an untranslated page still renders with the frame in their language. Merging
 * the two would either hide reachable pages from readers or tell Google a
 * fallback is a translation, and both are wrong.
 *
 * Returns an empty object for a page type that has no translated route yet, so
 * the picker simply does not render there rather than offering a 404.
 */
export function pathInEveryLanguage(enPath: string): Record<string, string> {
  const clean = ("/" + enPath.replace(/^\/+|\/+$/g, "")).replace(/\/+/g, "/");
  const langs = translatedLanguages();
  const out: Record<string, string> = {};

  if (TRANSLATED_STANDING.has(clean)) {
    // The homepage is the one member whose clean path IS "/", so appending it
    // would give "/es/" where every other link on the site is written without
    // a trailing slash. qa.py resolves links literally, so the shapes match.
    for (const l of langs) out[l] = clean === "/" ? `/${l}` : `/${l}${clean}`;
    return out;
  }

  const seg = clean.split("/").filter(Boolean);
  if (seg.length === 1 || seg.length === 2) {
    const [slug, leafSeg] = seg;
    const leaf = leafSeg;
    // A one-segment path is only a city if we publish one by that name; this is
    // what keeps /privacy and /sponsor out without naming them.
    if (!fs.existsSync(path.join(DATA, "cities", `${slug}.json`))) return {};
    // A city, tree or question page exists only where the city is genuinely
    // translated: the tree fallbacks went on 2026-09-17 and the city and
    // question fallbacks on 2026-10-09. Offering a language whose page was
    // just deleted is how the picker produced 48,629 dead links, so the one
    // question asked here is whether an overlay exists.
    const usable = languagesForCity(slug);
    for (const l of usable) {
      out[l] = !leaf
        ? `/${l}/${slug}`
        : leaf === "oldest-tree"
          ? `/${l}/${slug}/${QUESTION_SLUG[l] ?? "oldest-tree"}`
          : `/${l}/${slug}/${leaf}`;
    }
    return out;
  }
  return {};
}

export function hreflangForCity(slug: string, kind: "city" | "question", treeSlug?: string): string {
  const langs = languagesForCity(slug);
  const enPath = kind === "question" ? `/${slug}/oldest-tree` : treeSlug ? `/${slug}/${treeSlug}` : `/${slug}`;
  const variants: Record<string, string> = {};
  for (const l of langs) {
    const path = kind === "question"
      ? `/${l}/${slug}/${QUESTION_SLUG[l] ?? "oldest-tree"}`
      : treeSlug ? `/${l}/${slug}/${treeSlug}` : `/${l}/${slug}`;
    // An alternate on the recovery noindex list is left out (2026-10-22).
    // Google drops a noindexed page from an hreflang cluster anyway and still
    // crawls it as an alternate, so naming it only spends crawl on a page we
    // asked Google not to list; TRANSLATIONS_OUT in scripts/thin_pages.py
    // put every translation there. A page with no indexable alternate carries
    // no block at all: a self-only cluster says nothing.
    if (isNoindexed(path)) continue;
    variants[l] = path;
  }
  return Object.keys(variants).length && !isNoindexed(enPath) ? hreflangSet(enPath, variants) : "";
}

/** getStaticPaths for a language's city pages, shared so the per-language
 * route files stay three lines each and the guards below cannot drift apart.
 *
 * The two throws are the guards Contract J relies on. An overlay missing a
 * tree means the English city grew past its translation, and a page silently
 * falling back to an English story would read as sloppiness rather than as
 * the gap it is. The intro word count is Contract C, checked here because a
 * translated intro is written by hand and nothing else would catch it.
 */

/** Languages that do not put spaces between words, so a whitespace token count
 * measures nothing in them and the bars are expressed in characters instead.
 *
 * This lives here, exported, because the first version of it did not: the
 * story bar knew about Japanese and the intro bar did not, and the build died
 * on "ja/tokyo: intro is 1 words". Two checks that must agree, written twice,
 * disagreed within the hour. */
export const UNSPACED = new Set(["ja", "zh", "ko"]);

/** Length of a piece of prose in the unit its language is measured in. */
export function proseLength(text: string, lang: string): number {
  return UNSPACED.has(lang) ? text.length : text.split(/\s+/).filter(Boolean).length;
}

/** The intro bar: 60-100 words, or 150-250 characters where words are not
 * separable. Same intent, different unit. */
export function introBar(lang: string): [number, number] {
  return UNSPACED.has(lang) ? [150, 250] : [60, 100];
}

/** The story bar: 8-250 words, or 15-600 characters (2026-12-15). */
export function storyBar(lang: string): [number, number] {
  return UNSPACED.has(lang) ? [15, 600] : [8, 250];
}

export async function translatedCityPaths(lang: string, allCities: CityLike[]) {
  return translatedCities(lang).map((slug) => {
    const city = allCities.find((c) => c.id === slug);
    if (!city) throw new Error(`data/i18n/${lang}/${slug}.json has no matching English city file`);
    const tr = cityTranslation(lang, slug)!;
    // The trees the translated page shows (renderableTrees): an app-only tree
    // (lib/app-first, 2026-11-05) is on no page in any language yet, so it
    // needs no overlay entry until a reader adds to it.
    const ids = renderableTrees(city as any).map((t: { id: string }) => t.id);
    for (const id of ids) {
      if (!tr.trees[id]) throw new Error(`${lang}/${slug}: no translation for ${id}; the English city grew past the overlay`);
    }
    const [ilo, ihi] = introBar(lang);
    const iw = proseLength(tr.intro, lang);
    if (iw < ilo || iw > ihi) {
      throw new Error(`${lang}/${slug}: intro is ${iw} ${UNSPACED.has(lang) ? "chars" : "words"}, Contract C requires ${ilo}-${ihi}`);
    }
    return { params: { city: slug }, props: { city, tr } };
  });
}

/** Every city in this language: REAL translations only, since 2026-10-09.
 *
 * The fallback layer of 2026-09-17 (an untranslated city dressed in the
 * reader's language, the English text on a /es/ URL, canonical to English) is
 * gone, on Hidde's "do this" of 2026-10-09. It followed the competitors'
 * whole-site-per-locale convention and it was also 8,025 of the 11,526 pages
 * on the recovery noindex list: seven copies of every English page, which is
 * the scaled shape the September 2026 spam update demoted. Noindex did not
 * make them disappear from Google's crawl, and a noindex beside a canonical to
 * another URL is two instructions on one page. So the pages are not built;
 * every old URL redirects to its English page (redirect-map.ts, hard rule 3),
 * and a city regains its language URL the day a real overlay lands.
 *
 * The chrome keeps the reader's language where a page exists in it (the home,
 * /[lang]/cities, /[lang]/explore, the translated cities) and links an
 * untranslated city at its English URL, exactly as treeHref() has done for
 * tree pages since 2026-09-17. The `fallback` flag stays false everywhere and
 * is kept only so the components need no second edit. */
export async function allCityPathsFor(lang: string, allCities: CityLike[]) {
  const real = await translatedCityPaths(lang, allCities);
  return real.map((r: any) => ({ ...r, props: { ...r.props, fallback: false } }));
}

/** The path a city link takes in this language: the translated page where one
 * exists, the English page otherwise. The one rule for every city link in the
 * translated chrome (cities index, nearby cities, the home), so a removed page
 * can never again leave its links behind (qa found 25,208 dead ones the first
 * time pages went and links stayed, 2026-09-17). */
export function cityHref(lang: string, slug: string): string {
  return lang !== "en" && languagesForCity(slug).includes(lang) ? `/${lang}/${slug}` : `/${slug}`;
}

/** Every tree in this language: real translations, then the rest as fallbacks.
 * Added 2026-09-17 because the city-level fallback alone left 25,208 dead
 * links: a fallback city page links to its trees and its question page, and
 * those did not exist in that language. The convention is a whole site per
 * locale or none of it. */
export async function allTreePathsFor(lang: string, allCities: any[], renderableTrees: any, treeSlugsForCity: any) {
  // Real translations only, on Hidde's call of 2026-09-17 after seeing what the
  // fallback half cost: 21,042 pages that Google is told to ignore, 24 of the
  // 33 minutes a build takes, and the only thing they added was the buttons
  // around an English story being in the reader's language.
  //
  // The 1,106 genuinely translated tree pages are untouched and this grows on
  // its own: translate a city tomorrow and its trees become real translated
  // pages the same day, with no decision to revisit.
  //
  // A city without an overlay therefore links its trees at the ENGLISH URL.
  // treeHref() in TranslatedCityPage and TranslatedTreePage is the one place
  // that decides it, because the first version of this dropped the pages and
  // left the links, and qa found 25,208 dead ones.
  const real = await translatedTreePaths(lang, allCities, renderableTrees, treeSlugsForCity);
  return real.map((r: any) => ({ ...r, props: { ...r.props, fallback: false } }));
}

/** Every question page in this language: real translations only (see allCityPathsFor). */
export async function allQuestionPathsFor(lang: string, allCities: any[], renderableTrees: any) {
  const real = await translatedQuestionPaths(lang, allCities, renderableTrees);
  return real.map((r: any) => ({ ...r, props: { ...r.props, fallback: false } }));
}

export async function translatedTreePaths(lang: string, allCities: any[], renderableTrees: any, treeSlugsForCity: any) {
  const paths: { params: { city: string; tree: string }; props: any }[] = [];
  for (const slug of translatedCities(lang)) {
    const city = allCities.find((c) => c.id === slug);
    if (!city) continue;
    const tr = cityTranslation(lang, slug)!;
    const trees = renderableTrees(city);
    const tslugs = treeSlugsForCity(city);
    for (const tree of trees) {
      const x = tr.trees[tree.id];
      if (!x) throw new Error(`${lang}/${slug}: no translation for ${tree.id}`);
      const [slo, shi] = storyBar(lang);
      const wc = proseLength(x.story, lang);
      if (wc < slo || wc > shi) {
        throw new Error(`${lang}/${slug}/${tslugs[tree.id]}: story is ${wc} ${UNSPACED.has(lang) ? "chars" : "words"}, the bar is ${slo}-${shi} and applies in every language`);
      }
      paths.push({ params: { city: slug, tree: tslugs[tree.id] }, props: { city, tree, x, allTrees: trees, tr } });
    }
  }
  return paths;
}

/** getStaticPaths for a language's question pages.
 *
 * Contract B v1.18 applies in every language: a place with one tree publishes
 * no question page, here for the same reason as in English. No translated
 * city was on one tree the day this was written, so this is a guard against a
 * language overlay outliving the rule rather than a fix for anything live.
 */
export async function translatedQuestionPaths(lang: string, allCities: any[], renderableTrees: any) {
  return translatedCities(lang).flatMap((slug) => {
    const city = allCities.find((c) => c.id === slug);
    if (!city) throw new Error(`data/i18n/${lang}/${slug}.json has no matching English city file`);
    if (!cityHasQuestionPage(renderableTrees(city).length)) return [];
    return [{ params: { city: slug }, props: { city, tr: cityTranslation(lang, slug)! } }];
  });
}
