// Every source the research leans on, read straight off the register files so
// the credits page cannot drift from what was actually imported.
//
// Why this exists (2026-09-03). Forty of the fifty-three registers in
// data/registers/ are published under a licence that obliges attribution, and
// the site named none of them anywhere. That is a debt we owed the moment the
// first one was imported, and the fix is the ordinary one: a credits page,
// generated rather than typed, so importing a register credits it.
//
// Registers do not share a shape and never will (see registers.ts, which makes
// the same point about entries). One is a Dutch municipal GeoJSON, one is a
// Japanese cultural-property CSV, one is a Portuguese WFS, and their wrapper
// keys differ accordingly. So every field here is read by fallback, and a
// register that records no licence at all is thrown rather than published
// silently: the whole point of the page is that the licence is stated.
import fs from "node:fs";
import path from "node:path";
import { DATA } from "./data-dir";

export interface SourceCredit {
  /** The register's own name for itself. */
  name: string;
  /** Who to credit, in their own words where they gave them. */
  attribution: string | null;
  /** The licence exactly as recorded at import time, never paraphrased. */
  licence: string;
  /** Where the data actually came from, so a reader can check us. */
  url: string | null;
  country: string;
  /** How many designated trees the file holds. */
  count: number;
  /** Whether that licence carries a share-alike condition, which changes what
   *  we may do with it rather than only what we must say. */
  shareAlike: boolean;
}

/** A handful of the earliest imports predate the wrapper convention and record
 *  no country. Filling it here rather than rewriting a 16,000-entry file for
 *  one key: the fix is cosmetic and the diff would not be. */
const COUNTRY_BY_FILE: Record<string, string> = {
  "amsterdam-bijzondere-bomen": "Netherlands",
  "ede-monumentale-bomen": "Netherlands",
  "netherlands-lrmb": "Netherlands",
  "portugal-icnf": "Portugal",
  "hongkong-ovt": "Hong Kong",
  "singapore-heritage-trees": "Singapore",
  "portland-heritage-trees": "United States",
  "spokane-heritage-trees": "United States",
  "san-francisco-landmark-trees": "United States",
  "wisconsin-dnr-champion-trees": "United States",
  "massachusetts-dcr-legacy-trees": "United States",
  "quebec-city-arbres-remarquables": "Canada",
};

/** What the page prints for each register. The register file keeps what the
 *  import recorded: layer names, filters, notes to ourselves about the licence.
 *  Those used to go onto the page as they stood ("point-shaped nature
 *  monuments", "verbatim wording as specified above", "filtered to REMARQUABLE
 *  IS NOT NULL"), and Hidde saw them (2026-12-23). Wording a licence
 *  prescribes is kept to the letter; where no attribution is given here the
 *  file's own is printed. qa.py check_every_register_has_a_public_name refuses
 *  a register without a line in this list. */
