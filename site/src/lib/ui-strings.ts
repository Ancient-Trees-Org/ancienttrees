// The interface, in the languages we publish content in.
//
// Why this exists. On 2026-09-02 we had 663 hand-translated trees across 31
// sets, and every one of them sat inside an English frame: /es/seville served
// Spanish stories under a nav reading Map, Cities, Countries, Species, and
// buttons saying "Suggest a tree" and "Get the app". A reader who arrived from
// Google in Spanish met their own language in the middle of the page and
// somebody else's around the edges.
//
// Convention check (CONVENTIONS.md, "Switching the language of a page", read
// 2026-09-02): komoot ships its interface in 14 languages and AllTrails in 12,
// both translating the chrome into every locale they serve. Neither translates
// its own brand name, and neither do we: "Ancient Trees" stays "Ancient Trees"
// the way komoot stays komoot.
//
// The rule for adding a string here: every language gets an entry or the type
// stops compiling. A half-translated interface is worse than an English one,
// because an English nav is a consistent choice and a mixed nav is a fault.
export type Lang = "en" | "es" | "it" | "nl" | "de" | "pt" | "fr" | "ja";

export interface UiStrings {
  map: string;
  feed: string;
  explore: string;
  browse: string;
  cities: string;
  countries: string;
  species: string;
  parks: string;
  collections: string;
  yours: string;
  savedTrees: string;
  yourAccount: string;
  suggestTree: string;
  sponsor: string;
  press: string;
  getApp: string;
  theApp: string;
  account: string;
  activity: string;
  seeAll: string;
  menu: string;
  /** The header's search button and its field (2026-10-12). */
  search: string;
  searchPlaceholder: string;
  back: string;
  /** The phone menu's third group, added 2026-09-19 with the sheet. Suggesting
   *  a tree and sponsoring sat under a bare rule with no heading, which works
   *  in a 15rem dropdown and reads as an orphan pair on a full screen. */
  takePart: string;
  /** The sign-in pill at the foot of the phone sheet. It points at /account,
   *  so signin-js opens the sheet in place when signed out and lets the link
   *  navigate when signed in; CSS hides it once signed in, because the Yours
   *  group above it already carries the account. */
  signIn: string;
  /** The phone sheet's close button, which is its only way out besides
   *  Escape: the sheet covers the bar, hamburger and all. */
  close: string;
  support: string;
  privacy: string;
  terms: string;
  copyright: string;
  /** The credits page. Forty of our registers are published under a licence
   *  that obliges attribution, so this link is an obligation rather than a
   *  courtesy, and it belongs in every language the footer speaks. */
  sources: string;
  /** The About page: who makes this and how (2026-10-01). */
  about: string;
  /** The second footer column's heading. It used to read "Ancient Trees",
   *  hard-coded and untranslated, which put the brand name twice in one
   *  footer: once as the wordmark above the mission sentence and again as a
   *  column heading beside it. A third heading, "The data", stood over
   *  sources, privacy and terms until 2026-09-24, when Hidde called it what
   *  it was: a name invented to make three unrelated links look like a group.
   *  They are small links in the bottom bar now, which is where both
   *  references put them. */
  theProject: string;
  /** The footer's own paragraph. A sentence rather than a label, and it is the
   *  one piece of chrome that says what this site is for, so it is worth
   *  saying in the reader's language rather than only in ours. */
  footerAbout: string;
  /** The link inside that sentence. */
  tellUs: string;
  /** The cookie bar (ConsentBar.astro, 2026-10-12): the question, its two
   *  equal answers, and the footer link that reopens it. */
  consentTitle: string;
  consentAccept: string;
  consentDecline: string;
  cookies: string;
}

