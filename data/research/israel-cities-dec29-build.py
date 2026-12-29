"""One-off: writes the 13 city trees of Israel (29 December 2026) into data/cities/."""
import json
BC = " Border check: inside Israel, west of the 1949 line. Travel advice read 2026-12-29 (UK Foreign Office): not in an area advised against."
S1 = "https://www.biblewalks.com/wp-content/uploads/2019/09/hoveret_seker_etizim.pdf"
S4 = "https://archive.israel21c.org/?p=73859"
HS = "https://he.wikipedia.org/wiki/עצי_שקמה_בתל_אביב"
C = "https://commons.wikimedia.org/wiki/File:"
NOP = {"url": None, "license": None, "attribution": None, "status": "missing"}
II = {}
for f in ("a", "b"):
    pass

def photo(url, fn, who, w, h, month):
    return {"url": url, "license": "CC BY-SA 4.0", "attribution": who + ", via Wikimedia Commons", "attribution_url": C + fn.replace(" ", "_"), "status": "approved", "width": w, "height": h, "taken_month": month, "taken_month_basis": "date on the Commons file page"}

def tree(id, name, species, loc, story, rec, src, access, prec, pin, notes, photo=None, age=None, site=None, **kw):
    t = {"id": id, "name": name, "species": species}
    if age: t.update(age_estimate=age[0], age_min=age[1], age_max=age[2], age_basis=age[3])
    t.update(kw)
    t["location"] = {"address": loc[0], "latitude": loc[1], "longitude": loc[2], "neighbourhood": loc[3]}
    t.update(story=story, how_to_recognise=rec, verified_sources=src, access=access, location_precision=prec)
    if site: t["location_site"] = {"name": site[0], "radius_m": site[1]}
    t.update(pin_source=pin, verify_notes=notes + BC, photo=photo or dict(NOP), curation_status="flagged")
    assert len(rec) < 240, (id, len(rec))
    return t

P = json.load(open("data/research/israel-cities-dec29-photos.json"))
def ph(k, month):
    x = P[k]
    return photo(x["url"], x["t"][5:], x["art"], x["w"], x["h"], month)