const PUBLIC_CREDIT: Record<string, { name: string; attribution?: string; licence: string }> = {
  "act-tree-register": { name: "ACT Tree Register", attribution: "© Australian Capital Territory", licence: "CC BY 4.0" },
  "amsterdam-bijzondere-bomen": { name: "Bijzondere bomen, Amsterdam's register of special trees", attribution: "Gemeente Amsterdam", licence: "Amsterdam Maps Data terms of use, open licence" },
  "andalucia-rediam": { name: "Inventario de árboles y arboledas singulares de Andalucía", attribution: "REDIAM, Junta de Andalucía", licence: "CC BY 4.0" },
  "auckland-notable-trees": { name: "Notable Trees, Auckland Unitary Plan", attribution: "Auckland Council", licence: "CC BY 4.0" },
  "azores-aip": { name: "Exemplares Arbóreos, classified trees of the Azores", attribution: "Governo dos Açores, Direção Regional da Cultura / SRAAC, Património Classificado dos Açores", licence: "CC BY 4.0" },
  "balears-arbres-singulars": { name: "Catàleg d'Arbres Singulars", attribution: "Govern de les Illes Balears (SITIBSA)", licence: "CC BY" },
  "ballarat-exceptional-trees": { name: "Exceptional Tree Register, Ballarat", attribution: "City of Ballarat", licence: "CC BY 3.0 AU" },
  "barcelona-ail": { name: "Arbres d'interès local", attribution: "Ajuntament de Barcelona", licence: "CC BY 4.0" },
  "bayern-naturdenkmale": { name: "Naturdenkmale in Bayern", attribution: "Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de", licence: "CC BY 4.0" },
  "berlin-naturdenkmale": { name: "Naturdenkmale in Berlin", attribution: "Land Berlin, Senatsverwaltung für Mobilität, Verkehr, Klimaschutz und Umwelt", licence: "Datenlizenz Deutschland Zero 2.0" },
  "bogota-arbolado-patrimonial": { name: "Arbolado patrimonial de Bogotá, the heritage trees of Bogotá", attribution: "Jardín Botánico de Bogotá José Celestino Mutis", licence: "CC BY 4.0" },
  "bordeaux-metropole-remarquables": { name: "Patrimoine arboré de Bordeaux Métropole", attribution: "Bordeaux Métropole", licence: "Licence Ouverte (Etalab)" },
  "brisbane-significant-landscape-trees": { name: "Significant landscape trees, City Plan 2014", attribution: "Brisbane City Council", licence: "CC BY 4.0" },
  "brussels-arbres-remarquables": { name: "Remarkable trees of Brussels", attribution: "heritage.brussels", licence: "CC BY 4.0" },
  "buenos-aires-arbolado": { name: "Árboles Históricos y Notables and Arbolado en Espacios Verdes, Buenos Aires", attribution: "Gobierno de la Ciudad de Buenos Aires", licence: "CC BY 2.5 AR" },
  "canada-capital-ncc-remarkable-trees": { name: "A Living Legacy: Remarkable Trees of Canada's Capital", attribution: "National Capital Commission / Commission de la capitale nationale", licence: "Open Government Licence - Canada 2.0" },
  "castilla-leon-arboles-notables": { name: "Árboles Notables de Castilla y León", attribution: "Junta de Castilla y León, freely available at https://idecyl.jcyl.es", licence: "Free use with attribution" },
  "christchurch-district-plan-trees": { name: "Significant trees, Christchurch District Plan", attribution: "Christchurch City Council", licence: "CC BY 4.0" },
  "croatia-istria-super-trees": { name: "Catalogue of super-trees in Istria", attribution: "Sladonja, Damijanić, Uzelac and Poljuha, Institute of Agriculture and Tourism, Poreč", licence: "CC BY 4.0" },
  "croatia-spomenici-prirode": { name: "Registar zaštićenih područja, natural monuments of Croatia", licence: "No restrictions stated" },
  "cyprus-forests": { name: "Μεμονωμένα δέντρα μνημεία της φύσης, trees protected as natural monuments", attribution: "Department of Forests, Republic of Cyprus, via data.gov.cy", licence: "CC BY 4.0" },
  "czech-aopk-pamatne-stromy": { name: "Památné stromy, memorial trees of the Czech Republic", attribution: "AOPK ČR, Nature Conservation Agency of the Czech Republic", licence: "CC BY 4.0" },
  "ede-monumentale-bomen": { name: "Overzicht waardevolle en monumentale bomen", attribution: "Gemeente Ede", licence: "Public Domain Mark 1.0" },
  "estonia-eelis-yksikobjektid": { name: "Kaitstavad looduse üksikobjektid, protected natural features of Estonia", licence: "CC BY 4.0" },
  "finland-helsinki-luonnonmuistomerkit": { name: "Luontotietojärjestelmä, Helsinki's nature information system", attribution: "City of Helsinki, City Survey Services", licence: "CC BY 4.0" },
  "flanders-onroerend-erfgoed": { name: "Inventaris Onroerend Erfgoed, heritage trees of Flanders", attribution: "© agentschap Onroerend Erfgoed", licence: "Modellicentie voor gratis hergebruik, and CC BY-SA 4.0" },
  "fribourg-arbres-spectaculaires": { name: "Arbres spectaculaires du canton de Fribourg", attribution: "Etat de Fribourg, Service des forêts et de la nature", licence: "opendata.swiss open use" },
  "geneva-sitg-arbres-remarquables": { name: "Inventaire cantonal des arbres isolés, remarkable trees", attribution: "SITG / Ville de Genève", licence: "SITG open data terms (libre accès)" },
  "graz-naturdenkmale": { name: "Naturdenkmale in Graz", licence: "CC BY 4.0" },
  "hamburg-naturdenkmale": { name: "Naturdenkmale in Hamburg", attribution: "Freie und Hansestadt Hamburg, Behörde für Umwelt und Energie", licence: "Datenlizenz Deutschland Namensnennung 2.0" },
  "haut-rhin-arbres-remarquables": { name: "Arbres remarquables du Haut-Rhin", attribution: "Collectivité européenne d'Alsace, state of 11 January 2016", licence: "Public information, free reuse with source and date (CRPA L. 321-1 and L. 322-1)" },
  "hauts-de-seine-arbres-remarquables": { name: "Arbres remarquables, Hauts-de-Seine", attribution: "Département des Hauts-de-Seine, updated 28 September 2026", licence: "Licence Ouverte (Etalab)" },
  "hawaii-exceptional-trees": { name: "Exceptional Trees of Hawaii", attribution: "City and County of Honolulu, Department of Parks and Recreation", licence: "CC0 1.0" },
  "hobart-significant-trees": { name: "Significant Tree Register, Hobart", attribution: "City of Hobart", licence: "CC BY 4.0" },
  "hongkong-ovt": { name: "Register of Old and Valuable Trees and Stonewall Trees", licence: "DATA.GOV.HK Terms and Conditions of Use" },
  "ille-et-vilaine-mce-arbres-remarquables": { name: "Inventaire des arbres remarquables de Bretagne", attribution: "Mce and Ville de Rennes, with girths from the tree inventory of the Ville de Rennes", licence: "ODbL 1.0" },
  "ireland-heritage-trees": { name: "Heritage Trees of Ireland", attribution: "Aubrey Fennell / Tree Council of Ireland, via the National Biodiversity Data Centre", licence: "CC BY 4.0" },
  "italy-masaf": { name: "Elenco degli alberi monumentali d'Italia", attribution: "MASAF", licence: "CC BY 4.0" },
  "japan-bunkacho": { name: "Natural Monuments of Japan (天然記念物)", attribution: "文化庁 国指定文化財等データベース", licence: "Free reuse with attribution, Japanese government website terms" },
  "lithuania-stvk-gpo": { name: "Gamtos paveldo objektai, protected trees of Lithuania", licence: "Commercial reuse permitted, no named licence" },
  "luxembourg-anf": { name: "Arbres remarquables du Luxembourg", attribution: "Administration de la nature et des forêts, Luxembourg", licence: "CC0 1.0" },
  "lyon-arbres-remarquables": { name: "Arbres remarquables, Lyon", licence: "Licence Ouverte (Etalab)" },
  "massachusetts-dcr-legacy-trees": { name: "Legacy Tree Program and Champion Trees of Massachusetts", licence: "Massachusetts public record, Mass.gov Terms of Use" },
  "melbourne-boroondara-significant-trees": { name: "Significant Tree Register, Boroondara (Melbourne)", attribution: "City of Boroondara", licence: "CC BY 3.0 AU" },
  "melbourne-yarra-significant-trees": { name: "Significant Trees, Yarra (Melbourne)", attribution: "City of Yarra", licence: "CC BY 4.0" },
  "navarra-parflu": { name: "Árboles singulares, Parque Fluvial de la Comarca de Pamplona", attribution: "Información geográfica propiedad del Gobierno de Navarra", licence: "CC BY 4.0" },
  "navarra-sitna": { name: "Monumentos Naturales de Navarra", attribution: "Información geográfica propiedad del Gobierno de Navarra", licence: "CC BY 4.0" },
  "netherlands-lrmb": { name: "Landelijk Register Monumentale Bomen", attribution: "© Bomenstichting", licence: "Free to use with attribution" },
  "norway-naturbase-large-trees": { name: "Naturbase, Norway's large old trees and natural monuments", attribution: "Miljødirektoratet", licence: "NLOD 2.0" },
  "noumea-arbres-remarquables": { name: "Arbres remarquables, Nouméa", attribution: "PUD, Ville de Nouméa, 01/10/2026", licence: "use allowed when source and date are named" },
  "ooe-naturdenkmaeler": { name: "Naturdenkmäler in Oberösterreich", attribution: "Land Oberösterreich, data.ooe.gv.at", licence: "CC BY 4.0" },
  "paris-arbres-remarquables": { name: "Arbres remarquables de Paris", licence: "ODbL" },
  "piemonte-alberi-monumentali": { name: "Alberi monumentali del Piemonte", licence: "CC BY 4.0" },
  "poland-gdos-pomniki-przyrody": { name: "Pomniki przyrody, natural monuments of Poland", attribution: "GDOŚ (Generalna Dyrekcja Ochrony Środowiska)", licence: "CC0 1.0" },
  "plymouth-ancient-trees": { name: "Ancient trees in Plymouth", attribution: "Plymouth City Council. Contains public sector information licensed under the Open Government Licence v3.0", licence: "Open Government Licence v3.0" },
  "portland-heritage-trees": { name: "Heritage Trees of Portland, Oregon", licence: "CC BY-SA" },
  "portugal-icnf": { name: "Arvoredo de Interesse Público", attribution: "ICNF", licence: "CC BY 4.0" },
  "murcia-ley-14-2016": { name: "Catálogo de árboles monumentales, Ley 14/2016, anexo I", attribution: "Región de Murcia (BOE)", licence: "Official text, no copyright" },
  "provence-dreal-arbres-remarquables": { name: "Arbres remarquables en Provence-Alpes-Côte d'Azur", attribution: "DREAL Provence-Alpes-Côte d'Azur", licence: "Licence Ouverte 2.0 (Etalab)" },
  "puglia-alberi-monumentali": { name: "Alberi monumentali della Puglia", licence: "CC BY 4.0" },
  "quebec-city-arbres-remarquables": { name: "Arbres potentiellement remarquables, Québec", licence: "CC BY 4.0" },
  "recife-arvores-tombadas": { name: "Árvores tombadas, Recife", attribution: "Prefeitura do Recife", licence: "ODbL 1.0" },
  "rlp-naturdenkmaeler": { name: "Naturdenkmale in Rheinland-Pfalz", attribution: "Die Daten wurden unter Verwendung der amtlichen Geofachdaten des Landschaftsinformationssystems Rheinland-Pfalz (LANIS) erzeugt. Sie unterliegen der Open Database Lizenz (ODbL). Extract of 2026-10-15", licence: "ODbL 1.0" },
  "rouen-foret-arbres-remarquables": { name: "Arbres remarquables, Métropole Rouen Normandie 2019", attribution: "Métropole Rouen Normandie / ARBRES / ONF", licence: "Licence Ouverte (Etalab)" },
  "salzburg-naturdenkmale": { name: "Naturdenkmäler in Salzburg", licence: "CC BY 4.0" },
  "san-francisco-landmark-trees": { name: "Landmark trees in the San Francisco Street Tree List", attribution: "City and County of San Francisco, DataSF", licence: "PDDL 1.0 (public domain)" },
  "sardinia-alberi-monumentali": { name: "Alberi monumentali della Sardegna", licence: "CC BY 4.0" },
  "singapore-heritage-trees": { name: "Heritage Trees of Singapore", licence: "Singapore Open Data Licence 1.0" },
  "slovakia-chranene-stromy": { name: "Chránené stromy, protected trees of Slovakia", licence: "CC BY 4.0" },
  "spain-aragon-arboledas-singulares": { name: "Arboledas Singulares de Aragón", attribution: "Instituto Geográfico de Aragón (IGEAR), Gobierno de Aragón", licence: "CC BY 4.0" },
  "spain-aragon-arboles-singulares": { name: "Árboles Singulares de Aragón", attribution: "Instituto Geográfico de Aragón (IGEAR), Gobierno de Aragón", licence: "CC BY 4.0" },
  "spokane-heritage-trees": { name: "Spokane Heritage Tree Register", attribution: "Spokane Historic Preservation Office", licence: "none stated" },
  "strasbourg-arbres-remarquables": { name: "Arbres remarquables, Strasbourg", licence: "Licence Ouverte (Etalab)" },
  "sweden-gavleborg-skyddsvarda-trad": { name: "Skyddsvärda träd, valuable trees in Gävleborg", attribution: "Länsstyrelsen Gävleborg", licence: "CC0 1.0" },
  "sweden-jonkoping-skyddsvarda-trad": { name: "Skyddsvärda träd, valuable trees in Jönköping", attribution: "Länsstyrelsen Jönköping", licence: "CC0 1.0" },
  "sweden-kronoberg-skyddsvarda-trad": { name: "Skyddsvärda träd, valuable trees in Kronoberg", attribution: "Länsstyrelsen Kronoberg", licence: "CC0 1.0" },
  "sweden-ostergotland-skyddsvarda-trad": { name: "Skyddsvärda träd, valuable trees in Östergötland", attribution: "Länsstyrelsen Östergötland", licence: "CC BY 4.0" },
  "sweden-skane-skyddsvarda-trad": { name: "Skyddsvärda träd, valuable trees in Skåne", attribution: "Länsstyrelsen Skåne", licence: "No conditions apply" },
  "sweden-naturminnen": { name: "Naturminnen, natural monuments of Sweden", attribution: "Naturvårdsverket", licence: "CC0 1.0" },
  "sweden-stockholm-skyddsvarda-trad": { name: "Skyddsvärda träd, valuable trees in Stockholm county", attribution: "Länsstyrelsen Stockholm", licence: "No conditions apply" },
  "sweden-vastra-gotaland-skyddsvarda-trad": { name: "Skyddsvärda träd, valuable trees in Västra Götaland", attribution: "Länsstyrelsen Västra Götaland", licence: "CC0 1.0" },
  "tenerife-santacruz-arboles-singulares": { name: "Árboles singulares, Santa Cruz de Tenerife", licence: "CC BY" },
  "thailand-rukkha": { name: "รุกข มรดกของแผ่นดิน, heritage trees of Thailand", attribution: "กรมส่งเสริมวัฒนธรรม กระทรวงวัฒนธรรม (Department of Cultural Promotion, Ministry of Culture), via data.go.th; 2019 list via Thai Wikipedia (CC BY-SA 4.0)", licence: "CC BY" },
  "tirol-naturdenkmaeler": { name: "Naturdenkmäler in Tirol", attribution: "Land Tirol, data.tirol.gv.at (TIRIS), extract of 2026-10-15", licence: "CC BY 4.0" },
  "tokyo": { name: "東京都文化財一覧, Tokyo's list of cultural properties", attribution: "Tokyo Metropolitan Government", licence: "CC BY 4.0" },
  "toulouse-metropole-remarquables": { name: "Arbres remarquables, Toulouse Métropole", attribution: "Toulouse Métropole", licence: "Licence Ouverte 2.0 (Etalab)" },
  "valencia-arboles-monumentales": { name: "Catálogo de Árboles Monumentales y Singulares de la Comunitat Valenciana", attribution: "Generalitat Valenciana, Institut Cartogràfic Valencià (ICV)", licence: "CC BY" },
  "wien-naturdenkmale": { name: "Naturdenkmale in Wien", attribution: "Stadt Wien, data.wien.gv.at", licence: "CC BY 3.0 AT" },
  "wisconsin-dnr-champion-trees": { name: "Wisconsin Champion Tree Program", licence: "Wisconsin public record, no reuse restriction stated" },
  "zurich-geschuetzte-einzelbaeume": { name: "Geschützte Einzelbäume, protected trees of Zürich", attribution: "Stadt Zürich", licence: "CC0" },
  "wallonia-ahrem": { name: "Arbres et haies remarquables de Wallonie (AHREM)", attribution: "Service public de Wallonie (SPW)", licence: "CC BY 4.0" },
};

