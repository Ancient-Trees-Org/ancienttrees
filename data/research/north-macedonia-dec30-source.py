"""Writes the three North Macedonia files of 2026-12-30 (written, places, titles).
Run: python3 data/research/north-macedonia-dec30-source.py
Facts: the lists of natural rarities and natural monuments and the article per tree on
Macedonian Wikipedia, which retell the state studies of 2021 (facts only, never text).
Pins: those articles, photograph geotags and OpenStreetMap, each looked at on Esri
World Imagery on 2026-12-30. Crown widths come from the studies."""
import json, os, urllib.parse
H = os.path.dirname(os.path.abspath(__file__))
W = lambda t: "https://mk.wikipedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"))
RAR, MONU = W("Список на природни реткости во Македонија"), W("Список на споменици на природата на Македонија")
PLANE, DOWNY = "Oriental Plane (Platanus orientalis)", "Downy Oak (Quercus pubescens)"
dm = lambda d, m, s: round(d + m / 60 + s / 3600, 6)
C, U = "https://commons.wikimedia.org/wiki/File:", "https://upload.wikimedia.org/wikipedia/commons/"
T = [
("ohrid", "ohq_001", "The Old Plane of Ohrid", PLANE, 41.11602, 20.800258, "confirmed", "OpenStreetMap tree node 4429089292 (Old plane tree), 2 m from the published point; crown on Esri World Imagery of October 2022.",
 "Legend says Saint Clement of Ohrid planted this plane himself, which would make it more than 1,100 years old. Another legend says the 15th century. The trunk is 6.2 metres round and hollow, and storms in 2012 tore off a big branch and part of the stem. It stands on Kruševska Republika square, in the old bazaar.",
 "You can recognise it by the hollow, propped-up trunk inside a low stone wall. It stands on Kruševska Republika square in the old bazaar.",
 "Free, on the square at all hours.", dict(girth_cm=620, height_m=24, age_estimate="between 500 and 1,100 years, by legend"), "Охридски чинар", RAR),
("ohrid", "ohq_002", "The Plane at the Pensioners' Club", PLANE, dm(41, 6, 44.1), dm(20, 48, 26.2), "approximate", "Point of the state decision of June 2021; several plane crowns stand together there on Esri World Imagery of October 2022.",
 "Ohrid protected six planes one by one in 2021, after they had been listed together since 1967. This one stands by the building of the pensioners' association, and the plane at the Red Cross is its neighbour, less than twenty metres away.",
 "You can recognise it by its place, beside the building of the pensioners' association. The plane at the Red Cross stands next to it.",
 "Free, beside the street.", {}, None, RAR),
("ohrid", "ohq_003", "The Red Cross Plane", PLANE, dm(41, 6, 44.6), dm(20, 48, 25.9), "approximate", "Point of the state decision of June 2021; several plane crowns stand together there on Esri World Imagery of October 2022.",
 "This plane is known by the building beside it, the Red Cross of Ohrid. It is one of six planes in the town that were protected together in 1967 and got a decision of their own in 2021.",
 "You can recognise it by its place, beside the Red Cross building. The plane at the pensioners' club stands next to it.",
 "Free, beside the street.", {}, None, RAR),
("ohrid", "ohq_004", "The Voska Plane", PLANE, dm(41, 7, 12.9), dm(20, 47, 17.6), "confirmed", "Point of the state decision of June 2021, on a single large crown on Esri World Imagery of October 2022.",
 "The streets of the Voska quarter part around this plane, on the western side of Ohrid. It has been protected since 1967.",
 "You can recognise it by the crown, the largest at this junction in the Voska quarter.",
 "Free, beside the street.", {}, None, RAR),
("ohrid", "ohq_005", "The Plane of Gorna Vlaška Maala", PLANE, dm(41, 7, 13.1), dm(20, 48, 48.2), "approximate", "Point of the state decision of June 2021; the crown stands a few metres east of it on Esri World Imagery of November 2022.",
 "Gorna Vlaška Maala is the upper Vlach quarter of Ohrid, and this is its plane. It has been protected since 1967.",
 "You can recognise it by its crown over the street in Gorna Vlaška Maala, against a row of houses.",
 "Free, beside the street.", {}, None, RAR),
("ohrid", "ohq_006", "The Košišta Plane", PLANE, dm(41, 7, 1.2), dm(20, 47, 52.8), "approximate", "Point of the state decision of June 2021; the crown stands just south of it on Esri World Imagery of October 2022.",
 "This plane stands in Košišta, a quarter just north of Ohrid's old town. It has been protected since 1967 and has had a state decision of its own since 2021.",
 "You can recognise it by the crown over the small square in Košišta.",
 "Free, beside the street.", {}, None, RAR),
("ohrid", "ohq_007", "The Plane on the Roundabout Road", PLANE, dm(41, 6, 45.3), dm(20, 48, 32.5), "confirmed", "Point of the state decision of June 2021, on a single large crown on Esri World Imagery of November 2022.",
 "Traffic in the centre of Ohrid passes right under this plane, a few steps from a roundabout. It is one of six in the town that have been protected since 1967.",
 "You can recognise it by its place, on its own beside the road, a few steps from the roundabout.",
 "Free, beside the street.", {}, None, RAR),
("teovo", "tvq_001", "The Plane of Teovo", PLANE, 41.578382, 21.572095, "confirmed", "Published point, on a single large crown on Esri World Imagery of July 2023.",
 "Teovo sits down under this plane, on the benches around its trunk in the middle of the village. The trunk is 7.56 metres round, and 9.74 at the ground. Villagers say it was planted in 1478. A study in 2021 counted rings in a core from the trunk and came to about 640 years.",
 "You can recognise it by the enormous trunk inside a six-sided wall with benches. It stands in front of the church of Saint Athanasius.",
 "Free, on the village square.", dict(girth_cm=756, age_estimate="about 550 to 640 years, by tradition and a 2021 study", age_min=540, age_max=640), "Теовски чинар", RAR),
("koleshino", "klq_001", "The Planes of Kolešino", PLANE, 41.38275, 22.81225, "approximate", "Published point moved about 18 metres east onto the crowns on Esri World Imagery of July 2024.",
 "These two planes stand so close that somebody built a house and a garage against one of them. They are 6.6 and 6.3 metres round, and the taller one reaches 28 metres. A study in 2021 took cores from both trunks and put them at about 765 and 750 years.",
 "You can recognise them as the pair of giant planes beside the stream, one with a house against its trunk. They stand on the northern edge of the village.",
 "Free, beside the village road.", dict(girth_cm=660, height_m=28, age_estimate="about 750 to 765 years, by a 2021 study", age_min=700, age_max=800), "Колешински чинари", RAR),
("radovish", "rdq_001", "The Plane of Radoviš", PLANE, 41.641583, 22.459534, "confirmed", "OpenStreetMap node 4817169758 (Javor, the local word for plane), on one crown about 35 metres across on Esri World Imagery of October 2021. The point in the Wikipedia article lies 800 metres off, in a park without such a crown.",
 "The crown of this plane covers a whole block of the old town, about 35 metres from side to side. Three thick limbs carry it. The trunk is six metres round at chest height and almost eight at the ground. Two studies put it at 607 and about 625 years.",
 "You can recognise it by the three thick limbs and the crown over the roofs. It stands inside a low stone wall in the old part of town.",
 "Free, in the street.", dict(girth_cm=600, height_m=24, age_estimate="about 607 to 625 years, by two studies", age_min=600, age_max=630), "Радовишки чинар", RAR),
("tetovo", "ttq_001", "The Plane of Tetovo", PLANE, 42.002953, 20.952714, "approximate", "Published point; the wood around it hides which crown is the plane on Esri World Imagery of May 2025.",
 "People kept pruning this plane until its trunk was bare to 15 metres, and all three of its great limbs start above that. It is the largest tree in Tetovo, 27 metres high and 6.3 metres round. It stands just above the Arabati Baba Tekke, beside the Muslim cemetery. A study in 2021 put it at about 447 years.",
 "You can recognise it by the long trunk that only branches at 15 metres. It stands inside a metal fence just above the Arabati Baba Tekke.",
 "By the road above the Arabati Baba Tekke. The tree itself is behind a fence.", dict(girth_cm=630, height_m=27, age_estimate="about 447 years, by a 2021 study", age_min=400, age_max=500), "Тетовски чинар", RAR),
("magarevo", "mgq_001", "The Church Plane of Magarevo", PLANE, 41.044094, 21.235645, "approximate", "The churchyard, at the spot where a photograph was taken under its planes in June 2025 (Commons, Црква Св. Димитриј - Магарево 15). Which of the planes is the oldest one is not settled by it.",
 "The branches of this plane twist and fork like antlers, six metres above the churchyard of Magarevo. In summer the village sits in its shade. It is 5.4 metres round and the oldest of the planes around the church. A study counted its rings from a core and came to about 420 years.",
 "You can recognise it by the stone wall around its trunk, 5.4 metres round. It is the largest plane in the churchyard, on the right-hand side near the basin.",
 "In the churchyard of Saint Demetrius.", dict(girth_cm=540, height_m=20, age_estimate="about 420 years, by a core study", age_min=380, age_max=460, location_site=dict(name="Churchyard of Saint Demetrius", radius_m=40)), "Магаревски чинар", RAR),
("krivogashtani", "kgq_001", "The Heron Oak of Krivogaštani", "Pedunculate Oak (Quercus robur)", 41.337483, 21.328683, "confirmed", "Published point, on a single large crown in the cemetery on Esri World Imagery of May 2025.",
 "Ten pairs of grey herons have been counted nesting high in this oak. It stands in the middle of the village cemetery, beside the church of Saint Demetrius, and its crown is 34 metres across at the widest. An age of about 632 years is given for it, worked out from 24 rings in a core of six centimetres, so take that number loosely.",
 "You can recognise it by the crown, up to 34 metres across, on three very thick limbs. It is the only big tree among the graves.",
 "In the village cemetery beside the church. Keep to the paths between the graves.", dict(age_estimate="several centuries, about 632 years by a 2021 study"), "Блатен даб (Кривогаштани)", RAR),
("lesnovo", "lsq_001", "The Black Mulberry of Lesnovo", "Black Mulberry (Morus nigra)", 42.013299, 22.228411, "approximate", "Lesnovo Monastery in OpenStreetMap (way 181986735). The point in the Wikipedia article lies in a bare field 400 metres off.",
 "This mulberry has lain down with age and still bears fruit every summer. It is held to be the oldest mulberry in the country, between 450 and 600 years by its rings, and its trunk is partly hollow. It grows in the walled yard of Lesnovo Monastery.",
 "You can recognise it by the bent, leaning trunk with dark, scaly bark. It stands in the walled yard of the monastery and is only eight or nine metres high.",
 "In the yard of Lesnovo Monastery.", dict(height_m=8, age_estimate="450 to 600 years, by ring studies", age_min=450, age_max=600, location_site=dict(name="Yard of Lesnovo Monastery", radius_m=70)), "Црна дудинка (Лесново)", RAR),
("beli", "bzk_001", "The Oak of Beli Monastery", DOWNY, 41.93705, 22.372367, "confirmed", "GPS of a photograph of the tree (Commons, October 2020), 25 metres from the published point.",
 "Under this oak lie two large boulders that people here call the stone of weeping. The tree is believed to be about 600 years old. It is 5.9 metres round and 19 metres high, and in 2003 rotten wood was cleaned out of it to help it live longer.",
 "You can recognise it by the lopsided crown and the two large boulders under it. It stands in the grounds of Beli Monastery.",
 "In the grounds of the monastery.", dict(girth_cm=590, height_m=19, age_estimate="about 600 years, by tradition", age_min=500, age_max=600), "Белски даб", RAR),
("orashac", "osq_001", "The Oak of Orašac", DOWNY, dm(42, 4, 33.5), dm(21, 48, 18.2), "confirmed", "Published point, 40 metres from the GPS of a photograph of the tree (Commons, October 2022).",
 "Half of this oak is bare, silver wood and the other half is still in leaf. It stands beside the church of Saint Elijah, outside the village of Orašac, with a trunk of more than six metres round. The state protected it in 1967.",
 "You can recognise it by the dead, silvery limbs above a green crown. It stands beside the church of Saint Elijah, at the end of a dirt road.",
 "Beside the church, along a dirt road off the road from Kumanovo to Sveti Nikole.", dict(girth_cm=600, height_m=20), "Орашачки даб", MONU),
("kalishta", "kaq_001", "The Plane of Kališta Monastery", PLANE, 41.144322, 20.649977, "confirmed", "Published point, 15 metres from the GPS of three photographs of the tree (Commons, 2022 and 2025).",
 "A sign in front of this plane says it is 870 years old. People believe it is as old as the first monks here. It leans over the courtyard of Kališta Monastery, on the shore of Lake Ohrid.",
 "You can recognise it by the leaning trunk with a great swollen foot and the sign in front of it. It stands in the monastery courtyard, against the guest house.",
 "In the monastery courtyard.", dict(age_estimate="870 years, by the sign at the tree"), "Калишки чинар", MONU),
("morodvis", "mzv_001", "The Planes of Morodvis", PLANE, 41.849667, 22.414139, "approximate", "Published point beside the Morodvis stream, on Esri World Imagery of July 2020; the five trees stand in a row along it.",
 "Five old planes follow the stream through the village of Morodvis. The thickest is 6.7 metres round and the thinnest 3.4. They are between 14 and 18 metres high.",
 "You can recognise them as the row of broad planes along the stream in the village. The thickest trunk is 6.7 metres round.",
 "Free, beside the stream.", dict(girth_cm=670, height_m=18, age_estimate="more than 100 years", age_min=100, age_max=None), "Мородвишки платани", RAR),
]
PLACE = {
"ohrid": ("Ohrid", "Ohrid is the old lake town in the south-west of North Macedonia. Seven of its planes are protected one by one, and all of them stand within about two kilometres."),
"teovo": ("Teovo", "Teovo is a village in the hills west of Veles, in the middle of North Macedonia."),
"koleshino": ("Kolešino", "Kolešino is a village near Strumica, below the Belasica mountains, in the south-east of North Macedonia."),
"radovish": ("Radoviš", "Radoviš is a town in the south-east of North Macedonia."),
"tetovo": ("Tetovo", "Tetovo is a city at the foot of the Šar Mountains, in the north-west of North Macedonia."),
"magarevo": ("Magarevo", "Magarevo is a mountain village in the municipality of Bitola, in the south of North Macedonia."),
"krivogashtani": ("Krivogaštani", "Krivogaštani is a village in the plain near Prilep, in the south of North Macedonia."),
"lesnovo": ("Lesnovo", "Lesnovo is a village at almost 900 metres near Probištip, in the east of North Macedonia, known for its monastery."),
"beli": ("Beli", "Beli is a village near Kočani, in the east of North Macedonia."),
"orashac": ("Orašac", "Orašac is a village in the municipality of Kumanovo, in the north of North Macedonia."),
"kalishta": ("Kališta", "Kališta is a village on Lake Ohrid, near Struga, in the south-west of North Macedonia."),
"morodvis": ("Morodvis", "Morodvis is a village in the municipality of Zrnovci near Kočani, in the east of North Macedonia."),
}
PH = {k: v for k, v in json.load(open(os.path.join(H, "north-macedonia-dec30-photos.json"), encoding="utf-8")).items()}
low = lambda n: "the " + n[4:] if n.startswith("The ") else n
out, by = [], {}
for place, i, name, sp, la, lo, prec, pin, story, rec, access, x, art, lst in T:
    city = PLACE[place][0]
    t = dict(place=place, id=i, name=name, species=sp, age_estimate="", age_min=None, age_max=None); t.update(x)
    if t["age_estimate"]: t["age_basis"] = "source"
    t["location"] = dict(address="%s, North Macedonia" % city, latitude=la, longitude=lo, neighbourhood=city)
    t.update(story=story, how_to_recognise=rec, access=access, location_precision=prec, pin_source=pin, curation_status="flagged",
        official_register=dict(name="North Macedonia's list of natural rarities" if lst == RAR else "North Macedonia's list of natural monuments", url=lst),
        verify_notes="Read on Macedonian Wikipedia, which cites the Official Gazette and the studies made for the protection; the ministry's own files could not be opened. Life: aerial photograph and, where there is one, a dated photograph.",
        verified_sources=([W(art)] if art else []) + [lst])
    t["photo"] = PH.get(i, dict(status="missing"))
    out.append(t); by.setdefault(place, []).append(t)
