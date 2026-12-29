#!/usr/bin/env python3
"""The 2026-12-29 Plymouth run in one place: python3 data/research/plymouth-dec29-source.py
writes plymouth-dec29-trees.json, -places.json and -titles.json beside it."""
import json
import os

H = os.path.dirname(os.path.abspath(__file__))
REG = {"name": "Plymouth City Council, Ancient trees survey", "url": "https://plymouth.thedata.place/dataset/ancient-trees"}
NTG = "https://www.nationaltrust.org.uk/visit/devon/saltram/things-to-do-in-the-garden-at-saltram"
ATF = "https://www.ancienttreeforum.org.uk/saltram-house-atf-devon-field-visit/"
INAT = "https://www.inaturalist.org/observations/%d"
GEO = "https://www.geograph.org.uk/photo/%d"
AIR = "Crown standing in Esri World Imagery, satellite picture of 16 January 2024 and the Wayback release of 27 June 2024 (in leaf). "
GARDEN = "Inside Saltram's garden, National Trust, entry fee. Check the Trust's page for opening times."
PARK = "National Trust parkland, open to walkers. Check the Trust's page for opening times and parking."


def photo(pid, oid, who):
    return {"url": "https://inaturalist-open-data.s3.amazonaws.com/photos/%d/large.jpeg" % pid, "license": "CC BY 4.0",
            "attribution": who + ", iNaturalist", "attribution_url": INAT % oid, "status": "approved",
            "approved_by": "viewing pass", "approved_on": "2026-12-29", "width": 768, "height": 1024, "taken_month": 9}


def tree(n, name, species, lat, lon, address, hood, story, rec, access, src, prec, pin, notes, girth=None,
         age=("not documented", None, None), **more):
    t = {"id": "ply_%03d" % n, "slug": "plymouth", "name": name, "species": species,
         "age_estimate": age[0], "age_min": age[1], "age_max": age[2], "girth_cm": girth,
         "location": {"address": address, "latitude": lat, "longitude": lon, "neighbourhood": hood},
         "story": story, "how_to_recognise": rec, "access": access, "verified_sources": src,
         "location_precision": prec, "pin_source": pin, "verify_notes": notes, "official_register": REG}
    t.update(more)
    return t