type Raw = Record<string, unknown>;

function str(v: unknown): string | null {
  return typeof v === "string" && v.trim() ? v.trim() : null;
}

function first(...vals: unknown[]): string | null {
  for (const v of vals) {
    const s = str(v);
    if (s) return s;
  }
  return null;
}

function countOf(d: Raw): number {
  for (const k of ["entries", "trees", "features"]) {
    const v = d[k];
    if (Array.isArray(v)) return v.length;
  }
  const n = d.count ?? d.record_count;
  return typeof n === "number" ? n : 0;
}

/** What we link to is the register's own page, never the request we make of it.
 *
 *  Written 2026-09-18, on Hidde asking whether naming every source helps
 *  competitors. The names cannot be withheld and should not be: 38 of these 55
 *  licences name attribution outright, and a government register is public by
 *  definition. What was being published alongside them was a different thing
 *  entirely, and nothing asks for it: the exact endpoint we call, with its
 *  query string, its layer names and the parenthetical notes an import pass
 *  wrote down after working out that Flanders caps a page at 50 whatever
 *  per_pagina says, that Bavaria wants startIndex paged, that Poland serves
 *  lon,lat. That is our scouting, which this project measures as the work that
 *  compounds, and no licence is owed it.
 *
 *  It was also producing broken links, which is the honest reason to fix it
 *  today rather than file it: an href carrying "(ArcGIS FeatureServer, GeoJSON,
 *  EPSG:4326)" or "startIndex=<n>" resolves nowhere, so the page failed the one
 *  thing it promises a reader, that they can check us. The landing page keeps
 *  that promise better than a WFS GetFeature ever did. */