TLV = [
 tree("tva_002", "The Sycamores of King George Street", "Sycamore Fig (Ficus sycomorus)",
  ("King George Street, opposite Metzudat Ze'ev and Gan Meir, Tel Aviv", 32.0727193, 34.7743603, "City centre"),
  "The street was built around these trees. They stood along the old sandy road from Jaffa to the village of Sumail, and today they grow on traffic islands in the middle of King George Street, with cars on both sides. In the 1930s the city planned more than once to cut them down. Poets and painters spoke up for them, Bialik and Tchernichovsky among them, and the trees stayed.",
  "You can recognise them by the broad old trunks on islands in the middle of the road. They stand in a row opposite the tower of Metzudat Ze'ev, close to Gan Meir.",
  [HS, S4], "Free, on a public street. Look at them from the pavement, as there is traffic on both sides of the islands.",
  "confirmed", "OpenStreetMap tree in the row", "Hebrew Wikipedia: six on the islands and a seventh near the corner of Dizengoff Street, felling planned in 1933, 1936 and 1940. israel21c (2016): five trees dating back hundreds of years. The two counts differ, so no number is given in the story."),
 tree("tva_003", "The White Acacia of Neve Tzedek", "White Acacia (Faidherbia albida)",
  ("Suzanne Dellal Centre, Yehieli Street, Neve Tzedek, Tel Aviv", 32.0604158, 34.7639944, "Neve Tzedek"),
  "This thorny tree is a last witness of the wild trees that grew here before Tel Aviv. When the schools of Neve Tzedek were built around it in 1908, the builders probably just could not get rid of it. The schools are now the Suzanne Dellal Centre for dance, and the acacia still stands at the south side of the courtyard.",
  "You can recognise it by its thorny branches and small feathery leaves, unlike the palms close by. It stands at the south side of the courtyard of the Suzanne Dellal Centre.",
  [S4, "https://www.openstreetmap.org/node/5605113504"], "Free. The courtyard of the dance centre is an open square.",
  "confirmed", "OpenStreetMap tree, tagged with this species, at the south side of the courtyard", "israel21c (2016), quoting the tree researcher Shkolnik."),
 tree("tva_004", "The Banyan of Beit Immanuel", "Indian Banyan (Ficus benghalensis)",
  ("Beit Immanuel, 8 Auerbach Street, American-German Colony, Tel Aviv-Jaffa", 32.056797, 34.762563, "American-German Colony"),
  "Kaiser Wilhelm II slept beside this garden in 1898. The house was then the Hôtel du Parc of Baron Plato von Ustinov, grandfather of the actor Peter Ustinov, who had plants and trees brought from all over the world for its grounds. Most of that park is gone. The banyan is still here, on a thicket of trunks that began as roots hanging from its branches. The house is a guest house again, and people have breakfast under the tree.",
  "You can recognise it by the hanging roots and the many pale trunks that hold up its long branches. It stands in the garden behind the guest house, in a bed of ferns.",
  ["https://www.cmj-israel.org/beit-immanuel", "https://he.wikipedia.org/wiki/בית_עמנואל", "https://en.wikipedia.org/wiki/Plato_von_Ustinov", C + "AmericanGermanTree1.jpg"],
  "In the garden of a guest house. It also has a coffee shop and a heritage centre, whose visitors are welcome to sit in the garden.",
  "confirmed", "GPS of the photograph taken at the tree on 8 September 2023", "The guest house calls it its centuries-old banyan; that age is not repeated in the story, because the garden dates from the 19th century. The Baslev survey of old trees of Tel Aviv (SPNI, 2012) lists it as a tree of Ustinov's garden.", ph("beit", 9)),
 tree("tva_005", "The Fig of Weiner Garden", "Indian Laurel Fig (Ficus microcarpa)",
  ("Weiner Garden, between Dizengoff Street and Mandelstam Street, Tel Aviv", 32.0907, 34.7764, "Old North"),
  "In 2014 the city wanted to build on this small garden, and the neighbours signed a petition. The plan was dropped and the fig kept its place. It is said to be the largest and oldest of its kind in the city, about 13 metres high, with three huge arms that carry the crown over the garden.",
  "You can recognise it by its three huge arms that rise from one trunk, and by its small glossy leaves. It stands in the small garden between Dizengoff Street and Mandelstam Street.",
  [S4, "https://he.wikipedia.org/wiki/גינת_וינר", "https://herzl.haifa.ac.il/images/Item_31267259_20251123113714.pdf"], "Free, in a small public garden.",
  "approximate", "OpenStreetMap, the garden itself", "israel21c (2016): 2.2 m round, about 13 m high, over 80 years old. Described as standing by Avraham Balaban in 2025.",
  age=("more than 80 years in 2016", 90, 110, "derived"), site=("Weiner Garden", 40), height_m=13, girth_cm=220),
 tree("tva_006", "The Banyan of Mikveh Israel", "Indian Banyan (Ficus benghalensis)",
  ("Mikveh Israel, beside the synagogue, Holon", 32.029861, 34.782589, "Mikveh Israel, Holon"),
  "One tree covers about a thousand square metres here. It was planted in 1888 at Mikveh Israel, the first agricultural school in the country, and its hanging roots took hold in the ground and became trunks of their own. Israel's survey of heritage trees gives it the largest crown of all the trees it counted. You can walk in between the trunks as if it were a small wood.",
  "You can recognise it by its many trunks and the curtains of roots between them, all under one roof of leaves. It stands next to the old synagogue of the school.",
  ["https://shimur.org/sites/mikveh-israel-visitors-center/?lang=en", "https://he.wikipedia.org/wiki/מקווה_ישראל", "https://www.ynet.co.il/news/article/BJWT00RJlO", S1],
  "On the grounds of a working school, so you come with a guided tour of the visitors' centre. Scheduled tours for families and single visitors run on holidays and are open to the public. Groups can book one on other days.",
  "confirmed", "GPS of photographs taken under the tree on 26 May 2016", "Survey of 2005: 17 m high, crown 40 m across, trunk 4.5 m round. ynet: about one dunam of crown.", ph("mikveh", 5),
  age=("planted in 1888", 138, 138, "source"), height_m=17, girth_cm=450),
]
JLM = [
 tree("jrs_002", "The Cedars of the National Institutions", "Himalayan Cedar (Cedrus deodara)",
  ("National Institutions, King George Street, Jerusalem", 31.776591, 35.215896, "Rehavia"),
  "Three cedars were brought here from France and planted in 1931, in front of the building of the Jewish Agency. They were 12 metres high in 2005 and 14 metres in 2021. Their lowest branches hang over the edge of King George Street.",
  "You can recognise them by their drooping branches in wide dark layers. They stand together between King George Street and the round forecourt of the long stone building.",
  [S1, "https://www.jpost.com/israel-news/tu-bishvat-trees-in-jerusalem-and-the-judean-hills-656152", C + "TheJewishNationalInstitutionsHouseJerusalemMay062023_03.jpg"],
  "Easy to see from the pavement of King George Street. The forecourt belongs to offices.",
  "approximate", "OpenStreetMap, the building; the trees stand along the street in front of it", "Survey of 2005: 12 m high, 1.9 m round. Jerusalem Post, 2021: 14 m. In full leaf on the photograph of 6 May 2023.", ph("cedars", 5),
  age=("planted in 1931", 95, 95, "source"), site=("Forecourt of the National Institutions", 50), height_m=14, girth_cm=190),
 tree("jrs_003", "The Carob of Notre Dame de Sion", "Carob (Ceratonia siliqua)",
  ("Notre Dame de Sion, Ein Karem, Jerusalem", 31.768722, 35.159391, "Ein Karem"),
  "The sisters of this convent say the carob was planted when their house was founded, in 1859. Their founder, Alphonse Ratisbonne, was born to a Jewish family and is buried in the garden. The house began as an orphanage. Carobs, oaks and cedars still grow behind its walls, and there is a second carob at the other end of the church.",
  "You can recognise it by its broad dark crown, its leathery round leaflets and an old trunk nearly two metres round. It stands in front of the dining room of the guest house.",
  [S1, "https://www.notredamedesion.org/centres/ein-kerem-guest-house/", "https://www.biblewalks.com/sistersladyzioneinkerem"],
  "In the walled garden of a convent with a guest house. The public can come in through the main gate during visiting hours. Check them before you go.",
  "approximate", "OpenStreetMap, the convent; the tree stands in its courtyard", "Survey of 2005: 10 m high, 1.9 m round, planted 1859 according to the nuns, in front of the dining room, with a second carob at the other end of the church. The guest house names its carob trees on its own page today. An old carob is on courtyard photographs of 27 May 2011 (Commons, ekeidar), not proven to be this one of the two.",
  age=("about 165 years, by the sisters' account", 160, 170, "source"), site=("Courtyard of Notre Dame de Sion", 50), height_m=10, girth_cm=190),
 tree("jrs_004", "The Giant Carob of the Jerusalem Forest", "Carob (Ceratonia siliqua)",
  ("Carob Trail, Jerusalem Forest, Jerusalem", 31.7710513, 35.1652502, "Jerusalem Forest"),
  "One limb of this carob leaves the trunk, bends over like a bridge and rests on an iron post. The tree grows against a low rock face on the Carob Trail, and its trunk is a row of thick folds. There is so much shade below it that walkers have left a chair.",
  "You can recognise it by the long limb that arches over the open ground and rests on an iron post. It stands against a low rock face beside the trail.",
  ["https://www.openstreetmap.org/node/8711324317", C + "IHM_חרוב_ענק.jpeg"], "Free, on foot, on a forest path.",
  "confirmed", "OpenStreetMap tree, with the GPS of the photograph taken there on 8 May 2021 within ten metres", "Mapped and photographed by two walkers as the giant carob of the Carob Trail. In leaf on 8 May 2021.", ph("carob", 5)),
 tree("jrs_005", "The Oaks of Khirbet Sa'adim", "Palestine Oak (Quercus calliprinos)",
  ("Khirbet Sa'adim, Jerusalem Hills, west of Jerusalem", 31.751000, 35.129394, "Jerusalem Hills"),
  "Oaks of this kind are mostly shrubs, but around this ruin they grew into real trees, up to 15 metres high. They stand among the fallen walls of Khirbet Sa'adim, which is now a small nature reserve in the hills west of Jerusalem.",
  "You can recognise them by their small prickly evergreen leaves and by their height, well above the scrub on the slopes. They stand around the ruined walls on the hilltop.",
  [S1, C + "IHM_חורבת_סעדים.jpeg", C + "חורבת_סעדים.jpg"], "Free, on foot by a marked trail through the hills. The ruin has loose walls and holes, so watch your step.",
  "confirmed", "GPS of photographs taken at the ruin on 9 January 2022; the oaks stand around it", "Survey of 2005: 15 m high, crown 10 m, trunk 1.7 m round. Oaks seen around the ruin on photographs of 2016 and 2022.", site=("Ruin of Khirbet Sa'adim", 50), height_m=15, girth_cm=170),
]
HFA = [
 tree("hfa_001", "The Cypresses of the Shrine of the Báb", "Mediterranean Cypress (Cupressus sempervirens)",
  ("Bahá'í Gardens, 80 Hatzionut Avenue, Haifa", 32.814385, 34.98711, "Mount Carmel"),
  "The golden dome of Haifa stands where it does because of these cypresses. In the summer of 1891 Bahá'u'lláh, the founder of the Bahá'í Faith, stood beside a circle of them on what was then a bare slope. He pointed out to his son the place where the Báb should be buried. The shrine was built there, and the circle of cypresses still stands behind it.",
  "You can recognise them by the tight circle they form, tall and dark, unlike the clipped cypresses along the terraces. They stand uphill of the shrine with the golden dome.",
  ["https://www.bahai.org/the-bab/shrine", "https://bahai-library.com/chronology/1891-06-27", "https://www.ganbahai.org.il/en/visiting/"],
  "Free. Come in at 80 Hatzionut Avenue. The shrine and inner gardens are open in the morning, 9:00 to 12:00, and the outer gardens until 17:00. They close on some holy days, so check the dates.",
  "confirmed", "OpenStreetMap, six cypresses mapped one by one beside the shrine", "One account says there were fifteen tiny trees in 1891, each the size of a finger; bahai.org speaks of a circle of cypress trees.",
  age=("at least 135 years", 135, 160, "derived"), height_m=20),
 tree("hfa_002", "Einstein's Palm", "California Fan Palm (Washingtonia filifera)",
  ("In front of MadaTech, the old Technion building, 12 Balfour Street, Haifa", 32.810436, 34.996511, "Hadar HaCarmel"),
  "Albert Einstein planted this palm in 1923, on his only visit to the country. It stands in front of the old Technion, which is now a science museum. The museum put up a sign with his portrait beside it.",
  "You can recognise it by the sign with Einstein's portrait and by its thick straight trunk, stouter than the tall thin palms behind it. It stands by the path in front of the old Technion.",
  ["https://commons.wikimedia.org/wiki/File:134167_albert_einstein_tree_PikiWiki_Israel.jpg", S1, "https://www.jewishnewsva.org/for-tu-bshvat-5-of-israels-must-see-trees/"],
  "In the garden in front of the science museum. You can see it from the path to the entrance.",
  "confirmed", "GPS of photographs taken at the tree and its sign on 20 July 2025", "The museum's own sign, photographed 20 July 2025: planted by Professor Albert Einstein during his only visit to Israel in 1923. Survey of 2005: 8 m high, 3.2 m round.",
  age=("planted in 1923", 103, 103, "source"), height_m=8, girth_cm=320),
 tree("hfa_003", "The Forty Oaks of Carmel", "Palestine Oak (Quercus calliprinos)",
  ("Hurshat HaArba'im, Carmel Park, near the University of Haifa", 32.754696, 35.027584, "Mount Carmel"),
  "On one Friday night a year, the legend goes, forty holy fathers meet under these oaks and decide the fate of the world for the year to come. There are about forty trees, hundreds of years old. The grove is sacred to the Druze, and that is why nobody cut it. In April 2005 a fire burned part of the forest next to it, and the oaks came through.",
  "You can recognise it by the dense group of tall evergreen oaks with thick trunks and deep shade, with a blue-marked trail through it. It stands next to the camping ground.",
  ["https://he.wikipedia.org/wiki/חורשת_הארבעים", S1], "Free, in Carmel Park, about a kilometre south of the University of Haifa. The grove is holy to the Druze, so leave everything as you find it.",
  "confirmed", "OpenStreetMap, the outline of the grove", "Survey of 2005: 12 m high, crown 10 m, trunk 2.3 m round. The land belongs to the municipality of Nesher.", height_m=12, girth_cm=230),
]
BSV = [
 tree("brs_001", "Abraham's Tamarisk", "Athel Tamarisk (Tamarix aphylla)",
  ("Abraham's Well visitor centre, 2 Hebron Road, Beersheba", 31.23721, 34.793079, "Old City"),
  "The Book of Genesis says that Abraham planted a tamarisk in Beersheba. People here call this one Abraham's Tamarisk, as it grows beside the well that carries his name. The tree itself is young for such a name, about 60 years old when a survey counted it in 2005. By then it already needed care, and the foresters of the Jewish National Fund treated it.",
  "You can recognise it by its thin grey-green twigs that look like the needles of a pine, and by its rough thick trunk. It stands at the side of the visitor centre of Abraham's Well.",
  [S1, "https://www.biblewalks.com/abrahamswell", "https://abraham.org.il"], "At the visitor centre of Abraham's Well, which you visit with a guided tour. Book before you go.",
  "approximate", "OpenStreetMap, the visitor centre; the tree stands beside it", "Survey of 2005: 60 years, 10 m high, crown 10 m, trunk 2.5 m round. The story of Abraham is told as the tradition it is.",
  age=("about 80 years, from a survey in 2005", 75, 90, "derived"), site=("Abraham's Well visitor centre", 40), height_m=10, girth_cm=250),
]

