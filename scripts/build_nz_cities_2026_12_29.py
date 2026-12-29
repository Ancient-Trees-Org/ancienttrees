"""Auckland and Wellington, the big-city run of 2026-12-29 (Hidde: the empty big cities of six countries).

    python3 scripts/build_nz_cities_2026_12_29.py

Facts come one tree at a time from the New Zealand Tree Register (all rights reserved: facts only, never
its text or photographs, always beside a second source), the councils' schedules, OpenStreetMap,
iNaturalist and the pages named per tree. Re-runnable: a tree already in its place is left alone. App first.
"""
import json

MISSING = {"url": None, "license": None, "attribution": None, "status": "missing"}
REG = "https://www.treeregister.nz/tree/view/%d"
S10 = "https://data-aucklandcouncil.opendata.arcgis.com/"
WCC = "https://gis.wcc.govt.nz/arcgis/rest/services/2024DistrictPlan/2024DistrictPlan/MapServer/78"
OBS = "https://www.inaturalist.org/observations/%d"
IMG = "https://inaturalist-open-data.s3.amazonaws.com/photos/%d/large.jpeg"


def inat(photo, obs, who, w, h, month, date):
    return {"url": IMG % photo, "license": "CC BY 4.0", "attribution": who + ", via iNaturalist",
            "attribution_url": OBS % obs, "status": "approved", "width": w, "height": h,
            "taken_month": month, "taken_month_basis": "the observation's date, " + date}


def tree(tid, name, species, reg, lat, lng, address, hood, story, how, access, sources, pin, notes,
         age="not documented", lo=None, hi=None, girth=None, height=None, photo=None, photos=None, best=None,
         precision="confirmed"):
    t = {"id": tid, "name": name, "species": species, "age_estimate": age, "age_min": lo, "age_max": hi,
         "location": {"address": address, "latitude": lat, "longitude": lng, "neighbourhood": hood},
         "story": story, "how_to_recognise": how, "verified_sources": [REG % reg] + sources, "access": access,
         "photo": photo or dict(MISSING), "location_precision": precision,
         "pin_source": {"kind": "register tree coordinate", "ref": pin, "date": "2026-12-29"},
         "curation_status": "flagged", "verify_notes": notes}
    if lo:
        t["age_basis"] = "source"
    if girth:
        t["girth_cm"] = girth
    if height:
        t["height_m"] = height
    if photos:
        t["photos"] = photos
    if best:
        t["best_time"] = best
    assert len(how) < 240, tid
    assert "\u2014" not in story + how + access, tid
    return t


