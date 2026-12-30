"""Writes the three Moldova files of 2026-12-30 (written, places, titles).
Run: python3 data/research/moldova-dec30-source.py
Facts: law 1538 of 1998, annex 3, through the list on Romanian Wikipedia, and the two surveys by
Gheorghe Postolache of the Botanical Garden (Mediul Ambiant 6(60) 2011 and 1(61) 2012), read from the
Internet Archive with text recognition. Facts only. Every pin was looked at on Esri World Imagery."""
import json, os, urllib.parse
H = os.path.dirname(os.path.abspath(__file__))
LISTA = "https://ro.wikipedia.org/wiki/Lista_arborilor_seculari_din_Republica_Moldova"
S12 = "https://web.archive.org/web/20190821082218/https://ibn.idsi.md/sites/default/files/imag_file/3.Arborii%20ocrotiti%20de%20stat%20din%20Moldova.pdf"
S11 = "https://web.archive.org/web/20190821081657/https://ibn.idsi.md/sites/default/files/imag_file/Arborii%20ocrotiti%20de%20stat%20din%20municipiul%20Chi%C5%9Finau.pdf"
MP = "https://www.moldpres.md/eng/tourism/discover-moldova-with-moldpres-in-cobalea-soldanesti-district-centuries-old-oak-little-church-with-roots-in-era-of-stephen-the-great"
OAK = "Pedunculate Oak (Quercus robur)"
sv = lambda n: "about %d years, by a 2012 survey" % n
def m(age, g, h, c): return dict(girth_cm=g, height_m=h, age_estimate=sv(age), age_min=int(age * .8), age_max=int(age * 1.2))
T = [
("chisinau", "kiq_001", "The Schinoasa Oak", OAK, 46.985194, 28.785556, "confirmed", "Published point, in the middle of a single crown over 30 metres wide on Esri World Imagery of June 2025.",
 "No tree in Moldova has a wider crown than this oak. It spreads 32 metres from side to side and stands only 15 metres high, so it is twice as wide as it is tall. The Botanical Garden measured it in 2011 and put it at about 400 years. It stands on a slope in the Schinoasa district.",
 "You can recognise it by the crown, twice as wide as the tree is high. It stands alone on a grassy slope beside a dirt track in Schinoasa.",
 "On an open slope beside a track off Basarabiei street.", m(400, 445, 15, 32), [S11, S12]),
("chisinau", "kiq_002", "The Oak of Valea Greacă", OAK, 46.983583, 28.827606, "confirmed", "GPS of a photograph of the tree (Commons, February 2018), 30 metres from the published point.",
 "This oak grows down in a ravine that people call the Greek Valley. In 2011 it was 3.8 metres round, with a crown of 22 metres, and its age was put at about 250 years.",
 "You can recognise it by its round, wide crown on a short trunk. It stands in the ravine of Valea Greacă, on the edge of Codru.",
 "In a ravine on the edge of the city, without a paved path.", m(250, 380, 16, 22), [S11]),
("chisinau", "kiq_003", "The Dendrarium Oak", OAK, 47.031314, 28.816633, "confirmed", "GPS of a photograph of the tree (Commons, June 2017), 14 metres from the published point.",
 "This oak is thicker than the famous one in Schinoasa, across the city. It is 5.1 metres round, 23 metres high and just as wide, and it stands in the city's dendrological garden. The survey of 2011 put it at about 240 years.",
 "You can recognise it by the trunk, over five metres round. It stands high on the slope near the edge of the garden on George Enescu street.",
 "Inside the dendrological garden, near George Enescu street.", m(240, 514, 23, 23), [S11]),
("chisinau", "kiq_004", "The Parliament Plane", "Plane (Platanus sp.)", 47.028069, 28.826389, "confirmed", "GPS of a photograph of the tree (Commons, June 2017), 14 metres from the published point; a wide crown stands there on Esri World Imagery of June 2025.",
 "Moldova's parliament has a protected plane tree at its door. It is one of only two planes on the national list, and the surveyors of 2011 found it in good health. It stands in the small park in front of the building.",
 "You can recognise it by the patchy bark and the broad crown over the lawn. It stands in the park in front of the parliament on Ștefan cel Mare boulevard.",
 "In the small park in front of the parliament.", {}, [S11]),
("chisinau", "kiq_005", "The Hollow Pear of Durlești", "Wild Pear (Pyrus pyraster)", 47.019393, 28.747726, "approximate", "Published address point; the crown stands a few metres away on Esri World Imagery of October 2022.",
 "Nearly the whole trunk of this wild pear is empty inside. The hole in it was two metres high and 80 centimetres wide when the Botanical Garden looked in 2012. It stood in full leaf at the side of a village street five years later.",
 "You can recognise it by the thick, hollow trunk right beside the street. It stands where Nicolae Testemițanu street forks in Durlești.",
 "Free, beside the street.", {}, [S12]),
("cobilea", "cbq_001", "Stephen the Great's Oak", OAK, 47.867392, 28.660559, "approximate", "Published point beside the little church; the crowns run together there on Esri World Imagery of August 2019.",
 "Lightning tore a limb off this oak and left a hole big enough to hide things in. People are said to have hidden the church's treasures inside when raiders came, and sealed it. Whether anything is still there nobody knows, because the hole has been filled. Legend says Stephen the Great beat the Tatars near here and had a church built beside the tree. At 7.66 metres round it is the thickest protected oak in Moldova, and its age is put at about 700 years.",
 "You can recognise it by the huge, whitewashed trunk right beside the little stone church of Cobîlea.",
 "Free, beside the church in the village.", m(700, 766, 17, 32), [S12, MP]),
("lipcani", "lpq_001", "The Park Oak of Lipcani", OAK, 48.265859, 26.797556, "confirmed", "OpenStreetMap tree node 7844640516 (Stejar secular, 400 ani), 10 metres from the published point.",
 "Few oaks in Moldova are as big all round as this one. It is 24 metres high, 30 metres across the crown and 5.4 metres round the trunk. It stands on the edge of the town park of Lipcani, and its age is put at about 400 years.",
 "You can recognise it by the many thick limbs that rise from low on the trunk. It stands on the edge of the town park.",
 "Free, on the edge of the town park.", m(400, 536, 24, 30), [S12]),
("zahorna", "zhq_001", "The Hilltop Oak of Zahorna", OAK, 47.800576, 28.551084, "confirmed", "The only crown in the field on Esri World Imagery of August 2019, 9 metres from the published point.",
 "This oak has a hilltop to itself, with ploughed land all around it. The Botanical Garden called its crown one of rare beauty, and found a large hole in the trunk. It is 5.5 metres round, and its age was put at about 385 years.",
 "You can recognise it from far off, as the only tree on the hilltop. A low fence stands around the hollow trunk.",
 "In the middle of a field at the edge of the village. Walk along the field edge when there is a crop.", m(385, 550, 15, 22), [S12]),
("giurgiulesti", "gjq_001", "Old Man Andrei's Oak", OAK, 45.512069, 28.220368, "confirmed", "The only crown in the field on Esri World Imagery of March 2022, 18 metres from the published point.",
 "People here call this oak the bush of Old Man Andrei. It is no bush, but its branches start so low that you can see why. It stands alone in a field four kilometres north of Giurgiulești, near the southern tip of Moldova, and is put at about 400 years.",
 "You can recognise it by the low, broad crown that almost touches the ground. It is the only tree in the field.",
 "In open farmland four kilometres north of the village. Walk along the field edge when there is a crop.", m(400, 410, 14, 22), [S12]),
("parata", "ptq_001", "The Great Oak of Pîrîta", OAK, 47.11239, 29.11216, "confirmed", "Average of the GPS of four photographs taken around the tree (Commons, June 2021), 32 metres from the published point.",
 "This trunk is 6.75 metres round, more than two metres thick, and somebody keeps the foot of it whitewashed. Only Stephen the Great's Oak in Cobîlea is known to be thicker among the protected oaks measured in 2012. It stands on its own patch of grass at the edge of Pîrîta, near the Dniester, and is put at about 300 years.",
 "You can recognise it by the giant trunk with a white-painted foot, in a circle of grass beside the road.",
 "Free, beside the road at the edge of the village.", m(300, 675, 20, 27), [S12]),
("bolduresti", "bdq_001", "The Field Oak of Boldurești", OAK, 47.106368, 28.07176, "confirmed", "A single wide crown in the field on Esri World Imagery of August 2022, 10 metres from the published point.",
 "The Botanical Garden counted this among the most beautiful oaks in Moldova. It stands in the open, with nothing beside it to hold the crown back. It is 4.9 metres round and 19 metres high, and its age is put at about 200 years.",
 "You can recognise it as the biggest tree in the open land south-east of the village, with a full, round crown.",
 "In open fields to the right of the road from Nisporeni.", m(200, 490, 19, 19), [S12]),
("nisporeni", "nsq_001", "The Service Tree of Nisporeni", "Service Tree (Sorbus domestica)", 47.088528, 28.212528, "approximate", "Published point at the edge of the cemetery; two crowns stand beside it on Esri World Imagery of August 2022.",
 "The service tree is so rare in Moldova that it is in the country's Red Book. This one stands on the edge of the cemetery in Nisporeni, 18 metres high and 3.35 metres round. It had many dead branches when it was measured in 2012. Its fruits look like tiny pears or apples.",
 "You can recognise it by the feathery leaves and rough, dark trunk. It stands at the edge of the cemetery in the north-east of the town.",
 "At the edge of the town cemetery.", m(130, 335, 18, 15), [S12]),
("donduseni", "dqq_001", "The Roadside Oak of Dondușeni", OAK, 48.248912, 27.634783, "confirmed", "Published point, on a single crown at the junction on Esri World Imagery of May 2023.",
 "The road from Dondușeni to Plop runs right past the trunk of this oak. It stands two kilometres outside the town, where a side road turns off. The state has protected it, and the survey printed in 2015 found it healthy.",
 "You can recognise it by its round crown right beside the road, on the corner of a side road.",
 "Free, beside the road. Mind the traffic.", {}, []),
("paulesti", "pvq_001", "The Manor Plane of Păulești", "Plane (Platanus sp.)", 47.256527, 28.384683, "confirmed", "Published point, on a single wide crown on Esri World Imagery of May 2014, 30 metres from the GPS of photographs of the tree (Commons, May 2017).",
 "A landowner's garden once lay around this plane. The manor belonged to Dinu Russo, and close by stand old Scots pines known as the sundial. The plane leans its lowest branches over the path. It is one of only two planes on Moldova's list of protected trees.",
 "You can recognise it by the massive, dark trunk and pale upper branches beside the path. It stands on the old manor grounds south of the village.",
 "On the grounds of the former manor, beside a dirt path.", {}, []),
]
PLACE = {
"chisinau": ("Chișinău", "Chișinău is the capital of Moldova, and 45 of the country's 158 sites with protected old trees lie in and around it."),
"cobilea": ("Cobîlea", "Cobîlea is a village in the Șoldănești district, in the north-east of Moldova."),
"lipcani": ("Lipcani", "Lipcani is a small town on the river Prut, in the far north of Moldova."),
"zahorna": ("Zahorna", "Zahorna is a village in the hills of the Șoldănești district, in the north-east of Moldova."),
"giurgiulesti": ("Giurgiulești", "Giurgiulești is the southernmost village of Moldova, close to the Danube."),
"parata": ("Pîrîta", "Pîrîta is a village on the left bank of the Dniester, in the Dubăsari district of Moldova."),
"bolduresti": ("Boldurești", "Boldurești is a village in the Nisporeni district, in the west of Moldova."),
"nisporeni": ("Nisporeni", "Nisporeni is a town in the hills west of Chișinău, in Moldova."),
"donduseni": ("Dondușeni", "Dondușeni is a town in the north of Moldova."),
"paulesti": ("Păulești", "Păulești is a village in the Călărași district, in the wooded middle of Moldova."),
}
PH = {k: v for k, v in json.load(open(os.path.join(H, "moldova-dec30-photos.json"), encoding="utf-8")).items()}
low = lambda n: "the " + n[4:] if n.startswith("The ") else n
out, by = [], {}
for place, i, name, sp, la, lo, prec, pin, story, rec, access, x, src in T:
    city = PLACE[place][0]
    t = dict(place=place, id=i, name=name, species=sp, age_estimate="", age_min=None, age_max=None); t.update(x)
    if t["age_estimate"]: t["age_basis"] = "source"
    t["location"] = dict(address="%s, Moldova" % city, latitude=la, longitude=lo, neighbourhood=city)
    t.update(story=story, how_to_recognise=rec, access=access, location_precision=prec, pin_source=pin, curation_status="flagged",
        official_register=dict(name="Moldova's list of protected old trees (law 1538 of 1998, annex 3)", url=LISTA),
        verify_notes="Annex 3 of the law read through Romanian Wikipedia, which also gives the state of health printed in 2015; the law's own site refused us. Sizes and age from the Botanical Garden surveys of 2011 and 2012. Life: aerial photograph and, where there is one, a dated photograph.",
        verified_sources=[LISTA] + src)
    t["photo"] = PH.get(i, dict(status="missing"))
    out.append(t); by.setdefault(place, []).append(t)