def save(slug, d): json.dump(d, open(f"data/cities/{slug}.json", "w"), ensure_ascii=False, indent=2); open(f"data/cities/{slug}.json", "a").write("\n")

def upd(slug, new, **t):
    d = json.load(open(f"data/cities/{slug}.json"))
    ids = {x["id"] for x in new}
    d["trees"] = [x for x in d["trees"] if x["id"] not in ids] + new
    d.update(t); d["question_meta"] = d["meta_description"]; save(slug, d)

def new(slug, city, trees, hero, old, **t):
    d = {"city": city, "country": "Israel", "status": "needs_curation", "intro": t["intro"], "meta_description": t["meta"], "question_meta": t["meta"], "question_answer": t["answer"], "question_context": t["context"], "faq": [{"q": q, "a": a} for q, a in t["faq"]], "hero_tree_id": hero, "oldest_tree_id": old, "trees": trees}
    save(slug, d)

upd("tel-aviv", TLV,
 intro="Tel Aviv was founded in the dunes in 1909, and some of the sycamore figs that already grew there are still alive. Three stand in Gan Yaakov beside Habima Theatre, and a row of them holds the middle of King George Street. There are two great banyans as well. One grows behind what was the hotel of a Russian baron in Jaffa, and the one at the farm school of Mikveh Israel has grown into a small wood.",
 meta_description="Old trees in Tel Aviv, Israel: sycamore figs from before the city, the banyan of Beit Immanuel and the giant banyan of Mikveh Israel.",
 question_answer="The remarkable trees of Tel Aviv are the old sycamore figs of Gan Yaakov and King George Street, which were here before the city, and two great banyans, at Beit Immanuel in Jaffa and at Mikveh Israel.",
 faq=[{"q": "Where are the old sycamores of Tel Aviv?", "a": "In Gan Yaakov, beside Habima Theatre, and in the middle of King George Street. The two are a ten-minute walk apart."},
      {"q": "Where are the big banyans?", "a": "One is in the garden of the guest house Beit Immanuel in the American-German Colony. The other is at Mikveh Israel, just south of the city, which you visit with a guided tour."},
      {"q": "Which old trees are free to visit?", "a": "The sycamores, the acacia at the Suzanne Dellal Centre and the fig of Weiner Garden all stand in streets, squares and public gardens."}])
