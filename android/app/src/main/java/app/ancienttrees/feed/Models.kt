// The shapes the app reads, the Android twin of ios Kit/Models.swift. Fields the
// app does not use yet are simply not read, so a feed that grows breaks nothing.

package app.ancienttrees.feed

enum class Precision {
    CONFIRMED, APPROXIMATE;

    companion object {
        /** Unknown or missing is approximate, never confirmed: a wrong pin is the one error a reader cannot forgive. */
        fun from(raw: String?): Precision = if (raw == "confirmed") CONFIRMED else APPROXIMATE
    }
}

data class Photo(
    val url: String,
    val license: String?,
    val attribution: String?,
    val attributionShort: String?,
    val thumb: String?,
    val hero: String?,
    val creditRequired: Boolean?,
    val creditLine: String?,
    val creditUrl: String?,
    val frame: Double?,
    /** "spring", "summer", "autumn" or "winter" where the tree stands, decided on the server. */
    val season: String? = null,
    /** The month the photograph was taken (1 to 12), where the file said (feed taken_month). */
    val takenMonth: Int? = null,
    /** The sightings row a visitor's photograph came from (lowercase uuid), else null (feed sighting). */
    val sighting: String? = null,
    /** A reader's photograph by the id the server names it by (a sightings uuid or
     *  "tip-<n>"), so the tree page can ask whose it is (PhotoAuthors). Null otherwise. */
    val by: String? = null,
    /** The heart on this very picture (feed like, 2026-12-18); [by] is the sending's id and the
     *  same for all its pictures. Null for a photograph no reader sent. */
    val like: String? = null,
    /** The photograph's own size in pixels (feed width, height), so a tile on New from
     *  visitors' See all takes its shape before the picture loads. Null when unknown. */
    val width: Int? = null,
    val height: Int? = null,
) {
    /** The id the heart is given on (Models.swift heartId). */
    val heartId: String? get() = (like ?: by)?.lowercase()
    val card: String get() = thumb ?: url
    val full: String get() = hero ?: url

    /** The credit to print, or null when the licence asks for none. The server decides (credit_required). */
    val credit: String?
        get() {
            // No answer from the feed: print the credit, which is never wrong.
            if (creditRequired == false) return null
            // An empty line is the feed's answer too: no name to credit (a reader's
            // photograph, whose name the server gives under the photo), so the website
            // prints nothing and so does the app. Treating "" as missing printed
            // "Photo:  · Provided by a reader..." on the iPhone (walk 2026-11-25; Photos.swift).
            creditLine?.let { return it.ifEmpty { null } }
            return listOfNotNull(attributionShort ?: attribution, license)
                .filter { it.isNotEmpty() }
                .joinToString(" · ")
                .ifEmpty { null }
        }
}

