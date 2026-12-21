// What the trees-in-view list knows, in one language: the body of
// /api/map-view/<lang>.json, which a place's map fetches when you leave the
// place, and which /explore (the one map's world view, map-page-script.ts)
// writes into its page so its list draws without a fetch. One builder, so
// the two can never differ (2026-11-29, one map page script).
import { viewListData } from "./view-list-data";
import { viewListWords } from "./view-list-js";
import { EXPLORE_LIST_MAX } from "./map";

export async function mapViewBody(lang: string) {
  const { features, speciesList, speciesLatinHtml, listData } = await viewListData(lang);
  const w = viewListWords(lang);
  return {
    features,
    species: speciesList,
    speciesLatin: speciesLatinHtml,
    places: listData.places,
    countries: listData.countries,
    intros: listData.intros || {},
    countryNames: listData.countryNames || {},
    icons: listData.icons,
    speciesIcon: listData.speciesIcon,
    words: w.words,
    empty: w.empty,
    chevron: w.chevron,
    boxIc: w.boxIc,
    listMax: EXPLORE_LIST_MAX,
  };
}