T = [
    tree(1, "The Treehouse Oak of Saltram", "Sessile Oak (Quercus petraea)", 50.38240, -4.08763,
         "Far end of the Lime Avenue, Saltram garden, Plympton, Plymouth", "Saltram",
         "In the 1995 film Sense and Sensibility a treehouse was built in this oak for Margaret Dashwood. The tree stands at the far end of Saltram's lime avenue. The National Trust gives its age as over 400 years on one page and 350 on another. It was 5.3 metres round in 2010, measured a metre above the ground.",
         "You can recognise it by the short, very wide trunk that splits low into heavy limbs. It stands on a mound at the far end of the lime avenue.",
         GARDEN, [NTG, "https://www.visitdevon.co.uk/blog/post/south-west-film-location-celebrates-30th-anniversary-of-its-starring-role-in-iconic-blockbuster/", ATF,
                  "https://ancienttrees.woodlandtrust.org.uk/blog/2021/green-recovery-challenge-fund-devon-land-heritage-ancient-tree-surveys/", REG["url"], INAT % 242695847],
         "confirmed", "Three iNaturalist sightings of this oak with GPS (2024 and 2026, two of them accurate to 3 metres) within 15 metres of each other at the end of the lime avenue.",
         "Register row 88 (5.3 m at 1 m, 30 Nov 2010, 'bracing of boughs'), whose own point is about 500 m off, like all garden rows. Species: the council and the Trust's page say pedunculate / English oak, the Ancient Tree Forum (May 2022), the Woodland Trust (2021) and an iNaturalist research-grade sighting (July 2026) say sessile. Over 400 years: Trust's garden page. 350 years: National Trust text on Visit Devon, 11 July 2025. Alive in full leaf 30 July 2026.",
         530, ("roughly 350 to over 400 years", 350, 450), paid_entry=True, photo=photo(432679468, 242695847, "Barney M")),
    tree(2, "The Twisted Chestnut of Saltram", "Sweet Chestnut (Castanea sativa)", 50.38256, -4.08392,
         "North-west of the old chapel, Saltram garden, Plympton, Plymouth", "Saltram",
         "The trunk of this chestnut winds round like a wrung towel and leans out beside the garden path. It was 6.9 metres round in 2010, the thickest tree measured in Saltram's garden, and the trunk is hollowing.",
         "You can recognise it by the leaning trunk with deep grooves spiralling round it. It stands beside the path north-west of the old chapel.",
         GARDEN, [REG["url"], ATF, INAT % 242696530, INAT % 293749199], "confirmed",
         "Two iNaturalist photographs of this trunk with GPS (September 2024; June 2025, accurate to 3 metres), one metre apart.",
         "Register row 84 (6.9 m at 1.5 m, 30 Nov 2010, 'decay/hollow trunk'). The register's point is 250 m too far east, like all garden rows. The Ancient Tree Forum saw a veteran sweet chestnut over a footpath in May 2022, very likely this one, not stated. Alive and in flower 29 June 2025.",
         690, paid_entry=True, photo=photo(432680748, 242696530, "Barney M")),
    tree(3, "The Car Park Sycamore of Saltram", "Sycamore (Acer pseudoplatanus)", 50.38031, -4.08015,
         "Green in the middle of the car park, Saltram, Plympton, Plymouth", "Saltram",
         "A whole clump of trunks rises from one wall of roots on the green in Saltram's car park. The surveyors who measured it in 2010 thought it might be what is left of an old hedge. The western part alone was 7.4 metres round.",
         "You can recognise it by the many trunks standing close together on one raised mass of roots. It stands on the grass in the middle of the car park.",
         PARK, [REG["url"], GEO % 7531715, GEO % 5625267, "https://www.openstreetmap.org/node/12082623332"], "confirmed",
         "OpenStreetMap tree node 12082623332 (Acer pseudoplatanus), 3 metres from the council's point.",
         "Register row 67: 'Multi-stemmed/remnant hedge/measured base of westerly clump', 7.4 m at 1.5 m, 9 Nov 2010. Alive in full leaf on a Geograph photograph of 29 June 2023. " + AIR, 740),
    tree(4, "The Tulip Tree of Saltram", "Tulip Tree (Liriodendron tulipifera)", 50.37966, -4.08178,
         "Beside the drive south of the house, Saltram, Plympton, Plymouth", "Saltram",
         "This is the largest tulip tree at Saltram, 6.2 metres round when it was measured in 2010. Its crown was dying back then. In September 2026 it was still full of green leaves.",
         "You can recognise it by the leaves, which look as if somebody cut the tip off. It stands beside the drive south of the house, where the paths meet.",
         PARK, [REG["url"], INAT % 404264144], "confirmed",
         "The council's point and an iNaturalist photograph with coordinates (22 September 2026) are 4 metres apart, on one crown beside the drive.",
         "Register row 68: 6.2 m at 1.5 m, 'Crown dieback, Saltram's largest Tulip Tree', 9 Nov 2010. " + AIR, 620),
    tree(5, "The Chapel Cedar of Saltram", "Atlas Cedar (Cedrus atlantica)", 50.38203, -4.08323,
         "On the lawn by the old chapel, Saltram garden, Plympton, Plymouth", "Saltram",
         "This Atlas cedar spreads its dark layers over the lawn at Saltram and stands taller than the old chapel behind it, which is now a tea room. It was 4.4 metres round in 2010.",
         "You can recognise it by the flat, wide layers of blue-green needles. It is the big conifer in front of the old chapel, on the edge of the lawn.",
         GARDEN, [REG["url"], INAT % 293732040, INAT % 373504705], "confirmed",
         "One wide blue-green crown in front of the chapel in aerial imagery; two iNaturalist sightings with GPS accurate to 3 and 5 metres (June and July 2026) lie under or beside it.",
         "Register row 79: Atlas Cedar, 4.4 m at 1.4 m, garden, 30 Nov 2010. Photograph of June 2025 shows it whole and green in front of the chapel. The photographs are CC BY-NC, so none is used.", 440, paid_entry=True),
    tree(6, "The Turkey Oak of Saltram Park", "Turkey Oak (Quercus cerris)", 50.37894, -4.09274,
         "Seen from the drive to Saltram, Plympton, Plymouth", "Saltram",
         "This Turkey oak has a meadow to itself, so its crown has grown wide and round on every side. It was 5.5 metres round in 2010. The species comes from southern Europe and has acorns in shaggy cups.",
         "You can recognise it by the broad round crown standing alone in the grass. It is about 60 metres north of the drive.",
         "Seen from the drive, which walkers may use. The oak itself stands in a grazed meadow.", [REG["url"], "https://www.openstreetmap.org/way/1453362482"], "approximate",
         "The pin is on the drive where the oak can be seen (OpenStreetMap way 1453362482, foot=permissive). The trunk is about 60 metres north, at the council's point 50.37945, -4.09305.",
         "Register row 74: 5.5 m at 1.5 m, 'no problem', 'Private - visible from public access'. " + AIR + "One lone crown at the point.", 550),
    tree(7, "The Seven-Metre Oak of Saltram Park", "Pedunculate Oak (Quercus robur)", 50.38440, -4.08295,
         "Seen from the path north of the house, Saltram, Plympton, Plymouth", "Saltram",
         "Seven metres round, this was the thickest oak with a single full trunk in the 2010 survey of Saltram's park. The field around it is grazed. Two more old oaks in the same field were measured at 7.3 and 6.3 metres, both cut back as pollards.",
         "You can recognise it by the wide crown with bare branches in the top. It stands in the field about 50 metres north-east of the path.",
         "Seen from the walking and cycling path through the park. The oak itself stands in a grazed field.", [REG["url"], "https://www.openstreetmap.org/way/1137006997"], "approximate",
         "The pin is on the permissive path (OpenStreetMap way 1137006997). The trunk is about 50 metres away, at the council's point 50.38478, -4.08246.",
         "Register row 59: 7 m at 1.5 m, maiden, 'crown dieback', grazing. Rows 61 (7.3 m) and 60 (6.3 m) are active pollards, 90 m east. " + AIR, 700),
    tree(8, "The Lucombe Oak of Manadon", "Lucombe Oak (Quercus x hispanica 'Lucombeana')", 50.40359, -4.13864,
         "Marryatt Gardens, by Manadon Drive and Pepys Place, Manadon, Plymouth", "Manadon",
         "The Lucombe oak is a Devon invention. William Lucombe, a nurseryman in Exeter, raised the first ones in the 18th century, a cross between a Turkey oak and a cork oak that keeps many of its leaves in winter. This one stands where the houses of Marryatt Gardens begin. It was 5.73 metres round in 2011, and the council has had its branches tied up.",
         "You can recognise it by the leaves it still carries in winter, when other oaks are bare. It is the great oak at the entrance to Marryatt Gardens.",
         "Free, beside a public road.", [REG["url"], "https://en.wikipedia.org/wiki/William_Lucombe"], "confirmed",
         "The council's point falls in the middle of one wide crown at the entrance to Marryatt Gardens, in aerial imagery of 2021 to 2024.",
         "Register row 0: 5.73 m at 1.5 m, pollard, 24 Aug 2011, 'Nice full crown ... supported by council with branches tied up'. The survey's age estimate of 390 years is impossible: the hybrid was raised in Exeter in the 18th century (1760s). " + AIR, 573,
         ("at most about 265 years", None, 265)),
    tree(9, "The Widey Oak", "Pedunculate Oak (Quercus robur)", 50.40396, -4.12798,
         "Widey Woods, off Widey Lane, Plymouth", "Widey",
         "The council's surveyors put this oak at about 560 years, the highest age they gave any tree in Plymouth. That is a guess from its girth, seven metres in 2011. It is an old pollard with big hollows at the foot and in the branches, and it stands in a small wood behind a school.",
         "You can recognise it by the huge trunk, seven metres round, with ivy and tufts of young twigs. It stands about 80 metres from Widey Lane, in the north of the wood.",
         "Free. Public wood with footpaths.", [REG["url"], INAT % 373871738, "https://www.openstreetmap.org/way/502885178"], "approximate",
         "The council's own point from its 2011 survey.",
         "Register row 7: The Widey Oak, 7 m at 1.5 m, pollard, ancient, age estimate 560, 16 Aug 2011. An iNaturalist photograph of 21 June 2026 (CC BY), taken 16 metres from the council's point, shows a very thick oak trunk in leaf. Most likely this tree, not proven, so the pin stays approximate. Trunk shot, so not used as its photograph.",
         700, ("roughly 400 to 600 years", 400, 600)),
    tree(10, "The Copleston Oak", "Pedunculate Oak (Quercus robur)", 50.427216, -4.15245,
         "Outside St Mary's churchyard, Tamerton Foliot, Plymouth", "Tamerton Foliot",
         "John Copleston, lord of the manor, is said to have murdered his godson beside this oak. The village history dates it to 1561 and has him throwing a dagger into the young man's back. An old painting of the tree is called \"Fatal Oak\". It stands just outside the churchyard, completely hollow and 4.55 metres round in 2011. At the end of 2023 the growth crowding it was cleared and wood chips were laid over its roots.",
         "You can recognise it by the hollow trunk with a plaque at its foot. It stands just outside the east wall of St Mary's churchyard, by the pavement.",
         "Free, beside the pavement.", ["https://ati.woodlandtrust.org.uk/tree-search/tree?treeid=155945", "https://en.wikipedia.org/wiki/Tamerton_Foliot", "https://tfvcs.org/history", REG["url"]], "approximate",
         "The Ancient Tree Inventory's point for tree 155945, at the east edge of the churchyard. The council's point is 26 metres west.",
         "Register row 34: 4.55 m, 'Records back to 1560 ... completely hollow', 11 Aug 2011. Inventory: 4.62 m in 2008. Last visit recorded there: 31 December 2023, on the recent work. Age: Wikipedia says 17th century, the plaque 16th century, the council 500+ from historic records. The murderer is named as John or Christopher Copleston; Prince tells the story.",
         455, ("roughly 350 to 500 years", 350, 500), location_site={"name": "East side of St Mary's churchyard", "radius_m": 30}),
    tree(11, "The Great Plane of Tamerton Foliot", "London Plane (Platanus x acerifolia)", 50.42728, -4.15604,
         "Entrance to the nature reserve opposite Milford Court, Tamerton Foliot, Plymouth", "Tamerton Foliot",
         "A plane with several trunks guards the way into the woods at Tamerton Foliot. In 2011 the council's surveyors guessed it at about six metres round and 300 years old.",
         "You can recognise it by the pale bark that flakes off in patches, on several trunks grown together. It stands at the entrance to the reserve, opposite Milford Court.",
         "Free. Public nature reserve.", [REG["url"]], "approximate",
         "The council's point (2011), at the edge of one large crown by the entrance.",
         "Register row 30: multi stem, girth estimated at 6 (metres), age estimate 300, 'Tree in good condition', 11 Aug 2011. Register only. " + AIR, None),
    tree(12, "The Old Pollard of Ham Green", "Pedunculate Oak (Quercus robur)", 50.39649, -4.16268,
         "Ham Green, opposite the shops, Ham, Plymouth", "Ham",
         "Across from the shops at Ham stands an oak that was once cut back again and again for its wood. The council's surveyors found it hard to measure in 2011 because of all the young shoots on the trunk. They guessed five metres round, and about 310 years.",
         "You can recognise it by the tufts of young twigs all over the trunk. It stands on the open grass of Ham Green, opposite the shops.",
         "Free. Open green.", [REG["url"]], "approximate", "The council's point (2011), between two crowns on the green.",
         "Register row 15: pollard, girth estimated at 5 (metres), age estimate 310, 'retrenching on one side. Difficult to measure due to epicormic growth', 16 Sep 2011. Register only. " + AIR,
         None, ("roughly 250 to 350 years", 250, 350)),
    tree(13, "The Many-Stemmed Oak of Littlewood Close", "Pedunculate Oak (Quercus robur)", 50.38614, -4.03307,
         "Green behind Littlewood Close, Plympton, Plymouth", "Chaddlewood",
         "Several thick stems grow from the one foot of this oak, 6.2 metres round when the council measured it in 2013. It stands in a dip in the green, with the houses of Chaddlewood around it.",
         "You can recognise it by the several thick stems rising from one foot. It stands in a dip beside the footpath, behind the gardens of Littlewood Close.",
         "Free. Public green with a footpath.", [REG["url"], "https://www.geograph.org.uk/photo/5365397"], "approximate",
         "The council's point (2013), under a wide crown beside the crossing of the footpaths.",
         "Register row 98: multi stem, 6.2 m at 0.8 m, 29 April 2013, veteran, hollowing branches. " + AIR, 620),
    tree(14, "The Belvedere Cypress", "Monterey Cypress (Cupressus macrocarpa)", 50.36445, -4.14412,
         "Beside the Belvedere, Plymouth Hoe, Plymouth", "The Hoe",
         "The Belvedere on Plymouth Hoe is nicknamed the Wedding Cake, and this Monterey cypress stands right beside it. The Street Tree newsletter thinks it must be the most photographed tree in Plymouth. It was planted some time after the Second World War, and its branches have a touch of gold.",
         "You can recognise it by the golden tips of its dark green branches. It is the one big conifer beside the white terraces of the Belvedere, on the side of the sea.",
         "Free and always open.", ["https://thestreettree.substack.com/p/29-belvedere-cypress", "https://www.openstreetmap.org/node/8810206252"], "confirmed",
         "OpenStreetMap tree node 8810206252, on the one large evergreen crown beside the Belvedere in aerial imagery.",
         "Not in the council's survey. Paul Wood, The Street Tree, 16 May 2023 (open part only). " + AIR, None,
         ("under 80 years", None, 81), official_register=None),
    tree(15, "The Plymouth Pear of Derriford", "Plymouth Pear (Pyrus cordata)", 50.41622, -4.11855,
         "Grounds of Derriford Hospital, near Morlaix Drive, Plymouth", "Derriford",
         "This scruffy tree by a multi-storey car park belongs to one of the rarest tree species in Britain, and the species is named after this city. It was first found here around 1870, and in Britain it grows wild only around Plymouth and Truro. The Derriford pear has stood for more than 60 years while the hospital went up around it. In 2023 it was shortlisted for the Woodland Trust's Tree of the Year.",
         "You can recognise it by the cluster of thin trunks and the spiny twigs with small leaves. It stands behind a fence, near a picnic bench beside the ambulance depot.",
         "In the hospital grounds, behind a fence. It can be seen from the grass beside it.",
         ["https://www.inkl.com/news/country-diary-a-national-treasure-rooted-in-the-urban-landscape", "https://en.wikipedia.org/wiki/Pyrus_cordata", "https://www.timeout.com/uk/news/uk-tree-of-the-year-the-nominations-are-in-for-2023-081623", REG["url"]], "approximate",
         "The council's point, moved about 13 metres to the green crowns beside the ambulance depot, where the Guardian's country diary describes it.",
         "Register row 36: Plymouth pear, 'just off Morlaix drive before the ambulance station', multi stem, 3.9 m round all stems at ground level (0.1 m), 11 Aug 2011. Guardian country diary, autumn 2023: fenced in a corner near a bench, more than 60 years, fruiting. Wikipedia gives both 1870 and 1871.",
         None, ("over 60 years", 60, None),
         best_time={"months": [4], "kind": "flowers", "label": "April, when it is covered in white blossom"}),
]
for t in T:
    if t.get("official_register") is None:
        t.pop("official_register", None)