data class Tree(
    val id: String,
    val name: String,
    /** The title in the app's languages where we have one (lib/tree-titles.ts); screens print [shownName]. */
    val titles: Map<String, String> = emptyMap(),
    val species: String,
    val age: String?,
    val ageShort: String?,
    val ageMin: Int? = null,
    val ageMax: Int? = null,
    /** On the place's Highlights shelf, decided on the website (lib/highlights.ts). */
    val highlight: Boolean? = null,
    /** Its place on that shelf, 0 first. */
    val highlightRank: Int? = null,
    val lat: Double,
    val lng: Double,
    val city: String,
    val citySlug: String,
    val country: String,
    val neighbourhood: String,
    val access: String,
    val paidEntry: Boolean,
    val transport: String,
    val story: String,
    /** The scientific names as [start, end) UTF-16 offsets, decided by the website. */
    val storyLatin: List<IntRange>,
    val howToRecognise: String,
    val url: String,
    val precision: Precision,
    val photo: Photo?,
    val saves: Int,
    val mini: Boolean,
    /** Every photograph, lead first; the feed sends it only when there is more than one. */
    val photos: List<Photo> = emptyList(),
    /** The tree goes through the seasons, so its page shows the Seasons row. */
    val seasonal: Boolean = false,
    /** The months of its one real peak (best_time), and which chip it wears then. */
    val bestMonths: List<Int> = emptyList(),
    val seasonKey: String? = null,
    /** Round the trunk at chest height, from a register or a plaque (girth_cm). */
    val girthCm: Int? = null,
    /** How high it stands, in centimetres (2026-12-16); null draws no box. */
    val heightCm: Int? = null,
    /** The age as a number when there are no bounds, "~400" (site lib/tree-facts.ts). */
    val ageFact: String? = null,
    /** The age in words where no number is known ("Centuries old"). */
    val ageWords: String? = null,
    /** We do not know the age at all (site lib/tree-facts.ts ageKnown): the Add spot names it. */
    val ageMissing: Boolean = false,
    /** The address line under Getting there, the website's own. */
    val address: String? = null,
    /** A tree a reader added: the sighting it came from, lowercased (Edit tree, 2026-11-30). */
    val sid: String? = null,
    /** The reader's values we last took in (scripts/reader_edits.py); their phone compares (Pending). */
    val seen: Seen? = null,
) {
    /** Models.swift Tree.Seen. */
    data class Seen(
        val name: String?,
        val species: String?,
        val age: String?,
        val girthCm: Int?,
        val lat: Double?,
        val lng: Double?,
    )

    /** What to show: the set when the feed sent one, otherwise the lead alone. */
    val shots: List<Photo> get() = photos.ifEmpty { listOfNotNull(photo) }

    /** At its best in this month (1 to 12). */
    fun atBest(month: Int): Boolean = month in bestMonths

    val commonName: String get() = species.substringBefore("(").trim()

    /** An older feed without the field: a tree with a photograph is a highlight (Models.swift isHighlight). */
    val isHighlight: Boolean get() = highlight ?: (photo != null)

    /** The short age a card can carry, or null: a number, never a sentence (TreeRow.swift cardAge). */
    val cardAge: String?
        get() {
            val s = ageShort?.trim()
            if (!s.isNullOrEmpty() && s.any { it.isDigit() }) return ageInLanguage(s, SpeciesShown.language)
            val lo = ageMin ?: return null
            if (lo <= 0) return null
            val hi = ageMax
            return ageInLanguage(if (hi != null && hi > lo) "$lo-$hi years" else "$lo years", SpeciesShown.language)
        }

    /** Only when there is something to meet: the same test as the website's and the iPhone's. */
    val showsAccess: Boolean
        get() {
            val a = access.trim()
            if (a.isEmpty()) return false
            return paidEntry || !accessPlainFree(a)
        }

    companion object {
        private val STARTS_FREE = Regex("^free\\b", RegexOption.IGNORE_CASE)
        private val SOMETHING_TO_MEET = Regex(
            "\\d|gate|book|reception|ticket|closed|fenc|private|view|hour|open(ing)? (from|at)|" +
                "permission|ask|entrance|locked|behind|except|but|however|not ",
            RegexOption.IGNORE_CASE,
        )

        fun accessPlainFree(a: String): Boolean =
            STARTS_FREE.containsMatchIn(a) && !SOMETHING_TO_MEET.containsMatchIn(a)

        /**
         * The first clause of an age sentence, for the tree page's Age field
         * (Models.swift firstAgeClause). A comma between two digits is a
         * thousands separator, never a clause break: cutting there showed
         * "about 1" for "about 1,000 years" (report 1000138, 2026-11-24).
         */
        fun firstAgeClause(raw: String): String {
            var end = raw.length
            for (i in raw.indices) {
                val c = raw[i]
                if (c == ';' || c == '(') { end = i; break }
                if (c == ',') {
                    val digitBefore = i > 0 && raw[i - 1].isDigit()
                    val digitAfter = i + 1 < raw.length && raw[i + 1].isDigit()
                    if (digitBefore && digitAfter) continue
                    end = i; break
                }
            }
            return raw.substring(0, end).trim()
        }
    }
}

data class Walk(
    val city: String,
    val citySlug: String,
    val name: String,
    val trees: List<String>,
    val km: Double,
    val minutes: Int,
    val duration: String,
    /** GeoJSON order, [lng, lat]. Null where no routed line is cached. */
    val shape: List<List<Double>>?,
)

data class Species(
    val commonName: String,
    val leaf: List<Int>,
    val flowers: List<Int>,
    val fruit: List<Int>,
    val colour: List<Int>,
    val bare: List<Int>,
)

data class TreeCollection(
    val slug: String,
    val title: String,
    val intro: String?,
    val trees: List<String>,
    /** The tree whose photograph fronts this list, decided on the website (browse.json face). */
    val face: String? = null,
    /** The months the list is in season (lib/favourites.ts COLLECTION_MONTHS). */
    val months: List<Int> = emptyList(),
)

/** One person named on a city page (Models.swift CityAmbassador). */
data class CityAmbassador(val name: String, val affiliation: String?, val profile: String?)