LIST = ("North Macedonia keeps two lists for single trees, one of natural monuments and one of natural rarities, and a tree gets on either by a decision printed in the Official Gazette. The first trees were protected in the 1960s. "
        "Between 2019 and 2023 many of them were measured again and moved to the list of natural rarities. For those studies foresters drilled a thin core out of the trunk and counted the rings, then worked out the rest. An age found that way is a careful estimate. "
        "Most of the listed trees are oriental planes, called \u010dinar or javor here, and they often stand on a village square, beside a stream or in a churchyard. Oaks and a single old mulberry are on the lists too.")
places = {}
for p, (city, first) in PLACE.items():
    ts = by[p]; a = ts[0]; many = len(ts) > 1; n = low(a["name"])
    g, h = a.get("girth_cm"), a.get("height_m")
    size = " and ".join(([("%.1f metres round" % (g / 100)).replace(".0 ", " ")] if g else []) + (["%d metres tall" % h] if h else []))
    lead = "The best known old tree of Ohrid is the Old Plane, 6.2 metres round and 24 metres tall, on Kru\u0161evska Republika square." if many else ("Old trees worth the walk in %s are %s%s." if a["name"].startswith("The Planes") else "The old tree of %s is %s%s.") % (city, n, ", " + size if size and not a["name"].startswith("The Planes") else "")
    aged = " Its age is given as %s." % a["age_estimate"] if a["age_estimate"] and not a["name"].startswith("The Planes") else ""
    faq = [dict(q="How old %s %s?" % ("are" if "Planes" in a["name"] else "is", n), a=(a["age_estimate"][0].upper() + a["age_estimate"][1:] + ".") if a["age_estimate"] else "No age is on record for it.")]
    if size and "Planes" not in a["name"]: faq.append(dict(q="How big is it?", a="It is %s." % size))
    faq.append(dict(q="Can I visit %s?" % ("them" if "Planes" in a["name"] else "it"), a=a["access"]))
    intro = first + " " + lead + aged
    for e in (a["how_to_recognise"].split(". ", 1)[-1], "The state has protected %s." % ("them" if "Planes" in a["name"] or many else "it"), a["story"].split(". ")[0] + ".", a["story"].split(". ")[1].rstrip(".") + "."):
        if len(intro.split()) < 60: intro += " " + e
    ctx = a["story"] + " " + LIST
    while len(ctx.split()) > 200: ctx = ctx.rsplit(". ", 1)[0] + "."
    places[p] = dict(city=city, country="North Macedonia", status="needs_curation", intro=intro, meta_description=lead + (aged if len(lead + aged) < 155 else ""), question_meta=lead, question_answer=lead + " " + a["access"], question_context=ctx, faq=faq)
    print(p, len(intro.split()), len(ctx.split()))