LIST = ("Moldova protects its old trees by law. The first list was made in 1975, and the law of 1998 names 433 trees at 158 sites. Most of them are pedunculate oaks, and more than a quarter of the sites lie in and around the capital. "
        "The Botanical Garden in Chi\u0219in\u0103u went round them all, measured the trunks and crowns and wrote down how each tree was doing. By the time the results were printed, 77 of the 433 trees had dried out, blown down or burned, and 53 more were badly damaged. "
        "The ages come from that survey and are estimates. Many of the protected trees have a low fence and a small sign, and a white-painted foot is a common sight. Several of the best stand alone in farmland.")
places = {}
for p, (city, first) in PLACE.items():
    ts = by[p]; a = ts[0]; many = len(ts) > 1; n = low(a["name"])
    g, h = a.get("girth_cm"), a.get("height_m")
    size = " and ".join(([("%.1f metres round" % (g / 100)).replace(".0 ", " ")] if g else []) + (["%d metres tall" % h] if h else []))
    lead = "The best known old tree in Chi\u0219in\u0103u is the Schinoasa Oak, 4.5 metres round, with the widest crown in Moldova." if many else "The old tree of %s is %s%s." % (city, n, ", " + size if size else "")
    aged = " Its age is given as %s." % a["age_estimate"] if a["age_estimate"] and not a["name"].startswith("The Planes") else ""
    faq = [dict(q="How old %s %s?" % ("are" if "Planes" in a["name"] else "is", n), a=(a["age_estimate"][0].upper() + a["age_estimate"][1:] + ".") if a["age_estimate"] else "No age is on record for it.")]
    if size and "Planes" not in a["name"]: faq.append(dict(q="How big is it?", a="It is %s." % size))
    faq.append(dict(q="Can I visit %s?" % ("them" if "Planes" in a["name"] else "it"), a=a["access"]))
    intro = first + " " + lead + aged
    for e in (a["how_to_recognise"].split(". ", 1)[-1], "The state has protected %s." % ("them" if "Planes" in a["name"] or many else "it"), a["story"].split(". ")[0] + ".", a["story"].split(". ")[1].rstrip(".") + "."):
        if len(intro.split()) < 60: intro += " " + e
    ctx = a["story"] + " " + LIST
    while len(ctx.split()) > 200: ctx = ctx.rsplit(". ", 1)[0] + "."
    places[p] = dict(city=city, country="Moldova", status="needs_curation", intro=intro, meta_description=lead + (aged if len(lead + aged) < 155 else ""), question_meta=lead, question_answer=lead + " " + a["access"], question_context=ctx, faq=faq)
    print(p, len(intro.split()), len(ctx.split()))