data class Facet(
    val slug: String?,
    val name: String,
    val face: String?,
    val aka: List<String> = emptyList(),
    /** Cities only: the name per app language where it differs from ours, for printing (PlaceShown). */
    val names: Map<String, String> = emptyMap(),
    val popularity: Int = 0,
    /** Cities only: the people named as its ambassadors, and whether an unnamed one holds the seat. */
    val ambassadors: List<CityAmbassador> = emptyList(),
    val seated: Boolean = false,
    /** Which of the face tree's photographs is the cover, its place in `photos`; null is the lead (Catalogue.swift cover). */
    val facePhoto: Int? = null,
)

/** A country, and the mainland box its map opens on when its trees would frame an ocean. */
data class Country(val name: String, val focus: ViewBox?)

/**
 * One feed as read. [skipped] counts rows that could not be read: the app drops
 * only those rows and keeps the rest, while the contract test insists on zero.
 */
data class Parsed<T>(val version: String, val rows: List<T>, val skipped: Int)

data class Browse(
    val version: String,
    val collections: List<TreeCollection>,
    val cities: List<Facet>,
    val skipped: Int,
    val countries: List<Country> = emptyList(),
    /** The website's scientific name per species page (browse.json species). */
    val scientific: Map<String, String> = emptyMap(),
    /** Faces per country and per species (browse.json countries / species `face`). */
    val countryFaces: Map<String, String> = emptyMap(),
    val countryFacePhotos: Map<String, Int> = emptyMap(),
    val speciesFaces: Map<String, String> = emptyMap(),
    /** What each species is, the website's Contract F paragraph (browse.json species `intro`; Species.swift). */
    val speciesIntros: Map<String, String> = emptyMap(),
    /** Discover's favourite cities and tree islands, in the website's order (lib/favourites.ts). */
    val favourites: List<String> = emptyList(),
    val islands: List<String> = emptyList(),
    /** Every mapped country's names in other languages (Suisse, Zwitserland, スイス), for
     *  search only: browse.json `countryNames`, the website's list (Hidde 2026-12-08). */
    val countryNames: Map<String, List<String>> = emptyMap(),
    /** Every US state we have a place in (browse.json `states`, Hidde 2026-12-08, Models.swift USState). */
    val states: List<USState> = emptyList(),
)

/** A US state for search: a row where the website has its page (`page`), and every US
 *  place answers to its state's names (Models.swift USState). */
data class USState(val name: String, val cities: List<String>, val aka: List<String>, val page: String?)