CORK = "Albert Park, on the slope below the path near Bowen Lane, Auckland"
AKL = [
    tree("akl_008", "The Ombu of Albert Park", "Ombu (Phytolacca dioica)", 1259, -36.849892, 174.767968,
         "Albert Park, east of the flagpole and the old guns, Auckland", "Auckland CBD",
         "Auckland cut this tree down in the early 1970s, and it grew back. The hollow trunk had split and the city feared it would collapse. New trunks came up from the old base, and ten of them now stand on it.\n\nThe ombu comes from the grasslands of Argentina, where it stores water in its swollen trunk. The hollow base is almost four metres across. NZ Gardener magazine wrote in 2015 that generations of students, lovers and homeless people have slept inside. Sir George Grey, twice governor of New Zealand, gave it to the park. The tree register puts the planting between 1877 and 1879; the magazine says about 1840.",
         "You can recognise it by its swollen, hollow base with some ten trunks rising from it. It stands east of the flagpole and the two old guns; smaller ombus grow nearby.",
         "Free, in a public park in the city centre.",
         ["https://www.stuff.co.nz/life-style/home-property/nz-gardener/74347140/the-albert-park-tree-that-auckland-students-adore",
          "https://bts.nzpcn.org.nz/site/assets/files/20409/auck_1999_54_1_34-35.pdf", OBS % 410903967],
         "AR/1259; iNaturalist 410903967 (2026-10-26, accuracy 4 m) at 10 m",
         "Girth 1243 cm is over all ten stems above the buttress (2014). Register says a 1971 storm damaged it; NZ Gardener says the council felled it because the hollow trunk had split. Planting: register c1877-1879, NZ Gardener 'thought' c1840; the park was laid out around 1880. Open iNaturalist photographs (418385793, 343225301) were left out: 52 to 56 m from the pin and smaller ombus stand nearby.",
         age="planted about 1878, by the register", lo=145, hi=150, girth=1243, height=11.0),
    tree("akl_009", "The Cork Oak of Albert Park", "Cork Oak (Quercus suber)", 1545, -36.849043, 174.768556,
         CORK, "Auckland CBD",
         "Two great cork oaks stood on this slope until about 2020, when the other one fell. This one is probably from the 1870s, when Albert Park was made on the site of an army barracks. According to the tree register, the pair were the offspring of the first cork oaks planted in Auckland, by the explorer and botanist Dr Sinclair. The trunk is just over four metres round and the crown is 24 metres wide.",
         "You can recognise it by the thick, deeply furrowed bark and the long low limbs spreading from just above the ground. It stands on the slope below the path, near Bowen Lane.",
         "Free, in a public park in the city centre.",
         ["https://bts.nzpcn.org.nz/site/assets/files/20409/auck_1999_54_1_34-35.pdf", OBS % 141221636],
         "AR/1545; iNaturalist 141221636 (2022-11-06, accuracy 7 m) at 3 m",
         "Girth 406 cm at 0.2 m, the narrowest point below the branching (2019). Its twin AR/1546 is marked fallen c2020. Alive on iNaturalist 2026-01-01 at 11 m.",
         age="probably planted in the 1870s", lo=146, hi=156, girth=406, height=16.8,
         photo=inat(241881514, 141221636, "Stephen Thorpe", 768, 1024, 11, "2022-11-06"),
         photos=[inat(241881247, 141221636, "Stephen Thorpe", 768, 1024, 11, "2022-11-06")]),
    tree("akl_010", "The Coral Tree of Old Government House", "Coast Coral Tree (Erythrina caffra)", 581,
         -36.849595, 174.770583, "Old Government House, Princes Street and Waterloo Quadrant, Auckland", "Auckland CBD",
         "The brass plaque at the foot of this tree names the wrong species. It says Erythrina indica, but this is a coast coral tree from South Africa. The University of Auckland says it is thought to have been planted by Sir George Grey during his second term as governor, from 1861 to 1867. He had come back from governing the Cape Colony, in the part of the world where the tree grows wild. The trunk is eight metres round, and cables hold up the crown since it lost a large limb.",
         "You can recognise it by its huge low trunk, eight metres round, and the cables in the crown. It stands on the lawn in front of Old Government House.",
         "Free. The lawn belongs to the city campus of the University of Auckland, where people walk through.",
         ["https://www.auckland.ac.nz/en/about-us/community-services/old-government-house/history-of-old-government-house.html", S10, OBS % 18294947],
         "AR/0581; council Schedule 10 (schedule_id 15) verified position at 6 m",
         "Girth 803 cm at 0.6 m, the narrowest point below 1.4 m (2010). Planting 'said to have been' by Grey (university); register 1861-1864; an Auckland Botanical Society article says early 1850s. Newest iNaturalist record 2026-03-24 (344802283).",
         age="by tradition from the 1860s", lo=159, hi=175, girth=803, height=17.2),
    tree("akl_011", "The Duke's Norfolk Pine", "Norfolk Island Pine (Araucaria heterophylla)", 1544,
         -36.849948, 174.770935, "Old Government House, Princes Street, Auckland (southeast corner of the house)", "Auckland CBD",
         "Prince Alfred, Queen Victoria's second son, planted two Norfolk pines and a giant sequoia on this lawn on 18 May 1869, during the first royal visit to New Zealand. The New Zealand Herald hoped the next day that whoever came to own the property would leave the trees where they were. The university owns it now, and this pine is 45 metres tall. The university's own history gives the planting to Governor Grey instead.",
         "You can recognise it by its height, 45 metres, with branches in regular tiers. It stands at the southeast corner of Old Government House, a short walk from the coral tree.",
         "Free, in the grounds of Old Government House on the university's city campus.",
         ["https://www.auckland.ac.nz/en/about-us/community-services/old-government-house/history-of-old-government-house.html", S10, OBS % 264909316],
         "AR/1544; iNaturalist 264909316 (2025-03-11, accuracy 4 m, 'Planted on 18th May 1869 by Prince Alfred') at 6 m",
         "Height 45 m by laser, 2019. The register quotes the New Zealand Herald of 19 May 1869, p. 3. The university says 'said to have been planted by Sir George Grey'. Alive 2026-10-19 (iNaturalist 409376532, 3 m).",
         age="planted in 1869", lo=157, hi=157, girth=437, height=45.0),
    tree("akl_012", "The Waterloo Quadrant Oak", "Pedunculate Oak (Quercus robur)", 1708, -36.850138, 174.771722,
         "University of Auckland, Waterloo Quadrant, Auckland (in front of building 120)", "Auckland CBD",
         "The crown of this oak is 32 metres across, wider than the tree is tall. It stands on the Waterloo Quadrant side of the university, beside Old Government House. The trunk is 3.7 metres round. The New Zealand Tree Register guesses it was planted around 1845, a few years after Auckland was founded, and the city council protects it as a notable tree.",
         "You can recognise it by the crown, 32 metres across and wider than the tree is tall. It stands in front of building 120 of the university, on the Waterloo Quadrant side.",
         "Free, on the university's city campus, close to the public street.",
         [S10, OBS % 234636453],
         "AR/1708; council Schedule 10 (schedule_id 15) verified position at 7 m; iNaturalist 234636453 (2024-08-09, accuracy 7 m) at 6 m",
         "The c1845 date is the register's, with no basis given, so the band is wide. The university writes of two oaks from Windsor and Boscobel acorns at the northwestern corner of the Old Government House lawn: this is another tree, on the other side.",
         age="perhaps 160 to 180 years", lo=160, hi=180, girth=370, height=19.5),
    tree("akl_013", "The Bald Cypress of Myers Park", "Bald Cypress (Taxodium distichum)", 1095, -36.854918, 174.761083,
         "Myers Park, near the Greys Avenue entrance, Auckland", "Auckland CBD",
         "The New Zealand Tree Register calls this by far the largest bald cypress recorded in the country. It is 32 metres tall and five metres round. The species comes from the swamps of the southern United States and drops its needles in winter. This one was planted around 1915, in a narrow gully that had been a slum until the city made a park of it.",
         "You can recognise it by its feathery green crown, taller than the palms around it. It stands on the west side of the park, a short way in from the Greys Avenue entrance.",
         "Free, in a public park between Queen Street and Greys Avenue.",
         ["https://en.wikipedia.org/wiki/Myers_Park,_Auckland", S10, OBS % 38938062],
         "AR/1095; council Schedule 10 (schedule_id 20, Swamp Cypress) verified position at 1 m; iNaturalist 38938062 (2020-02-21, accuracy 5 m) at 4 m",
         "Measured 2013: 32.4 m, girth 502 cm. Newest open record 2020; on the council's operative schedule.",
         age="about 110 years", lo=105, hi=115, girth=502, height=32.4,
         photo=inat(61861779, 38938062, "Stephen Thorpe", 768, 1024, 2, "2020-02-21")),
    tree("akl_014", "The Moreton Bay Fig of Auckland Domain", "Moreton Bay Fig (Ficus macrophylla)", 1252,
         -36.858418, 174.776471, "Auckland Domain, where Domain Drive meets Lower Domain Drive, Auckland", "Grafton",
         "The trunk of this fig is more than nine metres round, measured above the buttresses. The crown is nearly 39 metres across, and the roots run over the ground like low walls. The tree stands beside the statue of the poet Robert Burns in Auckland's oldest park. Nobody has written down when it was planted.",
         "You can recognise it by the roots spreading like low walls and a crown nearly 39 metres wide. It stands beside the statue of Robert Burns, where Domain Drive meets Lower Domain Drive.",
         "Free, in a public park.",
         ["https://www.openstreetmap.org/node/8302145429", OBS % 235451901],
         "AR/1252; OpenStreetMap tree node 8302145429 at 3 m; iNaturalist 220117676 (2024-06-03, accuracy 6 m) at 1 m",
         "Girth 940 cm at 1.4 m, the narrowest point above the buttressing (2014). No planting date in any source. Alive 2025-12-14 (iNaturalist 330826592, 12 m).",
         girth=940, height=17.6,
         photo=inat(418741527, 235451901, "Frank Ashwood", 1024, 768, 8, "2024-08-13"),
         photos=[inat(418741572, 235451901, "Frank Ashwood", 1024, 576, 8, "2024-08-13")]),
]