d = json.load(open("data/cities/tel-aviv.json"))
d["question_context"] = d["question_context"].replace("There are more old ones in the city, among them a row on King George Street, so keep an eye out as you walk. ", "More old ones stand a short walk away on King George Street. ")
save("tel-aviv", d)
upd("jerusalem", JLM,
 intro="In a valley below the Israel Museum stands the Monastery of the Cross, built like a small fortress, with two tall cypresses in its courtyard. Christian legend says the tree of the cross grew on this spot. The other old trees lie to the west and in the centre. In Ein Karem a carob stands in the garden of the sisters of Notre Dame de Sion, and a larger one leans on an iron post in the forest close by. Three cedars from France shade King George Street.",
 meta_description="Old trees in Jerusalem: the cypresses of the Monastery of the Cross, the carobs of Ein Karem and the cedars of King George Street.",
 question_answer="The remarkable trees of Jerusalem are the two cypresses of the Monastery of the Cross, the old carobs in and near Ein Karem, the three cedars of the National Institutions and the oaks around the ruin of Khirbet Sa'adim.")
new("haifa", "Haifa", HFA, "hfa_001", "hfa_001",
 intro="The golden dome of Haifa was built beside a circle of cypresses, and the cypresses are still there. Bahá'u'lláh stood by them in 1891 and chose the place for the shrine. Lower down, in front of the old Technion, grows a palm that Albert Einstein planted in 1923. Up on Mount Carmel, south of the university, about forty old oaks form a grove that is holy to the Druze.",
 meta="Old trees in Haifa, Israel: the cypresses of the Shrine of the Báb, the palm Albert Einstein planted and the Forty Oaks of Mount Carmel.",
 answer="The remarkable trees of Haifa are the circle of cypresses behind the Shrine of the Báb, the palm that Albert Einstein planted in 1923 and the Forty Oaks, a Druze holy grove on Mount Carmel.",
 context="The cypresses and the palm are about a kilometre apart, both on the lower slopes of Mount Carmel. The Bahá'í gardens run down the hill in terraces, and the shrine with the golden dome is in the middle. You enter that part at 80 Hatzionut Avenue. The inner gardens are only open in the morning, so start there. The old Technion is in the Hadar quarter. It is now MadaTech, a science museum, and the palm stands outside in front of it with a sign. The Forty Oaks are a trip of their own, in Carmel Park about a kilometre south of the University of Haifa. There is a camping ground beside the grove, and from the edge of the hill you look out over the fields of the valley below. A trail with blue marks runs through the grove. East of it, in a meadow, is an old stone well five metres deep that carries the same name. According to the legend the forty holy fathers meet here one Friday night in the year. The grove is still holy to the Druze, so be quiet and leave no litter.",
 faq=[("Where is the tree that Einstein planted?", "In front of the old Technion building on Balfour Street, which is now the MadaTech science museum. A sign stands beside it."),
      ("Can you visit the cypresses of the Shrine of the Báb?", "Yes, for free. The inner gardens are open from 9:00 to 12:00, with the entrance at 80 Hatzionut Avenue."),
      ("What are the Forty Oaks?", "A grove of about forty old oaks on Mount Carmel that is holy to the Druze.")])