export const UI: Record<Lang, UiStrings> = {
  en: {
    feed: "Feed", map: "Map", explore: "Explore", browse: "Browse", cities: "Cities",
    countries: "Countries", species: "Species", parks: "Parks",
    collections: "Collections", yours: "Yours", savedTrees: "My trees",
    yourAccount: "Settings", suggestTree: "Add a tree",
    sponsor: "Sponsor this project", press: "Press", getApp: "Download the app", theApp: "The app",
    account: "Account", activity: "Activity", seeAll: "See all", search: "Search", searchPlaceholder: "Search a city or tree", back: "Back", menu: "Menu", support: "Support", privacy: "Privacy",
    terms: "Terms",
    copyright: "Copyright",
    takePart: "Take part", signIn: "Sign in", close: "Close",
    sources: "Sources",
    about: "About",
    theProject: "The project",
    footerAbout: "We are on a mission to map every remarkable tree in the world, and we could use your help. If you know a good tree, or spot a mistake on one of these pages, {link}. We work on this database every day.",
    tellUs: "tell us",
    consentTitle: "This website uses cookies", consentAccept: "Accept all", consentDecline: "Only necessary", cookies: "Cookies",
  },
  es: {
    feed: "Feed", map: "Mapa", explore: "Explorar", browse: "Navegar", cities: "Ciudades",
    countries: "Países", species: "Especies", parks: "Parques",
    collections: "Colecciones", yours: "Tu perfil", savedTrees: "Mis árboles",
    yourAccount: "Ajustes", suggestTree: "Añadir un árbol",
    sponsor: "Apoya este proyecto", press: "Prensa", getApp: "Descarga la app", theApp: "La app",
    account: "Cuenta", activity: "Actividad", seeAll: "Ver todo", search: "Buscar", searchPlaceholder: "Busca una ciudad o un árbol", back: "Atrás", menu: "Menú", support: "Ayuda", privacy: "Privacidad",
    terms: "Términos",
    copyright: "Derechos de autor",
    takePart: "Participa", signIn: "Iniciar sesión", close: "Cerrar",
    sources: "Fuentes",
    about: "Sobre nosotros",
    theProject: "El proyecto",
    footerAbout: "Queremos cartografiar todos los árboles notables del mundo, y nos vendría bien tu ayuda. Si conoces un buen árbol, o ves un error en alguna de estas páginas, {link}. Trabajamos en esta base de datos todos los días.",
    tellUs: "cuéntanoslo",
    consentTitle: "Este sitio web utiliza cookies", consentAccept: "Aceptar todo", consentDecline: "Solo necesarias", cookies: "Cookies",
  },
  it: {
    feed: "Feed", map: "Mappa", explore: "Esplora", browse: "Sfoglia", cities: "Città",
    countries: "Paesi", species: "Specie", parks: "Parchi",
    collections: "Collezioni", yours: "Il tuo profilo", savedTrees: "I miei alberi",
    yourAccount: "Impostazioni", suggestTree: "Aggiungi un albero",
    sponsor: "Sostieni il progetto", press: "Stampa", getApp: "Scarica l'app", theApp: "L'app",
    account: "Account", activity: "Attività", seeAll: "Vedi tutti", search: "Cerca", searchPlaceholder: "Cerca una città o un albero", back: "Indietro", menu: "Menu", support: "Assistenza", privacy: "Privacy",
    terms: "Termini",
    copyright: "Diritto d'autore",
    takePart: "Partecipa", signIn: "Accedi", close: "Chiudi",
    sources: "Fonti",
    about: "Chi siamo",
    theProject: "Il progetto",
    footerAbout: "Vogliamo mappare tutti gli alberi monumentali del mondo, e ci serve una mano. Se conosci un albero che merita, o trovi un errore in queste pagine, {link}. Lavoriamo a questo archivio ogni giorno.",
    tellUs: "scrivicelo",
    consentTitle: "Questo sito utilizza i cookie", consentAccept: "Accetta tutto", consentDecline: "Solo necessari", cookies: "Cookie",
  },
  nl: {
    feed: "Feed", map: "Kaart", explore: "Ontdekken", browse: "Bladeren", cities: "Steden",
    countries: "Landen", species: "Soorten", parks: "Parken",
    collections: "Collecties", yours: "Jouw profiel", savedTrees: "Mijn bomen",
    yourAccount: "Instellingen", suggestTree: "Boom toevoegen",
    sponsor: "Steun dit project", press: "Pers", getApp: "Download de app", theApp: "De app",
    account: "Account", activity: "Activiteit", seeAll: "Alles bekijken", search: "Zoeken", searchPlaceholder: "Zoek een stad of boom", back: "Terug", menu: "Menu", support: "Hulp", privacy: "Privacy",
    terms: "Voorwaarden",
    copyright: "Auteursrecht",
    takePart: "Doe mee", signIn: "Inloggen", close: "Sluiten",
    sources: "Bronnen",
    about: "Over ons",
    theProject: "Het project",
    footerAbout: "We willen elke bijzondere boom ter wereld in kaart brengen, en daar kunnen we hulp bij gebruiken. Ken je een mooie boom, of zie je een fout op een van deze pagina's, {link}. We werken elke dag aan deze database.",
    tellUs: "laat het ons weten",
    consentTitle: "Deze website gebruikt cookies", consentAccept: "Alles accepteren", consentDecline: "Alleen noodzakelijke", cookies: "Cookies",
  },
  de: {
    feed: "Feed", map: "Karte", explore: "Entdecken", browse: "Stöbern", cities: "Städte",
    countries: "Länder", species: "Arten", parks: "Parks",
    collections: "Sammlungen", yours: "Dein Profil", savedTrees: "Meine Bäume",
    yourAccount: "Einstellungen", suggestTree: "Baum hinzufügen",
    sponsor: "Projekt unterstützen", press: "Presse", getApp: "App laden", theApp: "Die App",
    account: "Konto", activity: "Aktivität", seeAll: "Alle ansehen", search: "Suchen", searchPlaceholder: "Suche eine Stadt oder einen Baum", back: "Zurück", menu: "Menü", support: "Hilfe", privacy: "Datenschutz",
    terms: "AGB",
    copyright: "Urheberrecht",
    takePart: "Mitmachen", signIn: "Anmelden", close: "Schließen",
    sources: "Quellen",
    about: "Über uns",
    theProject: "Das Projekt",
    footerAbout: "Wir wollen jeden bemerkenswerten Baum der Welt kartieren, und dabei können wir Hilfe gebrauchen. Wenn du einen guten Baum kennst oder auf einer dieser Seiten einen Fehler siehst, {link}. Wir arbeiten jeden Tag an dieser Datenbank.",
    tellUs: "schreib uns",
    consentTitle: "Diese Website verwendet Cookies", consentAccept: "Alle akzeptieren", consentDecline: "Nur notwendige", cookies: "Cookies",
  },
  pt: {
    feed: "Feed", map: "Mapa", explore: "Explorar", browse: "Navegar", cities: "Cidades",
    countries: "Países", species: "Espécies", parks: "Parques",
    collections: "Coleções", yours: "O teu perfil", savedTrees: "As minhas árvores",
    yourAccount: "Definições", suggestTree: "Adicionar uma árvore",
    sponsor: "Apoiar o projeto", press: "Imprensa", getApp: "Obter a app", theApp: "A app",
    account: "Conta", activity: "Atividade", seeAll: "Ver tudo", search: "Pesquisar", searchPlaceholder: "Pesquisa uma cidade ou árvore", back: "Voltar", menu: "Menu", support: "Ajuda", privacy: "Privacidade",
    terms: "Termos",
    copyright: "Direitos de autor",
    takePart: "Participa", signIn: "Iniciar sessão", close: "Fechar",
    sources: "Fontes",
    about: "Sobre nós",
    theProject: "O projeto",
    footerAbout: "Queremos mapear todas as árvores notáveis do mundo, e a tua ajuda seria bem-vinda. Se conheces uma boa árvore, ou encontras um erro numa destas páginas, {link}. Trabalhamos nesta base de dados todos os dias.",
    tellUs: "diz-nos",
    consentTitle: "Este site utiliza cookies", consentAccept: "Aceitar todos", consentDecline: "Apenas necessários", cookies: "Cookies",
  },
  fr: {
    feed: "Fil", map: "Carte", explore: "Explorer", browse: "Parcourir", cities: "Villes",
    countries: "Pays", species: "Espèces", parks: "Parcs",
    collections: "Collections", yours: "Votre profil", savedTrees: "Mes arbres",
    yourAccount: "Paramètres", suggestTree: "Ajouter un arbre",
    sponsor: "Soutenir le projet", press: "Presse", getApp: "Télécharger l'app", theApp: "L'app",
    account: "Compte", activity: "Activité", seeAll: "Tout voir", search: "Rechercher", searchPlaceholder: "Rechercher une ville ou un arbre", back: "Retour", menu: "Menu", support: "Aide", privacy: "Confidentialité",
    terms: "Conditions",
    copyright: "Droits d'auteur",
    takePart: "Participer", signIn: "Se connecter", close: "Fermer",
    sources: "Sources",
    about: "À propos",
    theProject: "Le projet",
    footerAbout: "Nous voulons cartographier tous les arbres remarquables du monde, et un coup de main ne serait pas de refus. Si vous connaissez un bel arbre, ou repérez une erreur sur l'une de ces pages, {link}. Nous travaillons sur cette base tous les jours.",
    tellUs: "dites-le-nous",
    consentTitle: "Ce site utilise des cookies", consentAccept: "Tout accepter", consentDecline: "Tout refuser", cookies: "Cookies",
  },
  ja: {
    feed: "フィード", map: "地図", explore: "さがす", browse: "一覧", cities: "都市",
    countries: "国", species: "樹種", parks: "公園",
    collections: "コレクション", yours: "マイページ", savedTrees: "自分の木",
    yourAccount: "設定", suggestTree: "木を追加",
    sponsor: "このプロジェクトを支援", press: "プレス", getApp: "アプリを入手", theApp: "アプリ",
    account: "アカウント", activity: "アクティビティ", seeAll: "すべて見る", search: "検索", searchPlaceholder: "都市や木を検索", back: "戻る", menu: "メニュー", support: "ヘルプ", privacy: "プライバシー",
    terms: "利用規約",
    copyright: "著作権",
    takePart: "参加する", signIn: "ログイン", close: "閉じる",
    sources: "出典",
    about: "私たちについて",
    theProject: "プロジェクト",
    footerAbout: "世界中の名木を地図にしていきます。力を貸してもらえると助かります。いい木をご存じの方や、このページに誤りを見つけた方は、{link}。このデータベースには毎日手を入れています。",
    tellUs: "お知らせください",
    consentTitle: "このサイトはCookieを使用しています", consentAccept: "すべて許可", consentDecline: "必要なもののみ", cookies: "Cookie",
  },
};

/** The strings for a page's language, falling back to English for anything we
 *  do not publish content in. A fallback is never a mixed nav: it returns the
 *  whole English set rather than filling gaps string by string. */
export function chrome(lang: string | undefined): UiStrings {
  return UI[(lang ?? "en") as Lang] ?? UI.en;
}