P = {"plymouth": {
    "city": "Plymouth", "country": "United Kingdom", "status": "needs_curation",
    "intro": "Seven of these trees stand at Saltram, a National Trust estate on the edge of the city. One is the oak that carried the treehouse in Sense and Sensibility. In Tamerton Foliot a hollow oak is tied to a murder at the church gate, and beside the hospital grows a wild pear, one of the rarest trees in Britain, that carries the city's name.",
    "meta_description": "Old trees in Plymouth, England: the treehouse oak of Saltram, a twisted chestnut, the hollow Copleston Oak and the rare Plymouth pear.",
    "question_meta": "The Widey Oak, in a small wood off Widey Lane, is probably the oldest tree we know in Plymouth. The council's surveyors put it at about 560 years.",
    "question_answer": "Probably the Widey Oak, in a small wood off Widey Lane. The council's surveyors put it at about 560 years in 2011, going by its girth of seven metres. The Copleston Oak in Tamerton Foliot may be nearly as old.",
    "question_context": "No old tree in Plymouth has been dated from its rings. The city had its ancient trees surveyed between 2010 and 2013, and most ages come from that survey, worked out from how thick the trunk was. That goes wrong at times. A Lucombe oak in Manadon was put at 390 years, although the first Lucombe oaks were raised in Exeter in the 18th century. For the Copleston Oak there are three answers: the plaque says 16th century, others say 17th, and the survey says over 500 years. The National Trust gives its treehouse oak at Saltram over 400 years on one page and 350 on another. The seven trees at Saltram can be seen in one visit. Three of them are in the garden, which has an entry fee, and the other four stand in the park around it. In Tamerton Foliot, in the north of the city, the Copleston Oak and the great plane are about 250 metres apart.",
    "hero_tree_id": "ply_001", "oldest_tree_id": "ply_009",
    "faq": [
        {"q": "Which tree at Saltram was in Sense and Sensibility?", "a": "The big oak at the far end of the lime avenue, in the garden. A treehouse was built in its branches for the 1995 film."},
        {"q": "What is a Plymouth pear?", "a": "A wild pear with small hard fruit, one of the rarest trees in Britain. It was first found in Plymouth around 1870. One stands in the grounds of Derriford Hospital."},
        {"q": "Which of these trees can I see for free?", "a": "All but three. The treehouse oak, the twisted chestnut and the cedar stand in Saltram's garden, which has an entry fee."}]}}