def oak(x, ja, ko): return ["De eik van " + x, "Die Eiche von " + x, "Le ch\u00eane de " + x, "El roble de " + x, "La quercia di " + x, "O carvalho de " + x, ja + "のオーク", ko + "의 참나무"]
N = {
"kiq_001": oak("Schinoasa", "スキノアサ", "스키노아사"), "kiq_002": oak("Valea Greacă", "ヴァレア・グレアカ", "발레아 그레아카"),
"kiq_003": ["De eik van het dendrarium", "Die Eiche im Dendrarium", "Le chêne du dendrarium", "El roble del dendrario", "La quercia del dendrario", "O carvalho do dendrário", "樹木園のオーク", "수목원의 참나무"],
"kiq_004": ["De plataan van het parlement", "Die Parlamentsplatane", "Le platane du Parlement", "El plátano del Parlamento", "Il platano del Parlamento", "O plátano do Parlamento", "議会のプラタナス", "의회의 플라타너스"],
"kiq_005": ["De holle peer van Durlești", "Der hohle Birnbaum von Durlești", "Le poirier creux de Durlești", "El peral hueco de Durlești", "Il pero cavo di Durlești", "A pereira oca de Durlești", "ドゥルレシュティの空洞のナシ", "두를레슈티의 속 빈 배나무"],
"cbq_001": ["De eik van Stefan de Grote", "Die Eiche Stefans des Großen", "Le chêne d'Étienne le Grand", "El roble de Esteban el Grande", "La quercia di Stefano il Grande", "O carvalho de Estêvão, o Grande", "シュテファン大公のオーク", "슈테판 대공의 참나무"],
"lpq_001": ["De parkeik van Lipcani", "Die Parkeiche von Lipcani", "Le chêne du parc de Lipcani", "El roble del parque de Lipcani", "La quercia del parco di Lipcani", "O carvalho do parque de Lipcani", "リプカニの公園のオーク", "립카니 공원의 참나무"],
"zhq_001": ["De heuveleik van Zahorna", "Die Hügeleiche von Zahorna", "Le chêne de la colline de Zahorna", "El roble de la colina de Zahorna", "La quercia della collina di Zahorna", "O carvalho da colina de Zahorna", "ザホルナの丘のオーク", "자호르나 언덕의 참나무"],
"gjq_001": ["De eik van de oude Andrei", "Die Eiche des alten Andrei", "Le chêne du vieil Andrei", "El roble del viejo Andrei", "La quercia del vecchio Andrei", "O carvalho do velho Andrei", "アンドレイじいさんのオーク", "안드레이 할아버지의 참나무"],
"ptq_001": ["De grote eik van Pîrîta", "Die große Eiche von Pîrîta", "Le grand chêne de Pîrîta", "El gran roble de Pîrîta", "La grande quercia di Pîrîta", "O grande carvalho de Pîrîta", "プルタの大オーク", "프르타의 큰 참나무"],
"bdq_001": ["De veldeik van Boldurești", "Die Feldeiche von Boldurești", "Le chêne des champs de Boldurești", "El roble del campo de Boldurești", "La quercia dei campi di Boldurești", "O carvalho do campo de Boldurești", "ボルドゥレシュティの畑のオーク", "볼두레슈티 들판의 참나무"],
"nsq_001": ["De peerlijsterbes van Nisporeni", "Der Speierling von Nisporeni", "Le cormier de Nisporeni", "El jerbo de Nisporeni", "Il sorbo di Nisporeni", "A sorveira de Nisporeni", "ニスポレニのナナカマド", "니스포레니의 마가목"],
"dqq_001": ["De wegeik van Dondușeni", "Die Straßeneiche von Dondușeni", "Le chêne du bord de route de Dondușeni", "El roble de la carretera de Dondușeni", "La quercia lungo la strada di Dondușeni", "O carvalho da estrada de Dondușeni", "ドンドゥシェニの道端のオーク", "돈두셰니 길가의 참나무"],
"pvq_001": ["De landgoedplataan van Păulești", "Die Gutsplatane von Păulești", "Le platane du manoir de Păulești", "El plátano de la casona de Păulești", "Il platano della tenuta di Păulești", "O plátano do solar de Păulești", "パウレシュティの館のプラタナス", "퍼울레슈티 저택의 플라타너스"],
}
assert set(N) == {t["id"] for t in out}
titles = {l: {i: n[k] for i, n in N.items()} for k, l in enumerate("nl de fr es it pt ja ko".split())}
for n, d in (("written", out), ("places", places), ("titles", titles)):
    json.dump(d, open(os.path.join(H, "moldova-dec30-%s.json" % n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "trees", max(len(t["how_to_recognise"]) for t in out))