GARDEN = "https://upload.wikimedia.org/wikipedia/commons/d/d0/Wellington_Botanic_Garden_P%C5%8Dhutukawa.jpg"
WLG = [
    tree("wlg_002", "The Pōhutukawa of The Terrace", "Pohutukawa (Metrosideros excelsa)", 77, -41.281898, 174.774925,
         "In front of the Wellington Club, 88 The Terrace, Wellington", "Wellington Central",
         "The office building behind this tree has a dent in it. When the Wellington Club had a new home designed here in the late 1980s, the council required the front to curve inwards so the branches could stay. Then thousands of sparrows and starlings came to roost above the entrance. The club tried nets, recorded alarm calls, hoses and stuffed rats. The tree has ten stems, together almost ten metres round.",
         "You can recognise it by the building behind it, whose front curves inwards to make room. It has ten stems and spreads over the pavement of The Terrace.",
         "Free to see from the pavement of The Terrace.",
         ["https://en.wikipedia.org/wiki/The_Terrace,_Wellington", WCC, OBS % 101314644],
         "WTR/0077; Wellington City Council 2024 District Plan, notable tree 186, at 4 m",
         "Girth 974 cm over ten stems at 1.4 m (2010). Curve required by the council: register; architects Warren & Mahoney and the birds: Wikipedia, citing Duthie in NZ Gardener, April 1993. On the council's 2024 schedule.",
         girth=974, height=14.2),
    tree("wlg_003", "The Royal Pōhutukawa of Parliament", "Pohutukawa (Metrosideros excelsa)", 2000, -41.278043, 174.777417,
         "Parliament grounds, Molesworth Street side, Wellington (below the Seddon statue)", "Pipitea",
         "This tree was burned on one side on 2 March 2022, the day the occupation of Parliament's grounds ended. The playground slide beside it had been set on fire. The slide was destroyed and later rebuilt, and the tree lost some large branches and recovered. The Prince of Wales, later King Edward VIII, had planted it on 7 May 1920. Newspapers of the time counted 15,000 children at his welcome in front of Parliament House.",
         "You can recognise it by its five stems and its place just below the statue of Richard Seddon, close to the playground slide in front of Parliament House.",
         "Free, in the grounds of Parliament, which are open to walk through.",
         ["https://www.openstreetmap.org/node/2640313666", "https://commons.wikimedia.org/wiki/File:NZ_Parliament_Grounds_Mar_2022_07.jpg"],
         "WTR/2000 (observed September 2024); OpenStreetMap node 2640313666 'Prince of Wales Royal Pohutakawa' at about 7 m",
         "Register entry by M. Lloyd, 2024, citing the New Zealand Times of 8 May 1920. The Commons photograph of 12 March 2022 shows the burned slide and scorched crowns of two pohutukawa; which one is the royal tree cannot be told, so it is a source and not the page's photograph.",
         age="planted in 1920", lo=106, hi=106, height=12.0),
    tree("wlg_004", "The Duke's Pine at Parliament", "Norfolk Island Pine (Araucaria heterophylla)", 1986, -41.278478, 174.777639,
         "Parliament grounds, by the main walkway to the Beehive, Molesworth Street, Wellington", "Pipitea",
         "Prince Alfred, the Duke of Edinburgh, planted this Norfolk pine on 15 April 1869, four years after Parliament moved to Wellington. The buildings around it have changed many times since. At 25 metres it is short for its age. A second Norfolk pine close by went in some thirty years later, without a prince.",
         "You can recognise it as the older of two Norfolk pines, 3.8 metres round. It stands by the main walkway up to the Beehive, near the corner of Molesworth Street.",
         "Free, in the grounds of Parliament, which are open to walk through.",
         ["https://www.openstreetmap.org/node/2660569492"],
         "WTR/1986 (observed August 2024); OpenStreetMap node 2660569492 'Duke of Edinburgh's Norfolk Island Pine' at 14 m",
         "The register cites the Evening Post of 16 April 1869, p. 2. A Wellington heritage page dates the Norfolk pines here to the early 1900s, which fits the second pine, not this one. Girth 377 cm.",
         age="planted in 1869", lo=157, hi=157, girth=377, height=25.0),
    tree("wlg_005", "The Selwyn Oak", "Pedunculate Oak (Quercus robur)", 301, -41.279492, 174.773973,
         "Bolton Street Cemetery, about 25 metres in from the Bolton Street entrance, Wellington", "Thorndon",
         "This oak is believed to have been planted by George Selwyn, New Zealand's first Anglican bishop. The memorial trail of Bolton Street Cemetery says it may have been as early as 1842. The tree register thinks about 1870. When the cemetery was made into a park, the oak was carefully protected. The trunk is 3.8 metres round.",
         "You can recognise it as the large oak about 25 metres in from the Bolton Street entrance, with a pōhutukawa close beside it. The grave of Archdeacon Fancourt lies just north of it.",
         "Free, in a public cemetery and park.",
         ["https://wellingtongardens.nz/assets/Documents/memorial-trail-bolton-street-cemetery.pdf", "https://en.wikipedia.org/wiki/Bolton_Street_Memorial_Park"],
         "WTR/0301, tree coordinate and description '25 metres in from the Bolton Street entrance'",
         "Measured 2010: 17.1 m, girth 377 cm. Stop 43 on the council's memorial trail. No dated sign of life after 2010 was found beyond the trail leaflet.",
         age="between 155 and 184 years", lo=155, hi=184, girth=377, height=17.1),
    tree("wlg_006", "The Pōhutukawa by the Soundshell", "Pohutukawa (Metrosideros excelsa)", 405, -41.281148, 174.76639,
         "Wellington Botanic Garden, just west of the Soundshell, Glenmore Street, Wellington", "Kelburn",
         "George Glen, who ran Wellington's parks from 1901 to 1918, planted this pōhutukawa around 1906 at his own home in the garden. He used the tree in many of the city's plantings, and this was one of the first. Twelve stems fan out from the ground, together 13 metres round, and old postcards of the garden show it.",
         "You can recognise it by its twelve stems fanning out from the ground into one round crown. It stands by the flower beds just west of the Soundshell.",
         "Free, in the public botanic garden.",
         ["https://commons.wikimedia.org/wiki/File:Wellington_Botanic_Garden_P%C5%8Dhutukawa.jpg", OBS % 338817439],
         "WTR/0405; iNaturalist 338817439 (2026-02-11, accuracy 4 m) at 9 m",
         "Girth 1300 cm over all twelve stems (1992); the largest stem is 1.5 m. The Commons photograph has no geotag; it shows the same fan of stems, flower beds and palm as iNaturalist 338817439 and 101315049 at this spot.",
         age="planted around 1906", lo=118, hi=122, girth=1300, height=19.0,
         photo={"url": GARDEN, "license": "CC BY-SA 4.0", "attribution": "Panamitsu, via Wikimedia Commons",
                "attribution_url": "https://commons.wikimedia.org/wiki/File:Wellington_Botanic_Garden_P%C5%8Dhutukawa.jpg",
                "status": "approved", "width": 4608, "height": 3456, "taken_month": 1, "taken_month_basis": "the camera's date, 2022-01-08"},
         best={"months": [12, 1], "kind": "flowers", "label": "December and early January, when the crown turns red"}),
    tree("wlg_007", "Plimmer's Oak", "Pedunculate Oak (Quercus robur)", 5, -41.28606, 174.77509,
         "Plimmer Steps, off Lambton Quay, Wellington", "Wellington Central",
         "This oak has a crack in its trunk, a hollow core and few branches left, and in 2023 it was still a finalist for New Zealand's Tree of the Year. John Plimmer, a settler who called himself the father of Wellington, planted it in what was then his garden. One account says at least 172 years before that contest. Another says Sir George Grey sent him the acorn from South Africa, which would make it about ten years younger. The council has said it may stay as long as it is no danger to anybody.",
         "You can recognise it by its cut-back crown and cracked trunk, halfway down Plimmer Steps, with a plaque. The healthier oak at the top of the steps was planted in 1991.",
         "Free, beside a public stairway in the city centre.",
         ["https://www.rnz.co.nz/news/environment/489961/far-from-mighty-oak-on-death-s-door-still-a-tree-of-the-year-contender",
          "https://wellingtonsteps.com/2018/08/06/plimmers-steps/", WCC, "https://www.openstreetmap.org/node/6065420946"],
         "WTR/0005; Wellington City Council 2024 District Plan, notable tree 252, at 1 m; OpenStreetMap node 6065420946",
         "In poor health: reduced after a crack in 2017, reprieve confirmed May 2023, on the council's 2024 schedule. No news found from 2025 or 2026, so its state today is not certain. Grey governed the Cape Colony; the register dates the acorn to 1859-1861.",
         age="between 165 and 176 years", lo=165, hi=176, girth=258, height=12.6),
    tree("wlg_008", "The Norfolk Pine of Inverlochy House", "Norfolk Island Pine (Araucaria heterophylla)", 294, -41.294319, 174.770116,
         "Beside Inverlochy House, 3 Inverlochy Place, Te Aro, Wellington", "Te Aro",
         "This Norfolk pine stands six metres from the corner of the house whose owner planted it. T.K. McDonald put it in around 1870. It is now 32 metres tall, beside a restored wooden house that is now an art school. The trunk is 4.4 metres round.",
         "You can recognise it by its height, 32 metres. It stands immediately to the left of Inverlochy House as you face the front steps.",
         "Free to see from Inverlochy Place. The house is an art school run by a trust.",
         [WCC, "https://commons.wikimedia.org/wiki/File:Inverlochy_House_1.jpg"],
         "WTR/0294; Wellington City Council 2024 District Plan, notable tree 34, at 1 m",
         "Measured April 2017. On the council's 2024 schedule. Commons photographs of the house show only a few branches.",
         age="planted around 1870", lo=150, hi=160, girth=437, height=32.4),
]


def main():
    for slug, new in (("auckland", AKL), ("wellington", WLG)):
        path = "data/cities/%s.json" % slug
        d = json.load(open(path, encoding="utf-8"))
        have = {t["id"] for t in d["trees"]}
        d["trees"] += [t for t in new if t["id"] not in have]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