L = ["nl", "de", "fr", "es", "it", "pt", "ja", "ko"]
N = {
    1: ["De boomhuteik van Saltram", "Die Baumhaus-Eiche von Saltram", "Le chêne à la cabane de Saltram", "El roble de la casa del árbol de Saltram", "La quercia della casa sull'albero di Saltram", "O carvalho da casa na árvore de Saltram", "サルトラムのツリーハウスのオーク", "솔트럼의 나무집 참나무"],
    2: ["De gedraaide kastanje van Saltram", "Die gedrehte Kastanie von Saltram", "Le châtaignier torsadé de Saltram", "El castaño retorcido de Saltram", "Il castagno ritorto di Saltram", "O castanheiro retorcido de Saltram", "サルトラムのねじれた栗の木", "솔트럼의 뒤틀린 밤나무"],
    3: ["De esdoorn op de parkeerplaats van Saltram", "Der Bergahorn am Parkplatz von Saltram", "L'érable sycomore du parking de Saltram", "El arce del aparcamiento de Saltram", "L'acero del parcheggio di Saltram", "O bordo do parque de estacionamento de Saltram", "サルトラム駐車場のカエデ", "솔트럼 주차장의 단풍나무"],
    4: ["De tulpenboom van Saltram", "Der Tulpenbaum von Saltram", "Le tulipier de Saltram", "El tulípero de Saltram", "Il tulipifero di Saltram", "O tulipeiro de Saltram", "サルトラムのユリノキ", "솔트럼의 튤립나무"],
    5: ["De kapelceder van Saltram", "Die Kapellenzeder von Saltram", "Le cèdre de la chapelle de Saltram", "El cedro de la capilla de Saltram", "Il cedro della cappella di Saltram", "O cedro da capela de Saltram", "サルトラム礼拝堂のシダー", "솔트럼 예배당의 시더"],
    6: ["De moseik van Saltram Park", "Die Zerreiche im Saltram Park", "Le chêne chevelu de Saltram Park", "El roble turco de Saltram Park", "Il cerro di Saltram Park", "O carvalho-turco de Saltram Park", "サルトラム・パークのターキーオーク", "솔트럼 파크의 터키참나무"],
    7: ["De zevenmetereik van Saltram Park", "Die Sieben-Meter-Eiche im Saltram Park", "Le chêne de sept mètres de Saltram Park", "El roble de siete metros de Saltram Park", "La quercia di sette metri di Saltram Park", "O carvalho de sete metros de Saltram Park", "サルトラム・パークの7メートルのオーク", "솔트럼 파크의 7미터 참나무"],
    8: ["De Lucombe-eik van Manadon", "Die Lucombe-Eiche von Manadon", "Le chêne de Lucombe de Manadon", "El roble de Lucombe de Manadon", "La quercia di Lucombe di Manadon", "O carvalho de Lucombe de Manadon", "マナドンのルーカムオーク", "매너던의 루컴 참나무"],
    9: ["De Widey Oak", "Die Widey Oak", "Le Widey Oak", "El Widey Oak", "La Widey Oak", "O Widey Oak", "ワイディ・オーク", "와이디 오크"],
    10: ["De Copleston Oak", "Die Copleston Oak", "Le Copleston Oak", "El Copleston Oak", "La Copleston Oak", "O Copleston Oak", "コプルストン・オーク", "코플스턴 오크"],
    11: ["De grote plataan van Tamerton Foliot", "Die große Platane von Tamerton Foliot", "Le grand platane de Tamerton Foliot", "El gran plátano de Tamerton Foliot", "Il grande platano di Tamerton Foliot", "O grande plátano de Tamerton Foliot", "タマートン・フォリオットの大プラタナス", "태머턴 폴리엇의 큰 플라타너스"],
    12: ["De oude knoteik van Ham Green", "Die alte Kopfeiche von Ham Green", "Le vieux chêne têtard de Ham Green", "El viejo roble trasmocho de Ham Green", "La vecchia quercia capitozzata di Ham Green", "O velho carvalho podado de Ham Green", "ハム・グリーンの古いオーク", "햄 그린의 늙은 참나무"],
    13: ["De meerstammige eik van Littlewood Close", "Die mehrstämmige Eiche am Littlewood Close", "Le chêne à plusieurs troncs de Littlewood Close", "El roble de varios troncos de Littlewood Close", "La quercia a più tronchi di Littlewood Close", "O carvalho de vários troncos de Littlewood Close", "リトルウッド・クローズの株立ちのオーク", "리틀우드 클로즈의 여러 줄기 참나무"],
    14: ["De cipres bij de Belvedere", "Die Zypresse am Belvedere", "Le cyprès du Belvedere", "El ciprés del Belvedere", "Il cipresso del Belvedere", "O cipreste do Belvedere", "ベルヴェデーレのイトスギ", "벨베데레의 사이프러스"],
    15: ["De Plymouthpeer van Derriford", "Die Plymouth-Birne von Derriford", "Le poirier de Plymouth de Derriford", "El peral de Plymouth de Derriford", "Il pero di Plymouth di Derriford", "A pereira de Plymouth de Derriford", "デリフォードのプリマスナシ", "데리퍼드의 플리머스배나무"],
}
titles = {l: {"ply_%03d" % n: v[i] for n, v in N.items()} for i, l in enumerate(L)}
for name, d in (("trees", T), ("places", P), ("titles", titles)):
    with open(os.path.join(H, "plymouth-dec29-%s.json" % name), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")
print(len(T), "trees")
