"""Writes the three files of the famous single trees of 2026-12-30 (written, places, titles).
Run: python3 data/research/famous-dec30-source.py
One to three trees people already know by name, in countries where the map was empty. Leads:
data/research/famous-trees-empty-countries-2026-12-30.json. Facts only, sources per tree; every
pin was looked at on Esri World Imagery. Skipped for safety or because the tree is gone: LOG.md."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
def a(text, lo, hi): return dict(age_estimate=text, age_min=lo, age_max=hi)
W = "https://en.wikipedia.org/wiki/"
WD = "https://www.wikidata.org/wiki/"
OSM = "https://www.openstreetmap.org/node/"
PLACE = {
"outapi": ("Outapi", "Namibia", "Outapi is a town in the far north of Namibia, close to the border with Angola."),
"grootfontein": ("Grootfontein", "Namibia", "Grootfontein is a farming town in the north of Namibia."),
"mubende": ("Mubende", "Uganda", "Mubende is a town on the road from Kampala to Fort Portal, in the middle of Uganda."),
"entebbe": ("Entebbe", "Uganda", "Entebbe is a town on Lake Victoria, south of Kampala, and most visitors to Uganda land here."),
"artigas": ("Artigas", "Uruguay", "Artigas is a city in the far north of Uruguay, across the river from Brazil."),
"villa-soriano": ("Villa Soriano", "Uruguay", "Villa Soriano is one of the oldest villages of Uruguay, in the west of the country."),
"agraciada": ("Agraciada", "Uruguay", "Agraciada is a village near the river Uruguay, in the west of the country, and its beach is a national monument."),
"prizren": ("Prizren", "Kosovo", "Prizren is an old city in the south of Kosovo, on the river Bistrica."),
"bukosh": ("Bukosh", "Kosovo", "Bukosh is a village near Vushtrri, in the north of Kosovo."),
"likoshan": ("Likoshan", "Kosovo", "Likoshan is a village near Drenas, in the Drenica region of Kosovo."),
"aprokumase": ("Aprokumase", "Ghana", "Aprokumase is a village near Akyem Manso, in the Eastern Region of Ghana."),
"mahajanga": ("Mahajanga", "Madagascar", "Mahajanga is a port on the north-west coast of Madagascar."),
"morondava": ("Morondava", "Madagascar", "Morondava is a town on the west coast of Madagascar, near the Avenue of the Baobabs."),
"zharkent": ("Zharkent", "Kazakhstan", "Zharkent is a town in the south-east of Kazakhstan, near the border with China."),
"altyn-emel": ("Altyn-Emel", "Kazakhstan", "Altyn-Emel is a national park of desert and bare mountains in the south-east of Kazakhstan."),
"sheki": ("Sheki", "Azerbaijan", "Sheki is an old silk town at the foot of the Caucasus, in the north-west of Azerbaijan."),
"dalaba": ("Dalaba", "Guinea", "Dalaba is a town high in the Fouta Djallon hills of Guinea."),
}
T = [
("outapi", "otpq_001", "The Ombalantu Baobab", "Baobab (Adansonia digitata)", -17.511884, 14.987744, "confirmed", "OpenStreetMap tree node 2023080833, on the widest crown at the heritage centre on Esri World Imagery of February 2025.",
 "This baobab has a door. The hollow trunk has room for about 35 people, and over the years it has been a chapel, a post office, a house and a hiding place. It is 28 metres tall and 26.5 metres round, and its age is put at about 800 years. Since 2004 a small heritage centre tells its story, and that of Namibia's fight for independence.",
 "You can recognise it by the door in the enormous grey trunk. It stands inside the heritage centre in the middle of Outapi.",
 "Inside the Ombalantu Baobab Tree Heritage Centre in the town, which also has a campsite.", dict(a("about 800 years", 640, 960), girth_cm=2650, height_m=28),
 [W + "Ombalantu_baobab_tree", "https://www.republikein.com.na/nuus/ombalantu-baobab-recommended-as-national-heritage-site", OSM + "2023080833"]),
("grootfontein", "gfnq_001", "Tree 1063", "Baobab (Adansonia digitata)", -18.886302, 18.327199, "confirmed", "OpenStreetMap tree node 899364019, 21 metres from the point in Wikidata.",
 "This giant goes by a number. Tree 1063 was the first baobab in Namibia to be made a national monument, in 1951, when it was the largest one known on the country's farmland. It is more than 12 metres high and 18.5 metres round.",
 "You can recognise it by the short, very wide trunk with a stone marker beside it. It stands among thorn trees at the end of a footpath.",
 "On a private farm, open to visitors who keep to the path. A sign points the way, about 700 metres or ten minutes on foot. No camping and no fires.", dict(girth_cm=1850, height_m=12),
 ["https://tracks4africa.co.za/listings/item/w204887/giant-baobab-tree-tree-1063/", "https://www.myguidenamibia.com/baobab-trees", OSM + "899364019", "https://commons.wikimedia.org/wiki/File:Namibia_-_Baobab_Tree_01.jpg"]),
("mubende", "mubq_001", "The Nakayima Tree", "Mubende Witch Tree (Pterygota mildbraedii)", 0.575625, 31.379224, "approximate", "Published point on the hill; several large crowns stand within 60 metres of it on Esri World Imagery of May 2024.",
 "Nakayima was a priestess, and people here believe she vanished into this tree. Its roots stand up like walls and form nine rooms, each kept for a spirit. People come to pray for health, children or good fortune. The tree is about 40 metres high and said to be more than 350 years old. Its kind is even named after the place, the Mubende witch tree.",
 "You can recognise it by the tall, thin roots that stand out from the trunk like walls. It stands on top of Mubende hill, four kilometres from the town.",
 "A place of prayer with a small entrance fee. A falling branch killed five people here in 2024, and since the reopening nobody may go right up to the tree. Look from a distance and follow the caretakers.", dict(a("more than 350 years, by tradition", 350, 650), height_m=40),
 [W + "Nakayima_Tree", "https://apps.worldagroforestry.org/usefultrees/pdflib/Pterygota_mildbraedii_UGA.pdf", "https://www.monitor.co.ug/uganda/news/national/nakayima-tree-shrine-reopens-to-devotees-amid-safety-concerns-4937060", "https://nilepost.co.ug/news/244317/mubende-district-sets-tough-conditions-ahead-of-reopening-nakayima-tree-to-visitors"]),
("entebbe", "entq_001", "The Freedom Tree", "Antiaris (Antiaris toxicaria)", 0.06887, 32.47551, "confirmed", "The middle of a single very wide crown on Esri World Imagery of January 2026, 15 metres from the point in Wikidata.",
 "Under this tree the clerks of Entebbe decided to go to work barefoot. Their king had been sent into exile in 1953, and they would wear no shoes until he came back, which he did in 1955. On Saturday afternoons a car drove round the town ringing bells, and people gathered here to talk about independence. Uganda became independent in 1962, and people still call it Omuti gw'Eddembe, the freedom tree.",
 "You can recognise it by the tall pale trunk that flares into ridges at the foot, with a round stone plaque in front. It stands alone on a lawn in the town.",
 "Free, on a grass field in the middle of Entebbe.", {},
 ["https://www.newvision.co.ug/news/1226374/tree-peace-bimeeza-evolved", "https://crossculturalfoundation.or.ug/?p=5027", WD + "Q121501044", "https://apps.worldagroforestry.org/usefultrees/pdflib/Antiaris_toxicaria_UGA.pdf"]),
("artigas", "atgq_001", "The Ibirapitá of Artigas", "Yellow Poinciana (Peltophorum dubium)", -30.40481, -56.46471, "approximate", "The large crown in front of the bus terminal on Esri World Imagery of July 2024; the sources give the corner, not a point.",
 "They lit bonfires around this tree at night to keep it alive. It came in 1915 as a young shoot from Paraguay, from the tree that José Artigas, Uruguay's national hero, is said to have sat under in exile. The north of Uruguay was cold for it, so it got its fires, and later a new spot by the station. It flowered for the first time in 1942.",
 "You can recognise it by the low, very wide crown behind a chain, with a bust of Artigas beside it. It stands opposite the bus terminal.",
 "Free, on the corner in front of the bus terminal.", a("a shoot planted in 1915", 111, 116),
 ["https://es.wikipedia.org/wiki/Ibirapit%C3%A1_de_Artigas", "https://www.gub.uy/ministerio-educacion-cultura/patrimonio-uruguay/guia-actividades-dia-del-patrimonio-2025/region-norte/artigas"]),
("villa-soriano", "vsrq_001", "The Timbó of Villa Soriano", "Pacara Earpod Tree (Enterolobium contortisiliquum)", -33.404333, -58.325222, "confirmed", "Published point, in the middle of a single wide crown on Esri World Imagery of October 2020.",
 "This tree has become the emblem of its village. It was planted in 1904, on a corner plot in Villa Soriano, and it has grown much wider than it is high.",
 "You can recognise it by the wide, low dome of its crown. It has a grassy corner plot to itself at the edge of the village.",
 "Easy to see from the street, behind a low fence.", a("planted in 1904", 122, 122),
 ["https://www.xn--lamaana-7za.uy/?p=56076", WD + "Q42993416", "https://commons.wikimedia.org/wiki/File:TIMBO..1...VILLA_SORIANO..SORIANO..URUGUAY.JPG"]),
("agraciada", "agrq_001", "The Fig of the Thirty-Three", "Higueron (Ficus luschnathiana)", -33.814988, -58.427979, "confirmed", "OpenStreetMap tree node 3243016885, on the only crown inside a loop of the road on Esri World Imagery of October 2025.",
 "On 19 April 1825 a small band of men landed on this beach to free their country from Brazil. Uruguay calls them the Thirty-Three, and a fig tree stood where they came ashore. The beach and its fig are a national monument. The tree you see now is said to be a shoot of the old one.",
 "You can recognise it by the flat, spreading crown on a short trunk. It stands alone in a circle of grass, with the road looping around it.",
 "Free, a short walk from the beach.", {},
 ["https://es.wikipedia.org/wiki/Playa_de_la_Agraciada", "https://impo.com.uy/bases/resoluciones-originales/988-1976", "https://jardinbotanico.montevideo.gub.uy/node/88/ficus-luschnathiana-miq-miq", OSM + "3243016885"]),
("prizren", "pzrq_001", "The Marash Plane", "Oriental Plane (Platanus orientalis)", 42.212035, 20.745553, "confirmed", "OpenStreetMap tree node 9726437617, 9 metres from the point in Wikidata.",
 "The man who founded the dervish lodge here is said to have planted this plane himself. The lodge is gone, but the tree still shades the little park by the river. It is over 400 years old and nearly 21 metres high, and it has been protected since 1959.",
 "You can recognise it by the swollen foot of the trunk and one thick limb that reaches out low. It stands behind a red fence in the Marash park.",
 "Free, in the park beside the river, a walk upstream from the old centre.", dict(a("over 400 years", 400, 500), height_m=21),
 [W + "Marash_Maple", WD + "Q31666614", OSM + "9726437617"]),
("bukosh", "bkoq_001", "The Bukoshi Oak", "Oak (Quercus sp.)", 42.803972, 20.925889, "approximate", "Published point at the edge of a group of trees on Esri World Imagery of August 2025.",
 "People in Bukosh tell the age of this oak by the railway. When work on the line to Mitrovica began, they say, it was a sapling beside a spring, and the line was finished in 1874. The spring has become a well. For years herds waited out the midday heat in its shade. It is now 22 metres high and 3.1 metres round.",
 "You can recognise it by the straight dark trunk and tall crown, with a well close by. It stands at the edge of a field in Bukosh.",
 "In open country at the edge of the village.", dict(a("a sapling around 1870, by tradition", 150, 165), girth_cm=310, height_m=22),
 ["https://sq.wikipedia.org/wiki/Lisi_i_Bukoshit", "https://www.ammk-rks.net/assets/cms/uploads/files/Biodiversiteti/Zonat_e_Mbrojtura_2020.pdf"]),
("likoshan", "lksq_001", "The Six Oaks of Likoshan", "Downy Oak (Quercus pubescens)", 42.702293, 20.900982, "approximate", "The place marked 6 Lisat in OpenStreetMap; the trees stand on the grass near the road.",
 "Six oaks grow here out of a single root, packed so close that people call them the crowded six. They have been a protected natural monument since 2006. On 28 February 1998 the Kosovo Liberation Army fought its first battle beside them.",
 "You can recognise them by the six trunks that rise side by side from one foot. They stand on a lawn beside a path in the village.",
 "Free, beside the road in the village.", {},
 [W + "Six_Oaks_of_Likoshan", "https://www.ammk-rks.net/assets/cms/uploads/files/Biodiversiteti/Zonat_e_Mbrojtura_2020.pdf"]),
("aprokumase", "akmq_001", "The Big Tree of Oda", "Baku (Tieghemella heckelii)", 5.840667, -0.820361, "approximate", "Point given with two photographs of the tree from 2014; under closed forest it cannot be told apart from above.",
 "People say only one branch has ever fallen from this tree, in 1962. It stands in the rainforest and is about 66 metres high. In Ghana it is known as the biggest tree in West Africa. A hunter is said to have found it in 1606, following strange voices. People still leave coins and schnapps at its foot and pray.",
 "You can recognise it by the straight, pale trunk that rises far above the forest. It stands at the end of a trail from the visitor centre.",
 "In the Esen Epam forest reserve, along a trail that starts opposite the visitor centre near Aprokumase.", dict(a("over 400 years, by estimate", 400, 500), height_m=66),
 ["https://www.graphic.com.gh/features/opinion/ghana-news-the-big-tree-a-living-monument-in-ghana.html", "https://voyagesafriq.com/2021/06/24/tourism-minister-targets-3000-visitors-yearly-redeveloped-big-tree-tourist-site/", W + "The_Big_Tree_(Oda)"]),
("mahajanga", "mjgq_001", "The Great Baobab of Mahajanga", "Baobab (Adansonia digitata)", -15.721582, 46.305038, "confirmed", "OpenStreetMap tree node 672951291, on the wide crown at the roundabout on Esri World Imagery of May 2025.",
 "Traffic in Mahajanga goes around this baobab, and so do its visitors, seven times by custom. Touching it is taboo. It is 21 metres round and long passed for 700 years or more. In 2023 scientists dated its wood and came to about 275 years. The trunk turned out to be six stems that have grown into one.",
 "You can recognise it by the massive, folded trunk in the middle of a roundabout. It stands at the end of the avenue by the sea.",
 "Free, on a roundabout near the seafront. Do not touch the trunk.", dict(a("about 275 years, by radiocarbon dating", 250, 300), girth_cm=2123),
 ["https://studia.reviste.ubbcluj.ro/index.php/chemia/article/view/7726", "https://agritrop.cirad.fr/604217", OSM + "672951291"]),
("morondava", "mvdq_001", "The Baobabs in Love", "Baobab (Adansonia sp.)", -20.21154, 44.399963, "confirmed", "OpenStreetMap tree node 893144649, 17 metres from the GPS of a photograph of the tree (Commons, August 2021).",
 "Two baobabs stand here wound around each other like a couple. The story goes that they were a boy and a girl who were not allowed to marry, and who asked the gods to keep them together. Couples come to ask a blessing. They stand a few kilometres from the famous Avenue of the Baobabs.",
 "You can recognise them by the two smooth trunks twisted around each other. They stand in a sandy clearing in the bush.",
 "Down a sandy track off the road north from Morondava. A small fee may be asked.", {},
 ["https://wondermondo.com/baobab-amoureux-baobabs-in-love", "https://www.lonelyplanet.com/points-of-interest/baobab-amoureux/1628499", "https://www.vivytravel.com/?p=16447", OSM + "893144649"]),
("zharkent", "zhkq_001", "Auliyeagash, the Holy Tree", "Elm (Ulmus sp.)", 44.23781, 79.84513, "approximate", "OpenStreetMap attraction node 6604540285 (Kieli Agash) at the edge of the grove, 75 metres from the point in Wikidata.",
 "A merchant called Baibosyn is said to have pushed his staff into the ground here for the night, and by morning it was a young tree. That is the story of this elm on the old Silk Road. People say it is more than 700 years old. It takes five or six people to reach around it, and a keeper looks after it and tells visitors its story.",
 "You can recognise it by the huge trunk in a grove of younger elms, reached by a paved path with benches.",
 "Free, along a paved path. It is a holy place, about 12 kilometres from the village of Koktal.", dict(a("more than 700 years, by tradition", 300, 700), girth_cm=650),
 ["https://archaeology.kz/eng/heritages/440-aulie-agash", "https://welcome.kz/en/info-cities/zhetysu-oblast/aulie-agash", OSM + "6604540285"]),
("altyn-emel", "alyq_001", "The Willow of Kosbastau", "Willow (Salix sp.)", 43.922644, 78.790055, "confirmed", "OpenStreetMap tree node 4901660907, beside the ranger post on Esri World Imagery of March 2026.",
 "This willow is so old that its trunks need props to stay up. Together they measure 15 metres round. It grows by a spring in the desert, next to a ranger post, and people here hold it sacred. They say it is 700 years old, and harming it is a grave offence.",
 "You can recognise it by the thick, crooked trunks that lean on supports. It stands beside the ranger's house at the Kosbastau spring.",
 "Inside Altyn-Emel National Park. You need a permit from the visitor centre in Basshi.", dict(a("700 years, by tradition", 300, 700), girth_cm=1500),
 ["https://welcome.kz/en/info-cities/zhetysu-oblast/kosbastau-tract", "https://wildticketasia.com/644-700-year-old-willow-in-altyn-emel-park.html", OSM + "4901660907"]),
("sheki", "shkq_001", "The Khan's Planes", "Oriental Plane (Platanus orientalis)", 41.204272, 47.197664, "confirmed", "OpenStreetMap tree node 3184712492 (Iki Cinar, two planes), in front of the palace.",
 "These two planes were here long before the palace behind them. They are said to have been planted in 1530, and the khan's summer palace came more than two centuries later. Of the old garden only they are left. The one called the Khan's Plane is 34 metres high.",
 "You can recognise them by their sheer size, in the garden in front of the painted palace. One stands right beside the square pool.",
 "In the garden of the Palace of the Sheki Khans. The palace has a ticket booth.", dict(a("planted in 1530, by tradition", 450, 496), height_m=34),
 ["https://az.wikipedia.org/wiki/Xan_%C3%87inar%C4%B1_(%C5%9E%C9%99ki)", "https://sheki.heritage.org.az/heritage/1", "https://wuf13.az/en/treasures-of-azerbaijan/nature/0071/Oriental-Plane-Tree", OSM + "3184712492"]),
("dalaba", "dlbq_001", "The Kouratier of Dalaba", "Guinea Plum (Parinari excelsa)", 10.688466, -12.265697, "confirmed", "OpenStreetMap tree node 13915036788, beside a single wide crown on Esri World Imagery of December 2023.",
 "This tree has a balcony. It stands on the edge of a hill behind the Hôtel du Fouta, and a white balustrade runs around its foot, with the valleys of the Fouta Djallon below. It is over a hundred years old, and kouratier is the local name for its kind, the Guinea plum.",
 "You can recognise it by the wide, round crown above a white balustrade. It stands at the end of a path behind the hotel.",
 "Behind the Hôtel du Fouta, on foot or by car from the centre of Dalaba.", a("over 100 years", 100, 200),
 ["https://fr.wikipedia.org/wiki/Kouratier", "https://commons.wikimedia.org/wiki/Category:Kouratier", OSM + "13915036788"]),
]
PH = json.load(open(os.path.join(H, "famous-dec30-photos.json"), encoding="utf-8"))
low = lambda n: "the " + n[4:] if n.startswith("The ") else n
SHARED = ("Ages of famous trees are often stories passed on by the people who live near them, and a number that sounds exact can still be a guess. A thick trunk alone says little about age, because some trees grow fast in a warm, wet place and others hardly at all in a dry one. "
    "Many trees that people know by name stand where people already came together, beside a church or a shrine, on a square, at a spring or along an old road. That is often why nobody cut them down. "
    "The ground around an old tree is part of it, because the finest roots lie just under the surface. Many feet press that soil hard. Stay on the path where there is one, and leave the bark as it is.")
PL = {"The Baobabs in Love", "The Khan's Planes", "The Six Oaks of Likoshan"}
out, places = [], {}
for p, i, name, sp, la, lo, prec, pin, story, rec, access, x, src in T:
    city, country, first = PLACE[p]
    t = dict(place=p, id=i, name=name, species=sp, age_estimate="", age_min=None, age_max=None); t.update(x)
    if t["age_estimate"]: t["age_basis"] = "source"
    t["location"] = dict(address="%s, %s" % (city, country), latitude=la, longitude=lo, neighbourhood=city)
    t.update(story=story, how_to_recognise=rec, access=access, location_precision=prec, pin_source=pin, curation_status="flagged",
        verify_notes="One of the famous single trees of 2026-12-30. Life: aerial photograph of the date named in pin_source, or recent reports in the sources. Travel advice of the Dutch government read the same day: yellow or green for this area.", verified_sources=src)
    t["photo"] = PH.get(i, dict(status="missing")); out.append(t)
    n, are = low(name), "are" if name in PL else "is"
    g, h = t.get("girth_cm"), t.get("height_m")
    size = " and ".join(([("%.1f metres round" % (g / 100)).replace(".0 ", " ")] if g else []) + (["%d metres tall" % h] if h else []))
    lead = "The famous old tree of %s is %s%s." % (city, n, ", " + size if size else "") if are == "is" else "The famous old trees of %s are %s." % (city, n)
    aged = " Its age is given as %s." % t["age_estimate"] if t["age_estimate"] and are == "is" and "plant" not in t["age_estimate"] and "sapling" not in t["age_estimate"] else ""
    S = story.split(". ")
    intro = first + " " + lead + aged
    for e in (rec.split(". ", 1)[-1], S[0] + ".", S[1].rstrip(".") + ".", access):
        if len(intro.split()) < 60 and e not in intro: intro += " " + e
    ctx = story + " " + rec + " " + SHARED
    while len(ctx.split()) > 200: ctx = ctx.rsplit(". ", 1)[0] + "."
    faq = [dict(q="How old %s %s?" % (are, n), a=t["age_estimate"][0].upper() + t["age_estimate"][1:] + "." if t["age_estimate"] else "No age is on record.")]
    if size and are == "is": faq.append(dict(q="How big is it?", a="It is %s." % size))
    faq.append(dict(q="Can I visit %s?" % ("them" if are == "are" else "it"), a=access))
    places[p] = dict(city=city, country=country, status="needs_curation", intro=intro, meta_description=lead + (aged if len(lead + aged) < 155 else ""), question_meta=lead, question_answer=lead + " " + access, question_context=ctx, faq=faq)
    assert 60 <= len(intro.split()) <= 100 and 150 <= len(ctx.split()) <= 200, (p, len(intro.split()), len(ctx.split()))
N = {  # nl de fr es it pt ja ko
"otpq_001": ["De baobab van Ombalantu", "Der Ombalantu-Baobab", "Le baobab d'Ombalantu", "El baobab de Ombalantu", "Il baobab di Ombalantu", "O baobá de Ombalantu", "オンバランツのバオバブ", "옴발란투의 바오바브"],
"gfnq_001": ["Boom 1063", "Baum 1063", "L'arbre 1063", "El árbol 1063", "L'albero 1063", "A árvore 1063", "1063番の木", "1063번 나무"],
"mubq_001": ["De Nakayimaboom", "Der Nakayima-Baum", "L'arbre de Nakayima", "El árbol de Nakayima", "L'albero di Nakayima", "A árvore de Nakayima", "ナカイマの木", "나카이마 나무"],
"entq_001": ["De vrijheidsboom", "Der Freiheitsbaum", "L'arbre de la liberté", "El árbol de la libertad", "L'albero della libertà", "A árvore da liberdade", "自由の木", "자유의 나무"],
"atgq_001": ["De ibirapitá van Artigas", "Der Ibirapitá von Artigas", "L'ibirapitá d'Artigas", "El ibirapitá de Artigas", "L'ibirapitá di Artigas", "O ibirapitá de Artigas", "アルティガスのイビラピタ", "아르티가스의 이비라피타"],
"vsrq_001": ["De timbó van Villa Soriano", "Der Timbó von Villa Soriano", "Le timbó de Villa Soriano", "El timbó de Villa Soriano", "Il timbó di Villa Soriano", "O timbó de Villa Soriano", "ビジャ・ソリアノのティンボ", "비야 소리아노의 팀보"],
"agrq_001": ["De vijgenboom van de Drieëndertig", "Der Feigenbaum der Dreiunddreißig", "Le figuier des Trente-Trois", "El higuerón de los Treinta y Tres", "Il fico dei Trentatré", "A figueira dos Trinta e Três", "三十三人のイチジク", "33인의 무화과나무"],
"pzrq_001": ["De plataan van Marash", "Die Platane von Marash", "Le platane de Marash", "El plátano de Marash", "Il platano di Marash", "O plátano de Marash", "マラシュのプラタナス", "마라시의 플라타너스"],
"bkoq_001": ["De eik van Bukosh", "Die Eiche von Bukosh", "Le chêne de Bukosh", "El roble de Bukosh", "La quercia di Bukosh", "O carvalho de Bukosh", "ブコシュのオーク", "부코시의 참나무"],
"lksq_001": ["De zes eiken van Likoshan", "Die sechs Eichen von Likoshan", "Les six chênes de Likoshan", "Los seis robles de Likoshan", "Le sei querce di Likoshan", "Os seis carvalhos de Likoshan", "リコシャンの六本のオーク", "리코샨의 여섯 참나무"],
"akmq_001": ["De Grote Boom van Oda", "Der Große Baum von Oda", "Le Grand Arbre d'Oda", "El Gran Árbol de Oda", "Il Grande Albero di Oda", "A Grande Árvore de Oda", "オダの大木", "오다의 큰 나무"],
"mjgq_001": ["De grote baobab van Mahajanga", "Der große Baobab von Mahajanga", "Le grand baobab de Majunga", "El gran baobab de Mahajanga", "Il grande baobab di Mahajanga", "O grande baobá de Mahajanga", "マハジャンガの大バオバブ", "마하장가의 큰 바오바브"],
"mvdq_001": ["De verliefde baobabs", "Die verliebten Baobabs", "Les baobabs amoureux", "Los baobabs enamorados", "I baobab innamorati", "Os baobás apaixonados", "愛し合うバオバブ", "사랑에 빠진 바오바브"],
"zhkq_001": ["Auliyeagash, de heilige boom", "Auliyeagash, der heilige Baum", "Auliyeagash, l'arbre sacré", "Auliyeagash, el árbol sagrado", "Auliyeagash, l'albero sacro", "Auliyeagash, a árvore sagrada", "聖なる木アウリエアガシュ", "성스러운 나무 아울리에아가시"],
"alyq_001": ["De wilg van Kosbastau", "Die Weide von Kosbastau", "Le saule de Kosbastau", "El sauce de Kosbastau", "Il salice di Kosbastau", "O salgueiro de Kosbastau", "コスバスタウのヤナギ", "코스바스타우의 버드나무"],
"shkq_001": ["De platanen van de khan", "Die Platanen des Khans", "Les platanes du khan", "Los plátanos del kan", "I platani del khan", "Os plátanos do cã", "ハーンのプラタナス", "칸의 플라타너스"],
"dlbq_001": ["De kouratier van Dalaba", "Der Kouratier von Dalaba", "Le kouratier de Dalaba", "El kouratier de Dalaba", "Il kouratier di Dalaba", "O kouratier de Dalaba", "ダラバのクラティエ", "달라바의 쿠라티에"],
}
assert set(N) == {t["id"] for t in out}
titles = {l: {i: n[k] for i, n in N.items()} for k, l in enumerate("nl de fr es it pt ja ko".split())}
for n, d in (("written", out), ("places", places), ("titles", titles)):
    json.dump(d, open(os.path.join(H, "famous-dec30-%s.json" % n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "trees", max(len(t["how_to_recognise"]) for t in out), sum(t["photo"]["status"] == "approved" for t in out), "photos")