data class Catalogue(
    val version: String,
    val trees: List<Tree>,
    val walks: List<Walk>,
    val species: List<Species>,
    val browse: Browse?,
    val otherNames: Map<String, List<String>> = emptyMap(),
    /** species.json `names`: every row, mapped or not (Kit/SpeciesSearch.swift speciesDirectory). */
    val directory: List<SpeciesNameRow> = emptyList(),
) {
    init {
        // A catalogue without the species dictionary (a copy, a test) keeps the names it had.
        if (directory.isNotEmpty()) SpeciesShown.load(directory)
        browse?.cities?.takeIf { it.isNotEmpty() }?.let { PlaceShown.load(it) }
    }

    // The iPhone's indexes (Kit/Catalogue.swift), built once per catalogue.
    val byId: Map<String, Tree> by lazy { trees.associateBy { it.id } }
    val byCity: Map<String, List<Tree>> by lazy { trees.groupBy { it.citySlug } }
    val byCountry: Map<String, List<Tree>> by lazy { trees.groupBy { it.country } }
    val bySpecies: Map<String, List<Tree>> by lazy { trees.groupBy { it.commonName } }
    /** Common names in alphabetical order, as Catalogue.swift sorts them. */
    val speciesNames: List<String> by lazy { bySpecies.keys.filter { it.isNotEmpty() }.sorted() }
    private val cityFacets: Map<String, Facet> by lazy {
        browse?.cities.orEmpty().filter { it.slug != null }.associateBy { it.slug!! }
    }
    private val countryFacets: Map<String, Country> by lazy { browse?.countries.orEmpty().associateBy { it.name } }
    /** The species page's own name first, else the first tree's (Catalogue.swift scientificByCommon). */
    private val scientific: Map<String, String> by lazy {
        bySpecies.mapNotNull { (common, ts) ->
            if (common.isEmpty()) return@mapNotNull null
            val s = browse?.scientific?.get(common) ?: ts.firstNotNullOfOrNull { t ->
                val open = t.species.indexOf('(')
                val close = if (open >= 0) t.species.indexOf(')', open) else -1
                if (open >= 0 && close > open) t.species.substring(open + 1, close).trim().ifEmpty { null } else null
            }
            s?.let { common to it }
        }.toMap()
    }

    fun tree(id: String): Tree? = byId[id]
    fun trees(inCity: String): List<Tree> = byCity[inCity].orEmpty()
    fun treesInCountry(name: String): List<Tree> = byCountry[name].orEmpty()
    fun treesOfSpecies(common: String): List<Tree> = bySpecies[common].orEmpty()
    fun aka(city: String): List<String> = cityFacets[city]?.aka.orEmpty()
    fun countryAka(country: String): List<String> = browse?.countryNames?.get(country).orEmpty()
    private val stateByCity: Map<String, USState> by lazy {
        browse?.states.orEmpty().flatMap { st -> st.cities.map { it to st } }.toMap()
    }
    val states: List<USState> get() = browse?.states.orEmpty()
    fun state(city: String): USState? = stateByCity[city]
    fun treesInState(name: String): List<Tree> =
        states.firstOrNull { it.name == name }?.cities.orEmpty().flatMap { trees(it) }
    fun popularity(city: String): Int = cityFacets[city]?.popularity ?: 0
    fun focus(country: String): ViewBox? = countryFacets[country]?.focus
    fun scientificName(common: String): String? = scientific[common]
    /** The species page's paragraph (Catalogue.intro(species:)). */
    fun intro(species: String): String? = browse?.speciesIntros?.get(species)

    val collections: List<TreeCollection> get() = browse?.collections.orEmpty()
    val favourites: List<String> get() = browse?.favourites.orEmpty()
    val islands: List<String> get() = browse?.islands.orEmpty()
    fun ambassadors(city: String): List<CityAmbassador> = cityFacets[city]?.ambassadors.orEmpty()
    fun seated(city: String): Boolean = cityFacets[city]?.seated ?: false
    fun treesOf(c: TreeCollection): List<Tree> = c.trees.mapNotNull { byId[it] }

    // CARD FACES (Catalogue.swift): the website's choice, travelling as a tree
    // id; an older snapshot without one falls back to the first photographed tree.
    fun faceOfCity(slug: String): Tree? =
        cityFacets[slug]?.face?.let { byId[it] }?.let { cover(it, cityFacets[slug]?.facePhoto) }
            ?: firstPhotographed(trees(slug))
    fun faceOfCountry(name: String): Tree? =
        browse?.countryFaces?.get(name)?.let { byId[it] }?.let { cover(it, browse?.countryFacePhotos?.get(name)) }
            ?: firstPhotographed(treesInCountry(name))
    /** The face tree wearing the cover the website chose (browse.json face_photo), so a
     * reader's new lead never changes a city's cover (Hidde, 2026-11-28; Catalogue.swift cover). */
    private fun cover(t: Tree, at: Int?): Tree {
        if (at == null || at <= 0 || at >= t.photos.size) return t
        val pick = t.photos[at]
        return t.copy(photo = pick, photos = listOf(pick) + t.photos.filterIndexed { i, _ -> i != at })
    }
    fun faceOfSpecies(common: String): Tree? =
        browse?.speciesFaces?.get(common)?.let { byId[it] } ?: firstPhotographed(treesOfSpecies(common))
    private fun firstPhotographed(set: List<Tree>): Tree? = set.firstOrNull { it.photo != null }

    /** The nearest trees within [withinKm], nearest first (Catalogue.swift nearest). */
    fun nearest(lat: Double, lng: Double, limit: Int, withinKm: Double): List<Pair<Tree, Double>> =
        trees.map { it to Geo.km(lat, lng, it.lat, it.lng) }.filter { it.second <= withinKm }
            .sortedBy { it.second }.take(limit)
}

/** One row of species.json `names` (Kit/SpeciesSearch.swift SpeciesNameRow). */
data class SpeciesNameRow(
    /** Our common name, the one every screen prints (hard rule 9). */
    val c: String,
    /** The Latin. */
    val l: String,
    val a: List<String> = emptyList(),
    /** false: a species met in a lead that we do not map yet. */
    val m: Boolean? = null,
    /** true: a genus, offered as "Oak (Quercus sp.)". */
    val g: Boolean? = null,
    /** The one name a screen in that language prints instead of [c], language code to name (SpeciesShown). */
    val s: Map<String, String> = emptyMap(),
) {
    val isMapped: Boolean get() = m != false && g != true
    val isGenus: Boolean get() = g == true
    /** What a reader's tree is called when they pick this row, so it groups with the trees that carry it. */
    val species: String get() = if (isGenus) "$c ($l sp.)" else "$c ($l)"
}