export function publicSourceUrl(raw: string | null): string | null {
  if (!raw) return null;
  // An import note travels after the url, in brackets or after a semicolon.
  const bare = raw.split(/[\s(;]/)[0];
  let u: URL;
  try {
    u = new URL(bare);
  } catch {
    return null;
  }
  // A tile or page template is a request shape, not an address.
  if (/[<>{}]/.test(u.pathname)) return null;
  // Esri's hosting tenants are not a publisher's page: stripped back, the url
  // is an account id on somebody else's server, which credits nobody and helps
  // no reader. Better no link than a link to that; the authority is named in
  // the attribution line beside it either way.
  if (/^services\d*\.arcgis\.com$/i.test(u.hostname)) return null;
  // Cut where the machine interface starts, so what is left is the publisher's
  // own page or portal. Order matters: the first match wins, so the more
  // specific prefix is listed first ("/services/wfs" before "/wfs", which
  // would otherwise leave a bare "/services" behind).
  const MACHINE = [
    "/api/explore", "/arcgis/rest", "/geoserveis/rest", "/geoserver",
    "/services/wfs", "/inspire/", "/tiles/", "/ws", "/wfs", "/ows",
  ];
  const lower = u.pathname.toLowerCase();
  for (const marker of MACHINE) {
    const i = lower.indexOf(marker);
    if (i >= 0) {
      u.pathname = u.pathname.slice(0, i);
      break;
    }
  }
  u.search = "";
  u.hash = "";
  return u.toString();
}

/** The licence as a reader needs it, never our working note about it.
 *
 *  Same pass, same cause. A licence is recorded verbatim at import time and
 *  that is right, but one of those records is a paragraph of our own reasoning
 *  (which registers it resembles, that it is "NOT cleared for a layer-2 bulk
 *  register-dot import under CLAUDE.md's register-layer licence rule"), and it
 *  was rendering word for word on a public page. Public copy does not explain
 *  our publishing rules to a reader, which is already a build check elsewhere
 *  in this repo; it says what is there.
 *
 *  So where a register records no licence, the public line is the two words
 *  that are true, and the reasoning stays in the file where it is useful. The
 *  entry is still listed, because having checked and found nothing stated is
 *  worth saying. */
export function publicLicence(licence: string): string {
  const l = licence.trim();
  return /^none\b/i.test(l) ? "none stated" : l;
}

/** Share-alike is the one licence property that constrains what we may build,
 *  not merely what we must say, so it is detected rather than remembered. */
function isShareAlike(licence: string): boolean {
  const l = licence.toLowerCase();
  return l.includes("odbl") || l.includes("open database license") ||
    l.includes("-sa") || l.includes("sharealike") || l.includes("share-alike") ||
    l.includes("gelijkdelen");
}

export function sourceCredits(): SourceCredit[] {
  const dir = path.join(DATA, "registers");
  const out: SourceCredit[] = [];
  for (const file of fs.readdirSync(dir).filter((f) => f.endsWith(".json")).sort()) {
    const slug = file.slice(0, -5);
    const d = JSON.parse(fs.readFileSync(path.join(dir, file), "utf8")) as Raw;
    const nested = (typeof d.source === "object" && d.source ? d.source : {}) as Raw;
    const licence = first(d.licence, d.license, d.licence_name, nested.license, nested.licence);
    if (!licence) {
      throw new Error(
        `Register ${file} records no licence. Every register file carries its ` +
        `licence and the sentence proving it (CLAUDE.md, the register layer); ` +
        `a file without one cannot be credited and must not be imported.`,
      );
    }
    const shown = PUBLIC_CREDIT[slug];
    const name = shown?.name ?? first(d.source, nested.name, d.dataset_name, d.register, d.catalogue) ?? slug;
    out.push({
      name,
      attribution: shown?.attribution ?? first(d.attribution, nested.publisher, d.authority),
      licence: shown?.licence ?? publicLicence(licence),
      // A catalogue entry first, because that is the page a publisher wrote for
      // people; the endpoint is the fallback and gets stripped back to one.
      url: publicSourceUrl(first(d.metadata_url, d.dataset_catalog_url,
        nested.dataset_page, d.catalogue, d.source_url, d.download_url,
        d.endpoint, d.wfs)),
      country: first(d.country, nested.country) ?? COUNTRY_BY_FILE[slug] ?? "Other",
      count: countOf(d),
      shareAlike: isShareAlike(licence),
    });
  }
  return out;
}

/** The credits grouped the way a reader scans them, by country, biggest first
 *  inside each. */
export function creditsByCountry(): { country: string; sources: SourceCredit[] }[] {
  const by = new Map<string, SourceCredit[]>();
  for (const c of sourceCredits()) {
    const list = by.get(c.country) ?? [];
    list.push(c);
    by.set(c.country, list);
  }
  return [...by.entries()]
    .map(([country, sources]) => ({
      country,
      sources: sources.sort((a, b) => b.count - a.count),
    }))
    .sort((a, b) => a.country.localeCompare(b.country));
}