new("beersheba", "Beersheba", BSV, "brs_001", "brs_001",
 intro="In the Book of Genesis Abraham digs a well at Beersheba and plants a tamarisk. The city still has a well with his name, on the edge of the Old City, and beside it grows a tamarisk that people call Abraham's. It is about 80 years old, so it is the name that is ancient and not the tree. A visitor centre around the well tells the story.",
 meta="Abraham's Tamarisk in Beersheba, Israel, the tree beside Abraham's Well that carries on a story from the Book of Genesis.",
 answer="The remarkable tree of Beersheba is Abraham's Tamarisk, which grows beside the visitor centre of Abraham's Well at the edge of the Old City.",
 context="The well lies on the north bank of the Beersheba stream, at 2 Hebron Road. You visit it with a guided tour in five stops, the courtyard of the well among them, in Hebrew or English, and the centre asks you to book. The tamarisk stands at the side of the building. Scholars think the tree in the Bible was this same species, the athel, which grows along dry river beds in the desert and can take salty ground. Its leaves are so small that the twigs look like pine needles. The tree by the well was about 60 years old when a survey of old trees counted it in 2005. It was ten metres high then and its crown was as wide as it was tall. The foresters of the Jewish National Fund had already treated it to keep it going. The shops and restaurants of the Old City begin straight ahead of the centre, along KKL Street.",
 faq=[("Where is Abraham's Tamarisk?", "Beside the visitor centre of Abraham's Well, 2 Hebron Road, Beersheba."),
      ("Did Abraham plant it?", "No. The Bible says he planted a tamarisk here, and this tree is named after that story. It is about 80 years old."),
      ("Do you need to book?", "Yes, the well is visited with a guided tour.")])
