"""Writes the three Albania files of 2026-12-30 (written, places, titles) from the
facts below. Run once: python3 data/research/albania-dec30-source.py
Facts: data/research/albania-{north,centre,south}-verified.json and the state list
(albania-monuments.json). Crown widths are our own measurements on Esri World
Imagery at zoom 18, by eye, rounded; they are never put in a field, only in prose."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
L = lambda n: json.load(open(os.path.join(H, n), encoding="utf-8"))
MON = {t["ref"]: t for t in L("albania-monuments.json")["trees"]}
V = {t["ref"]: t for r in ("north", "centre", "south") for t in L("albania-%s-verified.json" % r)}
AIR = {t["ref"]: t["image_date"] for t in L("albania-aerial-look.json")["trees"]}
MONTH = "January February March April May June July August September October November December".split()
when = lambda ref: "%s %s" % (MONTH[int(AIR[ref][4:6]) - 1], AIR[ref][:4])
REG = "https://www.arcgis.com/home/item.html?id=8e661184dd1f482a9b3b309af9e13f70"
WIKI = "https://sq.wikipedia.org/wiki/Lista_e_monumenteve_natyrore_n%C3%AB_Shqip%C3%ABri"
PLANE, OAK, TURKEY = "Oriental Plane (Platanus orientalis)", "Oak (Quercus sp.)", "Turkey Oak (Quercus cerris)"
CYP, OLIVE, PINE, ELM = "Mediterranean Cypress (Cupressus sempervirens)", "Olive (Olea europaea)", "Austrian Pine (Pinus nigra)", "Elm (Ulmus sp.)"

# ref, place, id, name, species, precision, story, recognise, access, extra fields
T = [
("p146", "libohove", "lbh_001", "The Plane of Libohovë", PLANE, "confirmed",
 "Café tables stand in the shade of this plane, which covers about 600 square metres. The trunk is seven metres round and the tree is 32 metres high. In Libohovë they say it was planted in the 16th century, and some name a local barber as the man who did it. A stream and a fountain run beside it.",
 "You can recognise it by its size and by the sign fixed to the trunk. It stands in the town centre by the bend in the main road, with a fountain beside it.",
 "Free, in the town centre, with café tables under it.",
 dict(girth_cm=700, height_m=32, age_estimate="about 500 years, by local tradition", age_min=450, age_max=600)),
("a282", "piraj", "prj_001", "The Plane of Piraj", PLANE, "confirmed",
 "Weddings are held under this plane, and so are election meetings. The trunk is 7.3 metres round and the crown was 40 metres across before lightning broke some of its branches. The legend is that a horseman fighting the Turks stopped to drink at the spring here and pushed his riding stick into the ground, and that the stick grew. The historian Paulin Zefi puts it at more than 400 years.",
 "You can recognise it by the very wide single crown. It stands in open meadow at Piraj, near a spring.",
 "Open ground beside a track in the village, about 10 kilometres from Lezhë.",
 dict(girth_cm=730, height_m=23, age_estimate="more than 400 years, by a local historian", age_min=400, age_max=None)),
("p87", "elbasan", "elb_001", "The Plane of the Bezistan", PLANE, "confirmed",
 "Fire has burned this trunk hollow in places, and it still carries a round crown on four great branches. It is seven metres round. The plane shaded the old market square of Elbasan, the Bezistan, where traders met. It is thought to be more than 500 years old.",
 "You can recognise it by the open, burned-out trunk with four great branches. It stands outside the castle gate, next to the old fountain and the remains of the basilica.",
 "Free, on the public square by the castle gate.",
 dict(girth_cm=700, height_m=20, age_estimate="more than 500 years, by local reckoning", age_min=500, age_max=None)),
("p86", "berzeshte", "bzq_001", "The Plane of Bërzeshtë", PLANE, "approximate",
 "The village of Bërzeshtë holds a summer festival around this plane. It is 8.2 metres round and 26 metres high, and villagers used to meet under it to talk things over. When heavy rain damaged the wall that holds up its roots in December 2017, the mayor asked for help to save it. Its age is given as about 560 years.",
 "You can recognise it by the enormous trunk, 8.2 metres round, with a retaining wall at its foot. The pin is on the village restaurant that carries the tree's name.",
 "In the village, reached by the country road from Qukës.",
 dict(girth_cm=820, height_m=26, age_estimate="about 560 years, by local reckoning", age_min=500, age_max=600)),
("p77", "gjinar", "gjr_001", "The Church Oak of Gjinar", OAK, "approximate",
 "Nine branches come off the trunk of this oak beside the church of Gjinar. In 2014 it was measured at 6.7 metres round and 22 metres high, and put at about 300 years. The village lies at 900 metres, about 22 kilometres from Elbasan.",
 "You can recognise it by the trunk, 6.7 metres round, and its nine branches. It stands beside the village church.",
 "Beside the village church.",
 dict(girth_cm=670, height_m=22, age_estimate="about 300 years, by a 2014 study", age_min=250, age_max=350)),
("p185", "leskovik", "lkq_001", "The Plane of Leskovik", PLANE, "confirmed",
 "Leskovik lies 900 metres up, and its main street runs towards this plane. The tree is 18 metres high under a crown shaped like a dome. The town calls it 300 years old. One account gives the trunk as 4.4 metres round and another as 6.9.",
 "You can recognise it by the wide, dome-shaped crown. It is the biggest tree on the square in the centre of Leskovik.",
 "Free, in the town centre beside the main road.",
 dict(height_m=18, age_estimate="about 300 years, by the municipality", age_min=220, age_max=300)),
("p173", "pogradec", "pdc_001", "The Cypress of the Dormition Church", CYP, "approximate",
 "Many cypresses were once planted here, and this is the only one left. It is 18 metres high, with a trunk about a metre across, and thought to be about 230 years old. It stands in the courtyard of the Church of the Dormition, five minutes' walk from the centre of Pogradec.",
 "You can recognise it by the tall, narrow cone. It is the single cypress in the courtyard of the Church of the Dormition.",
 "In the church courtyard, five minutes on foot from the centre.",
 dict(height_m=18, age_estimate="about 230 years, by the municipal tourism site", age_min=200, age_max=250,
      location_site=dict(name="Courtyard of the Church of the Dormition", radius_m=30))),
("p308", "llogara", "lqz_001", "The Flag Pine of Llogara", PINE, "approximate",
 "The wind has bent this pine into the shape of a flag. It stands at 910 metres on the Llogara pass, is about 20 metres high and only about a hundred years old. More trees around it have been bent the same way, and a short path with signs runs past them.",
 "You can recognise it by the trunk and crown, both bent sideways like a flag. It stands on the Vlorë side of the pass, a short flat walk from the road.",
 "Free, in Llogara National Park, on a short flat path from the road between Vlorë and Dhërmi.",
 dict(height_m=20, age_estimate="about 100 years", age_min=80, age_max=150)),
("p316", "palase", "pls_001", "The Plane of Palasë", PLANE, "confirmed",
 "The village of Palasë is built around this plane, which is said to be about 400 years old. Seen from the air, its crown is about 30 metres across and reaches over the roofs beside it.",
 "You can recognise it by the massive trunk behind a low railing. It is the one big tree in the middle of the village.",
 "Free, in the village centre.",
 dict(age_estimate="about 400 years, by local reckoning", age_min=300, age_max=500)),
("off-list", "kruje", "krj_001", "Skanderbeg's Olive", OLIVE, "confirmed",
 "Legend says that Skanderbeg planted this olive on his wedding day, and that newlyweds in Albania have planted olives ever since. That would make it more than 550 years old, and nobody has proved it. The tree stands among the graves in front of the Dollma Tekke, a Bektashi shrine inside the castle that the Dollma family has looked after since 1789.",
 "You can recognise it by the knotted trunk. It stands among the graves in front of the Dollma Tekke, at the southern corner of the castle.",
 "Inside the walls of Krujë castle, where people live and visitors walk freely. It stands among graves.",
 dict(age_estimate="about 550 years, by legend", age_min=None, age_max=None)),
("p73", "kruje", "krj_002", "The Taslloi Plane", PLANE, "approximate",
 "Fire has hollowed out this plane under the wall of Krujë castle. The trunk is about a metre and a half across. A spring runs beside it, and stone steps climb from the little square into the castle.",
 "You can recognise it by the trunk, hollowed by fire. It stands on a small square with a spring, below the castle wall.",
 "Free, on a small square below the castle.", {}),
("p235", "kacinar", "kcn_001", "The Plane of Kaçinar", PLANE, "approximate",
 "This village is said to be named after its plane. People travelling to Shkodër would say they were going \"ka çinari\", by the plane, and the name Kaçinari is on record from the 15th century. Assemblies met in its shade, and the chiefs of Mirdita were photographed under it with Bajram Curri. Nobody knows how old it is.",
 "You can recognise it as the great plane of the village, near the church.",
 "In the village, near the church.", {}),
("p117", "ballsh", "bls_001", "The Plane of Ballsh", PLANE, "confirmed",
 "Between the flat roofs of Ballsh one green crown stands out, about 25 metres across. It belongs to this plane in the middle of the town, which Albania has listed as a natural monument.",
 "You can recognise it by the broad crown, far wider than the street trees around it. It stands among the buildings off Bulevardi Rrapo Hekali.",
 "Free, in the town centre.", {}),
("p150", "progonat", "pgq_001", "The Plane of Progonat", PLANE, "confirmed",
 "Seen from the air, the crown of this plane is wider than the houses next to it, more than 30 metres across. It stands beside the road in Progonat, a mountain village in Kurvelesh. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, more than 30 metres across. It stands beside the road in the middle of the village.",
 "Free, beside the village road.", {}),
("p144", "fushebardhe", "fsb_001", "The Plane of Fushëbardhë", PLANE, "confirmed",
 "The open square of Fushëbardhë ends under this plane, whose crown is about 25 metres across. Albania has listed it as a natural monument.",
 "You can recognise it by the dark crown, about 25 metres across. It stands at the edge of the open square in the village.",
 "At the village square.", {}),
("p315", "nivice-bubar", "nvb_001", "The Plane of Nivicë-Bubar", PLANE, "confirmed",
 "The lanes of Nivicë-Bubar come together at this plane. It has a round crown about 20 metres across, and Albania has listed it as a natural monument.",
 "You can recognise it by the round crown, about 20 metres across. It stands where the village lanes meet.",
 "Free, where the village lanes meet.", {}),
("p311", "dhiver", "dhv_001", "The Plane of Dhivër", PLANE, "confirmed",
 "This plane reaches over the lane in Dhivër with a crown of more than 20 metres. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, more than 20 metres across, reaching over the lane.",
 "Free, beside the lane in the village.", {}),
("p231", "zejmen", "zjm_001", "The Markatonaj Oak", OAK, "approximate",
 "The graves of Zejmen run right up to the edge of this oak. Its crown is more than 30 metres across. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, more than 30 metres across, the largest at the cemetery. It stands on the edge of the graves.",
 "At the village cemetery. Keep to the paths between the graves.", {}),
("p107", "pajove", "pjv_001", "The Elm of Tabaku", ELM, "confirmed",
 "The graves of a village cemetery near Pajovë lie in a ring around this elm. Its crown is more than 25 metres across. Albania has listed it as a natural monument.",
 "You can recognise it by the wide crown, the largest among the graves. It stands in the middle of the cemetery.",
 "In a village cemetery. Keep to the paths between the graves.", {}),
("p52", "peladhi", "pld_001", "The Turkey Oak of Peladhi", TURKEY, "confirmed",
 "Two dirt roads meet under this Turkey oak in Peladhi. Its crown is more than 25 metres across. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, more than 25 metres across. It stands on its own where two dirt roads meet.",
 "Free, beside the road.", {}),
("p51", "kovashice", "kvh_001", "The Turkey Oak of Kovashicë", TURKEY, "confirmed",
 "This Turkey oak has a patch of open ground to itself among the houses of Kovashicë. Its crown is about 20 metres across, and Albania has listed it as a natural monument.",
 "You can recognise it by its place, alone on the open ground between the houses and the road.",
 "Free, on open ground in the village.", {}),
("p43", "frankth", "fkh_001", "The Tusha Oak of Frankth", OAK, "confirmed",
 "A handful of graves lie around this oak in Frankth. Its crown is about 25 metres across, and Albania has listed it as a natural monument.",
 "You can recognise it by the crown, about 25 metres across. It stands beside the lane with small groups of graves around it.",
 "Beside the lane, at a small cemetery. Keep off the graves.", {}),
("p6", "sinje", "snj_001", "The Oak of the Prokopi Fountain", OAK, "confirmed",
 "This oak is named after a fountain. It shades one side of a paved terrace on the road between Sinjë and Mbreshtan, with a crown of more than 25 metres. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, more than 25 metres across, over the corner of a paved terrace. It stands beside the road.",
 "Free, beside the road between Sinjë and Mbreshtan.", {}),
("p7", "sinje", "snj_002", "The Oak of Mbolan", OAK, "confirmed",
 "The road into Mbolan runs up to this oak, which spreads almost 30 metres. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, almost 30 metres across, the widest in the village. It stands where the dirt road reaches the houses.",
 "Beside the village road.", {}),
("p55", "kercisht", "krc_001", "The Plane of Kërçisht", PLANE, "confirmed",
 "In Kërçisht the lanes bend around this plane. Its crown is about 25 metres across and fills the space between the houses. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, about 25 metres across. It stands between the houses where the lanes meet.",
 "Free, where the lanes meet.", {}),
("p320", "vlore", "vlo_001", "The Plane of the Muradie Mosque", PLANE, "approximate",
 "This plane grows next to the Muradie Mosque in the centre of Vlorë, and its crown is wider than the dome. Albania has listed it as a natural monument.",
 "You can recognise it by its place, on the grass a few steps from the minaret of the Muradie Mosque.",
 "Free, on the public square beside the mosque.", {}),
("p273", "shkoder", "shk_001", "The Hoxhë Dheut Plane", PLANE, "confirmed",
 "This plane fills a whole street corner in Shkodër, with a crown of more than 30 metres between the houses. Albania has listed it as a natural monument.",
 "You can recognise it by the crown, more than 30 metres across, over the street and the parked cars. No other tree near it comes close.",
 "Free, in the street, at all hours.", {}),
("p247", "shkoder", "shk_002", "The Tophana Plane", PLANE, "confirmed",
 "The street in the Tophana quarter runs around this plane, which grows between the houses. Albania has listed it as a natural monument, and the Hoxhë Dheut Plane is less than a kilometre away.",
 "You can recognise it by its place, in the street itself, between the houses of the Tophana quarter.",
 "Free, in the street.", {}),
("a291", "shkoder", "shk_003", "The Plane at the Church of Our Lady", PLANE, "approximate",
 "Below the castle of Shkodër this plane stands between a church and the main road. Albania has listed it as a natural monument, together with the small patch of ground around it.",
 "You can recognise it by its place, between the red roofs of the church and the main road. It is the plane closest to the road.",
 "Free, beside the main road.", {}),
]
OLIVE_SRC = V["off-list"]["verified_sources"]
PLACE = {  # city, first sentences
"libohove": ("Libohovë", "Libohovë is a small town in the Gjirokastër region, in the south of Albania."),
"piraj": ("Piraj", "Piraj is a village about 10 kilometres from Lezhë, in the north of Albania."),
"elbasan": ("Elbasan", "Elbasan is a city in the middle of Albania, with an old castle quarter at its heart."),
"berzeshte": ("Bërzeshtë", "Bërzeshtë is a village in the hills near Qukës, in the east of Albania."),
"gjinar": ("Gjinar", "Gjinar is a mountain village at 900 metres, about 22 kilometres from Elbasan."),
"leskovik": ("Leskovik", "Leskovik is a mountain town at 900 metres in the south-east of Albania."),
"pogradec": ("Pogradec", "Pogradec is a town on Lake Ohrid, in the east of Albania."),
"llogara": ("Llogara", "Llogara is the mountain pass on the road between Vlorë and the Albanian Riviera, inside a national park."),
"palase": ("Palasë", "Palasë is a village on the Albanian Riviera, below the Llogara pass."),
"kruje": ("Krujë", "Krujë is the castle town of Skanderbeg, in the hills north of Tirana."),
"kacinar": ("Kaçinar", "Kaçinar is a village in Mirditë, in the mountains of northern Albania."),
"ballsh": ("Ballsh", "Ballsh is a town in Mallakastër, in the south-west of Albania."),
"progonat": ("Progonat", "Progonat is a mountain village in Kurvelesh, in the south of Albania."),
"fushebardhe": ("Fushëbardhë", "Fushëbardhë is a village in the municipality of Gjirokastër, in the south of Albania."),
"nivice-bubar": ("Nivicë-Bubar", "Nivicë-Bubar is a village above the southern coast of Albania, in the municipality of Himarë."),
"dhiver": ("Dhivër", "Dhivër is a village in the municipality of Finiq, in the far south of Albania."),
"zejmen": ("Zejmen", "Zejmen is a village in the municipality of Lezhë, in the north of Albania."),
"pajove": ("Pajovë", "Pajovë is a village in the municipality of Peqin, in the middle of Albania."),
"peladhi": ("Peladhi", "Peladhi is a village near Zerqan in the municipality of Bulqizë, in the north-east of Albania."),
"kovashice": ("Kovashicë", "Kovashicë is a village near Shupenzë in the municipality of Bulqizë, in the north-east of Albania."),
"frankth": ("Frankth", "Frankth is a village in Mat, in the north of Albania."),
"sinje": ("Sinjë", "Sinjë is a village in the hills of the municipality of Berat. Its two old oaks stand about two and a half kilometres apart."),
"kercisht": ("Kërçisht", "Kërçisht is a village near Maqellarë in the municipality of Dibër, in the north-east of Albania."),
"vlore": ("Vlorë", "Vlorë is a port city in the south-west of Albania."),
"shkoder": ("Shkodër", "Shkodër is the largest city in the north of Albania. Three of its planes have been listed by the state, two of them less than a kilometre apart."),
}
C = "https://commons.wikimedia.org/wiki/File:"
U = "https://upload.wikimedia.org/wikipedia/commons/"
PHOTO = {
"elb_001": dict(url=U + "c/c8/Rrapi_I_Bezistanit.jpg", license="CC BY-SA 4.0", attribution="Leli Celi", attribution_url=C + "Rrapi_I_Bezistanit.jpg", status="approved", width=3000, height=4000, taken_month=9),
"lkq_001": dict(url=U + "9/96/Rrapi_i_Leskovikut.jpg", license="CC0", attribution="Albinfo", attribution_url=C + "Rrapi_i_Leskovikut.jpg", status="approved", width=3264, height=2079, taken_month=5),
"pls_001": dict(url=U + "d/dd/Rrapi_i_Palas%C3%ABs.jpg", license="CC BY-SA 4.0", attribution="Genti Mile", attribution_url=C + "Rrapi_i_Palas%C3%ABs.jpg", status="approved", width=2592, height=3888, taken_month=5),
}
low = lambda n: "the " + n[4:] if n.startswith("The ") else n
out, by = [], {}
for ref, place, i, name, sp, prec, story, rec, access, x in T:
    v, m = V.get(ref, {}), MON.get(ref)
    la, lo = (v["latitude"], v["longitude"]) if v else (m["latitude"], m["longitude"])
    pin = v.get("pin_source") or "Point on the Albanian state list of natural monuments, on a single large crown in Esri World Imagery of %s." % when(ref)
    note = []
    if ref == "p231":
        la -= 0.00015
        pin = "State list point moved about 16 metres south onto the one large crown in Esri World Imagery of %s." % when(ref)
    if ref == "p86":
        la, lo = 41.05207, 20.45387
        pin = "The restaurant Rrapi Bërzeshtes in OpenStreetMap, named after the tree. The state list point lies 500 metres north, among houses."
        note.append("Two points 500 m apart. The restaurant was chosen because it carries the tree's name; the wood around it hides which crown is the plane.")
    src = list(v.get("verified_sources") or [])
    src = [s for s in src if s.startswith("http")]
    t = dict(place=place, id=i, name=name, species=sp, age_estimate="", age_min=None, age_max=None)
    t.update({k: w for k, w in x.items()})
    if t["age_estimate"]:
        t["age_basis"] = "source"
    t["location"] = dict(address="%s, Albania" % PLACE[place][0], latitude=round(la, 7), longitude=round(lo, 7), neighbourhood=PLACE[place][0])
    t.update(story=story, how_to_recognise=rec)
    if ref != "off-list":
        t["official_register"] = dict(name="Albanian state list of natural monuments", url=REG)
        src += [s for s in (REG, WIKI) if s not in src]
        note.append("On the state list as '%s' (%s). A new list was approved on 2026-12-24 with 59 objects struck off, among them cut and dried trees; the names were not published where we could read them, so this tree may have left the list." % (m["name"].strip(), ref))
        if AIR.get(ref):
            note.append("Life: Esri World Imagery of %s, looked at on 2026-12-30." % when(ref))
    if v.get("alive_evidence"):
        note.append("Also: %s (%s)." % (v["alive_evidence"]["what"], v["alive_evidence"].get("date", "undated")))
    if v.get("doubts"):
        note.append("Doubts: " + v["doubts"])
    t.update(access=access, location_precision=prec, pin_source=pin, curation_status="flagged", verify_notes=" ".join(note), verified_sources=src)
    t["photo"] = PHOTO.get(i, dict(status="missing"))
    out.append(t); by.setdefault(place, []).append((t, ref))
places = {}
for p, (city, first) in PLACE.items():
    ts = by[p]; a, ref = ts[0]; n = a["name"]
    g = a.get("girth_cm"); h = a.get("height_m")
    size = " and ".join(([("%.1f metres round" % (g / 100)).replace(".0 ", " ")] if g else []) + (["%d metres tall" % h] if h else []))
    kind = a["species"].split(" (")[0].lower().replace("turkey", "Turkey").replace("mediterranean", "Mediterranean").replace("austrian", "Austrian")
    art = "an" if kind[0] in "aeioAEIO" else "a"
    lead = ("The old trees of %s are %s." % (city, " and ".join([", ".join(low(t["name"]) for t, _ in ts[:-1]), low(ts[-1][0]["name"])]))) if len(ts) > 1 else ("The old tree of %s is %s, %s %s%s." % (city, low(n), art, kind, " " + size if size else ""))
    aged = " Its age is given as %s." % a["age_estimate"] if a["age_estimate"] and len(ts) == 1 else ""
    faq = [dict(q="How old is %s?" % low(n), a=(a["age_estimate"][0].upper() + a["age_estimate"][1:] + ".") if a["age_estimate"] else "No age is on record for it.")]
    if size:
        faq.append(dict(q="How big is it?", a="It is %s." % size))
    faq.append(dict(q="Can I visit it?", a=a["access"]))
    many = len(ts) > 1
    seen = [r for _, r in ts if r in AIR and AIR[r]]
    listed = ("Albania's government keeps one list of natural monuments, and single trees stand on it beside caves, springs and rock formations. "
              "The list dates from December 2002 and was renewed in December 2026. Before that renewal 59 monuments were put forward to be taken off, partly because trees on the list had been cut, had dried out or had burned, and 26 were put forward to be added. "
              "On the public map of the list we counted 231 entries that are a tree or a group of trees. Planes are the largest group among them, and an Albanian plane is called rrap or \u00e7inar. Oaks come next, under the names lis, dushk and qarr.")
    air = ("We looked at an aerial photograph of %s, and %s." % (when(seen[0]), "the crown stands out clearly" if a["location_precision"] == "confirmed" else "trees stand at the spot, though the pin may be some metres off")) if seen and ref != "p86" else ("The pin is on the village restaurant named after the tree, so look for the trunk close by." if ref == "p86" else "")
    if ref == "off-list":
        air = "The olive itself is not on the state list, but the plane below the castle wall is."
    tail = "Albania has listed %s as %s." % ("them" if many else "it", "natural monuments" if many else "a natural monument") if ref != "off-list" else "The two trees stand less than a hundred metres apart."
    places[p] = dict(city=city, country="Albania", status="needs_curation",
        intro="%s %s%s %s" % (first, lead, aged, "You find how to reach %s with each tree." % ("them" if len(ts) > 1 else "it") if len(ts) > 1 else a["how_to_recognise"].split(". ", 1)[-1]),
        meta_description="Albania. " + lead + (aged if len(lead + aged) < 148 else ""),
        question_meta=lead, question_answer="%s %s" % (lead, a["access"]),
        question_context=" ".join(x for x in (a["story"], air, listed) if x), faq=faq)
    for extra in ("" if ref == "p86" else air, tail, "It is one of 231 trees and groups of trees we counted on the public map of that list." if ref != "off-list" else "", a["story"].split(". ")[0] + "."):
        if extra and len(places[p]["intro"].split()) < 60:
            places[p]["intro"] += " " + extra
    print(p, len(places[p]["intro"].split()), len(places[p]["question_context"].split()))

N = {}  # nl de fr es it pt ja ko
def pat(i, w, name, ja, ko):
    A = {"plane": ("De plataan van", "Die Platane von", "Le platane de", "El plátano de", "Il platano di", "O plátano de", "のプラタナス", "의 플라타너스"),
         "oak": ("De eik van", "Die Eiche von", "Le chêne de", "El roble de", "La quercia di", "O carvalho de", "のオーク", "의 참나무"),
         "turkey": ("De moseik van", "Die Zerreiche von", "Le chêne chevelu de", "El roble turco de", "Il cerro di", "O carvalho-turco de", "のトルコオーク", "의 터키참나무")}[w]
    N[i] = ["%s %s" % (A[k], name) for k in range(6)] + [ja + A[6], ko + A[7]]
for a in [("lbh_001", "plane", "Libohovë", "リボホヴァ", "리보호버"), ("prj_001", "plane", "Piraj", "ピライ", "피라이"), ("bzq_001", "plane", "Bërzeshtë", "バルゼシュタ", "버르제슈터"),
          ("lkq_001", "plane", "Leskovik", "レスコヴィク", "레스코비크"), ("pls_001", "plane", "Palasë", "パラサ", "팔라서"), ("kcn_001", "plane", "Kaçinar", "カチナル", "카치나르"),
          ("bls_001", "plane", "Ballsh", "バルシュ", "발시"), ("pgq_001", "plane", "Progonat", "プロゴナト", "프로고나트"), ("fsb_001", "plane", "Fushëbardhë", "フシャバルザ", "푸셔바르더"),
          ("nvb_001", "plane", "Nivicë-Bubar", "ニヴィツァ＝ブバル", "니비처부바르"), ("dhv_001", "plane", "Dhivër", "ジヴァル", "디버르"), ("krc_001", "plane", "Kërçisht", "カルチシュト", "커르치슈트"),
          ("snj_002", "oak", "Mbolan", "ムボラン", "음볼란"), ("pld_001", "turkey", "Peladhi", "ペラジ", "펠라디"), ("kvh_001", "turkey", "Kovashicë", "コヴァシツァ", "코바시처")]:
    pat(*a)
N.update({
"elb_001": ["De plataan van de Bezistan", "Die Platane am Bezistan", "Le platane du Bezistan", "El plátano del Bezistan", "Il platano del Bezistan", "O plátano do Bezistan", "ベジスタンのプラタナス", "베지스탄의 플라타너스"],
"gjr_001": ["De kerkeik van Gjinar", "Die Kircheneiche von Gjinar", "Le chêne de l'église de Gjinar", "El roble de la iglesia de Gjinar", "La quercia della chiesa di Gjinar", "O carvalho da igreja de Gjinar", "ジナルの教会のオーク", "지나르 교회의 참나무"],
"pdc_001": ["De cipres van de Ontslapeniskerk", "Die Zypresse der Entschlafenskirche", "Le cyprès de l'église de la Dormition", "El ciprés de la iglesia de la Dormición", "Il cipresso della chiesa della Dormizione", "O cipreste da igreja da Dormição", "生神女就寝教会のイトスギ", "성모 안식 교회의 사이프러스"],
"lqz_001": ["De vlagden van Llogara", "Die Fahnenkiefer von Llogara", "Le pin drapeau de Llogara", "El pino bandera de Llogara", "Il pino bandiera di Llogara", "O pinheiro-bandeira de Llogara", "ロガラの旗の松", "로가라의 깃발 소나무"],
"krj_001": ["De olijfboom van Skanderbeg", "Skanderbegs Olivenbaum", "L'olivier de Skanderbeg", "El olivo de Skanderbeg", "L'olivo di Scanderbeg", "A oliveira de Skanderbeg", "スカンデルベグのオリーブ", "스칸데르베우의 올리브나무"],
"krj_002": ["De Taslloi-plataan", "Die Taslloi-Platane", "Le platane de Taslloi", "El plátano de Taslloi", "Il platano di Taslloi", "O plátano de Taslloi", "タスロイのプラタナス", "타슬로이의 플라타너스"],
"zjm_001": ["De eik van Markatonaj", "Die Markatonaj-Eiche", "Le chêne de Markatonaj", "El roble de Markatonaj", "La quercia di Markatonaj", "O carvalho de Markatonaj", "マルカトナイのオーク", "마르카토나이의 참나무"],
"pjv_001": ["De iep van Tabaku", "Die Ulme von Tabaku", "L'orme de Tabaku", "El olmo de Tabaku", "L'olmo di Tabaku", "O ulmeiro de Tabaku", "タバクのニレ", "타바쿠의 느릅나무"],
"fkh_001": ["De Tusha-eik van Frankth", "Die Tusha-Eiche von Frankth", "Le chêne Tusha de Frankth", "El roble Tusha de Frankth", "La quercia Tusha di Frankth", "O carvalho Tusha de Frankth", "フランクスのトゥシャのオーク", "프랑크스의 투샤 참나무"],
"snj_001": ["De eik van de Prokopi-bron", "Die Eiche am Prokopi-Brunnen", "Le chêne de la fontaine Prokopi", "El roble de la fuente Prokopi", "La quercia della fontana Prokopi", "O carvalho da fonte Prokopi", "プロコピの泉のオーク", "프로코피 샘의 참나무"],
"vlo_001": ["De plataan van de Muradie-moskee", "Die Platane der Muradie-Moschee", "Le platane de la mosquée Muradie", "El plátano de la mezquita Muradie", "Il platano della moschea Muradie", "O plátano da mesquita Muradie", "ムラディエ・モスクのプラタナス", "무라디에 모스크의 플라타너스"],
"shk_001": ["De Hoxhë Dheut-plataan", "Die Hoxhë-Dheut-Platane", "Le platane de Hoxhë Dheut", "El plátano de Hoxhë Dheut", "Il platano di Hoxhë Dheut", "O plátano de Hoxhë Dheut", "ホジャ・ゼウトのプラタナス", "호저 데우트의 플라타너스"],
"shk_002": ["De plataan van Tophana", "Die Tophana-Platane", "Le platane de Tophana", "El plátano de Tophana", "Il platano di Tophana", "O plátano de Tophana", "トプハナのプラタナス", "토프하나의 플라타너스"],
"shk_003": ["De plataan bij de Onze-Lieve-Vrouwekerk", "Die Platane an der Liebfrauenkirche", "Le platane de l'église Notre-Dame", "El plátano de la iglesia de Nuestra Señora", "Il platano della chiesa di Nostra Signora", "O plátano da igreja de Nossa Senhora", "聖母教会のプラタナス", "성모 교회의 플라타너스"],
})
assert set(N) == {t["id"] for t in out}, set(N) ^ {t["id"] for t in out}
titles = {l: {i: n[k] for i, n in N.items()} for k, l in enumerate("nl de fr es it pt ja ko".split())}
for n, d in (("written", out), ("places", places), ("titles", titles)):
    json.dump(d, open(os.path.join(H, "albania-dec30-%s.json" % n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "trees", len(places), "places", max(len(t["how_to_recognise"]) for t in out))