P = [("De plataan van", "Die Platane von", "Le platane de", "El plátano de", "Il platano di", "O plátano de", "のプラタナス", "의 플라타너스")]
def pl(name, ja, ko): return ["%s %s" % (P[0][k], name) for k in range(6)] + [ja + P[0][6], ko + P[0][7]]
N = {
"ohq_001": ["De oude plataan van Ohrid", "Die alte Platane von Ohrid", "Le vieux platane d'Ohrid", "El viejo plátano de Ohrid", "Il vecchio platano di Ocrida", "O velho plátano de Ohrid", "オフリドの古いプラタナス", "오흐리드의 오래된 플라타너스"],
"ohq_002": ["De plataan bij de seniorenclub", "Die Platane am Rentnerclub", "Le platane du club des retraités", "El plátano del club de jubilados", "Il platano del circolo dei pensionati", "O plátano do clube dos reformados", "年金者クラブのプラタナス", "연금수급자 회관의 플라타너스"],
"ohq_003": ["De Rode Kruis-plataan", "Die Rotkreuz-Platane", "Le platane de la Croix-Rouge", "El plátano de la Cruz Roja", "Il platano della Croce Rossa", "O plátano da Cruz Vermelha", "赤十字のプラタナス", "적십자 플라타너스"],
"ohq_004": pl("Voska", "ヴォスカ", "보스카"), "ohq_005": pl("Gorna Vlaška Maala", "ゴルナ・ヴラシュカ・マアラ", "고르나 블라슈카 마알라"), "ohq_006": pl("Košišta", "コシシュタ", "코시슈타"),
"ohq_007": ["De plataan bij de rotonde", "Die Platane am Kreisverkehr", "Le platane du rond-point", "El plátano de la rotonda", "Il platano della rotonda", "O plátano da rotunda", "ロータリーのプラタナス", "로터리의 플라타너스"],
"tvq_001": pl("Teovo", "テオヴォ", "테오보"), "rdq_001": pl("Radoviš", "ラドヴィシュ", "라도비시"), "ttq_001": pl("Tetovo", "テトヴォ", "테토보"),
"klq_001": ["De platanen van Kolešino", "Die Platanen von Kolešino", "Les platanes de Kolešino", "Los plátanos de Kolešino", "I platani di Kolešino", "Os plátanos de Kolešino", "コレシノのプラタナス", "콜레시노의 플라타너스"],
"mgq_001": ["De kerkplataan van Magarevo", "Die Kirchenplatane von Magarevo", "Le platane de l'église de Magarevo", "El plátano de la iglesia de Magarevo", "Il platano della chiesa di Magarevo", "O plátano da igreja de Magarevo", "マガレヴォの教会のプラタナス", "마가레보 교회의 플라타너스"],
"kgq_001": ["De reigereik van Krivogaštani", "Die Reihereiche von Krivogaštani", "Le chêne aux hérons de Krivogaštani", "El roble de las garzas de Krivogaštani", "La quercia degli aironi di Krivogaštani", "O carvalho das garças de Krivogaštani", "クリヴォガシュタニのサギのオーク", "크리보가슈타니의 왜가리 참나무"],
"lsq_001": ["De zwarte moerbei van Lesnovo", "Die Schwarze Maulbeere von Lesnovo", "Le mûrier noir de Lesnovo", "La morera negra de Lesnovo", "Il gelso nero di Lesnovo", "A amoreira-negra de Lesnovo", "レスノヴォのクロミグワ", "레스노보의 검은뽕나무"],
"bzk_001": ["De eik van het klooster van Beli", "Die Eiche des Klosters Beli", "Le chêne du monastère de Beli", "El roble del monasterio de Beli", "La quercia del monastero di Beli", "O carvalho do mosteiro de Beli", "ベリ修道院のオーク", "벨리 수도원의 참나무"],
"osq_001": ["De eik van Orašac", "Die Eiche von Orašac", "Le chêne d'Orašac", "El roble de Orašac", "La quercia di Orašac", "O carvalho de Orašac", "オラシャツのオーク", "오라샤츠의 참나무"],
"kaq_001": ["De plataan van het klooster van Kališta", "Die Platane des Klosters Kališta", "Le platane du monastère de Kališta", "El plátano del monasterio de Kališta", "Il platano del monastero di Kališta", "O plátano do mosteiro de Kališta", "カリシュタ修道院のプラタナス", "칼리슈타 수도원의 플라타너스"],
"mzv_001": ["De platanen van Morodvis", "Die Platanen von Morodvis", "Les platanes de Morodvis", "Los plátanos de Morodvis", "I platani di Morodvis", "Os plátanos de Morodvis", "モロドヴィスのプラタナス", "모로드비스의 플라타너스"],
}
assert set(N) == {t["id"] for t in out}
titles = {l: {i: n[k] for i, n in N.items()} for k, l in enumerate("nl de fr es it pt ja ko".split())}
for n, d in (("written", out), ("places", places), ("titles", titles)):
    json.dump(d, open(os.path.join(H, "north-macedonia-dec30-%s.json" % n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "trees", max(len(t["how_to_recognise"]) for t in out))
