"""One-off: writes the Buenos Aires register trees and four famous trees elsewhere in Argentina (29 December 2026)."""
import json, math
LIST = "https://static.buenosaires.gob.ar/sites/default/files/2025-09/Listado%20de%20%C3%81rboles%20Hist%C3%B3ricos%20y%20Notables%20-%20GCBA.pdf"
BOOK = "https://static.buenosaires.gob.ar/sites/default/files/2025-09/2001%20-%20%C3%81rboles%20hist%C3%B3ricos%20y%20notables%20de%20la%20Ciudad%20de%20Buenos%20Aires%20%281%29.pdf"
B78 = "https://static.buenosaires.gob.ar/sites/default/files/2025-09/1978-Arboles%20historicos%20y%20notables%20de%20la%20Ciudad%20de%20Buenos%20Aires.pdf"
CEN = "https://data.buenosaires.gob.ar/dataset/arbolado-espacios-verdes"
INFO = "https://www.infobae.com/sociedad/2022/02/01/como-se-preservan-los-arboles-historicos-y-notables-de-buenos-aires-que-dieron-sombra-a-nuestros-proceres/"
AP = "https://buenosaires.gob.ar/gobierno/gestion-comunal/arbopedia/"
APH = "https://buenosaires.gob.ar/gcaba_historico/gobierno/gestion-comunal/arbopedia/"
CUYO = "https://diariodecuyo.com.ar/columnasdeopinion/Arboles-del-Libertador-20130827-0133.html"
LN = "https://www.lanacion.com.ar/revista-lugares/museo-pueyrredon-la-quinta-con-vista-al-rio-que-fue-testigo-de-amores-prohibidos-y-de-hechos-nid28022023/"
W = "https://en.wikipedia.org/wiki/"
IN = "https://www.inaturalist.org/observations/"
C = "https://commons.wikimedia.org/wiki/File:"
NOP = {"url": None, "license": None, "attribution": None, "status": "missing"}
REG = {"name": "Árboles Históricos y Notables, Gobierno de la Ciudad de Buenos Aires", "url": LIST}
CREG = {"name": "Arbolado en Espacios Verdes, Gobierno de la Ciudad de Buenos Aires", "url": CEN}
AIR = " Crown seen on aerial imagery of 20 January 2026."
FREE = "Free, in a public square."
PARK = "Free, in a public park."

def cphoto(url, fn, who, lic, w, h, month):
    return {"url": url, "license": lic, "attribution": who + ", via Wikimedia Commons", "attribution_url": C + fn, "status": "approved", "width": w, "height": h, "taken_month": month, "taken_month_basis": "date on the Commons file page"}

def tree(id, name, species, loc, story, rec, src, access, prec, pin, notes, photo=None, age=None, site=None, reg=REG, dia=None, **kw):
    t = {"id": id, "name": name, "species": species}
    if age: t.update(age_estimate=age[0], age_min=age[1], age_max=age[2], age_basis=age[3])
    else: t.update(age_estimate="not documented", age_min=None, age_max=None)
    if dia:
        kw["girth_cm"] = round(math.pi * dia)
        notes += f" Girth worked out from the trunk diameter of {dia} cm in the city census."
    t.update(kw)
    t["location"] = {"address": loc[0], "latitude": loc[1], "longitude": loc[2], "neighbourhood": loc[3]}
    t.update(story=story, how_to_recognise=rec, verified_sources=src, access=access, location_precision=prec)
    if site: t["location_site"] = {"name": site[0], "radius_m": site[1]}
    if reg: t["official_register"] = dict(reg)
    t.update(pin_source=pin, verify_notes=notes, photo=photo or dict(NOP), curation_status="flagged")
    assert len(rec) < 240, (id, len(rec))
    return t

def census(n): return f"City census of park trees, tree {n}"
MB, OM, BU = "Moreton Bay Fig (Ficus macrophylla)", "Ombu (Phytolacca dioica)", "Bunya Pine (Araucaria bidwillii)"
WA = "White Algarrobo (Neltuma alba)"

BA = [
 tree("bai_006", "The Gomero of Plaza Lavalle", MB, ("Plaza Lavalle, near Viamonte and Talcahuano, Buenos Aires", -34.600899, -58.384158, "San Nicolás"),
  "In 1978 the city measured this fig at nine metres round. By the book of 2001 it was twelve metres round and twenty metres high. It grows across from the Teatro Colón, the opera house, and its branches cover a whole corner of the square.",
  "You can recognise it by its broad mass of roots and its big leathery leaves, rusty brown underneath. It stands in the middle part of Plaza Lavalle.",
  [LIST, BOOK, B78, CEN], FREE, "confirmed", census(5724), "Book 2001: 12 m round, 20 m high; book 1978: 9 m. Listed as F. macrophylla, the census says F. rubiginosa. Photographed as F. macrophylla 11 m from the pin on 26 October 2026 (iNaturalist)." + AIR, girth_cm=1200, height_m=20),
 tree("bai_007", "The Dámara of Plaza Lavalle", "Queensland Kauri (Agathis robusta)", ("Plaza Lavalle, near Avenida Córdoba and Talcahuano, Buenos Aires", -34.599624, -58.384477, "San Nicolás"),
  "A kauri from Queensland, in Australia, grows in the middle of Buenos Aires. The species came here in the 19th century, when the city was planting foreign trees to make itself look modern. More than one stands in the square and the city does not say which one it means, so the pin is on the thickest. That one is about 25 metres high, on a trunk as straight as a column.",
  "You can recognise it by its straight round trunk and its thick oval leaves, which look nothing like the needles of a pine. It stands in the northern part of Plaza Lavalle.",
  [LIST, AP + "damara-de-plaza-lavalle", BOOK, CEN], FREE, "approximate", census(18241) + ", the thickest kauri in the square", "Book 2001: 3.50 m round, 27 m high. The city page gives the corner of Córdoba and Talcahuano. A kauri was photographed in the square in March 2026 (iNaturalist).", site=("Northern part of Plaza Lavalle", 50), height_m=25),
 tree("bai_008", "The Aguaribay of Plaza Lavalle", "Peruvian Pepper (Schinus areira)", ("Plaza Lavalle, corner of Talcahuano and Avenida Córdoba, Buenos Aires", -34.59945, -58.38515, "San Nicolás"),
  "The small red berries of this tree taste hot, and that is why people also call it the false pepper tree. Its leaves used to be picked as medicine. The city lists this one for its size and its age, with a trunk of four and a half metres round. The exact spot is not recorded, only that it is almost at the corner of Talcahuano and Avenida Córdoba, where its thin branches hang down like those of a willow.",
  "You can recognise it by its hanging branches, its narrow feathery leaves and its rough grey trunk. It stands almost at the corner of Talcahuano and Avenida Córdoba.",
  [LIST, APH + "aguaribay-de-plaza-lavalle", BOOK], FREE, "approximate", "The corner the city's page names; the tree itself is not in the census", "Book 2001: 4.50 m round, 15 m high; city page: 12 m.", site=("Corner of Talcahuano and Avenida Córdoba", 50), girth_cm=450, height_m=12),
 tree("bai_009", "The Jujuy Ceibo of Plaza Lavalle", "Jujuy Coral Tree (Erythrina falcata)", ("Plaza Lavalle, between Lavalle, Tucumán, Talcahuano and Libertad, Buenos Aires", -34.60215, -58.38475, "San Nicolás"),
  "Torcuato de Alvear planted this tree in 1878, a few years before he became the first mayor of the city. It has been leaning since the middle of the last century and nobody knows why. A prop holds it up. We do not have its exact spot, only the block of the square between Lavalle and Tucumán. It comes from the forests of the far north, and it can turn red with flowers before its new leaves are out.",
  "You can recognise it by its leaning trunk and the prop below it. It stands in the southern block of Plaza Lavalle, between Lavalle and Tucumán.",
  [LIST, BOOK, INFO], FREE, "approximate", "Centre of the block of the square that the 2001 book names", "Book 2001: planted by Torcuato de Alvear in 1878, 4 m round, 13 m high. Infobae 2022: leaning, propped, still fruiting every summer. Not found in the census.", age=("planted in 1878", 148, 148, "source"), site=("Southern block of Plaza Lavalle", 50), girth_cm=400, height_m=13),
 tree("bai_010", "The Higuerón of Parque Lezama", "Higueron (Ficus luschnathiana)", ("Parque Lezama, Defensa and Avenida Caseros, Buenos Aires", -34.626281, -58.370911, "San Telmo"),
  "This fig began as a seed that was dropped on a palm. Its roots grew down around the palm until they reached the ground, and slowly the fig closed over it. You can still see what is left of the palm in the hollows of the trunk. The fig is native to South America, and people here also call it agarrapalo, the tree grabber.",
  "You can recognise it by its many trunks grown together, with pieces of an old palm inside. It stands in Parque Lezama, on the side of Defensa.",
  [LIST, AP + "higueron-de-parque-lezama", BOOK, CEN], PARK, "confirmed", census(44987), "Book 2001: 7 m round, the palm's trunks included, 15 m high. The palm was a Phoenix reclinata." + AIR, girth_cm=700, height_m=16),
 tree("bai_011", "The Ombú of Parque Lezama", OM, ("Parque Lezama, Buenos Aires", -34.626657, -58.370229, "San Telmo"),
  "The foot of this ombú is about four metres across. An ombú swells at the base like that to store water, and its wood is so soft and wet that it is hardly wood at all. This one has grown to 21 metres, in the park where San Telmo drops down towards the old river bank.",
  "You can recognise it by its huge swollen foot, which spreads over the ground like melted wax. It stands a short way from the old fig with the palm inside.",
  [CEN, W + "Phytolacca_dioica"], PARK, "confirmed", census(25589), "Census: 21 m high, 400 cm across at the base. Photographed 10 m from the pin in March 2025 (iNaturalist)." + AIR, reg=CREG, height_m=21),
 tree("bai_012", "The Gomero of Barrancas de Belgrano", MB, ("Barrancas de Belgrano, by Echeverría and Virrey Vértiz, Buenos Aires", -34.559338, -58.45096, "Belgrano"),
  "This fig had a trunk of 4.80 metres round in the city's book of 1978. In the book of 2001 it was seven metres, and it has kept growing. It stands on the slope of the Barrancas, the old high bank of the river, and it is now about 22 metres high.",
  "You can recognise it by its wide dark dome of leaves and the roots that stand up around the trunk. It stands in the part of the Barrancas between Echeverría and Juramento.",
  [LIST, BOOK, B78, CEN], PARK, "confirmed", census(5194), "Book 1978: 4.80 m; book 2001: 7 m round, 16 m high; census: 22 m. Photographed in August 2026 (iNaturalist)." + AIR, girth_cm=700, height_m=22),
 tree("bai_013", "The Bunya Pine of Barrancas de Belgrano", BU, ("Barrancas de Belgrano, Buenos Aires", -34.560686, -58.447716, "Belgrano"),
  "A bunya pine drops cones as big as a football, and one can weigh several kilos. The seeds inside are good to eat, and in Queensland, where the tree comes from, Aboriginal peoples held great gatherings when the cones were ripe. This one is about 40 metres high. The city lists four araucarias in the Barrancas.",
  "You can recognise it by its dark dome on top of a long straight trunk, and by its stiff leaves with sharp points. It stands in the Barrancas, above the other trees.",
  [LIST, CEN, W + "Araucaria_bidwillii"], PARK + " Do not stand under it when it has cones.", "confirmed", census(17300), "Census: 40 m high." + AIR, dia=123, height_m=40),
 tree("bai_014", "The False Camphor of Barrancas de Belgrano", "Nepal Camphor Tree (Cinnamomum glanduliferum)", ("Barrancas de Belgrano, by Sucre and Echeverría, Buenos Aires", -34.560117, -58.449645, "Belgrano"),
  "This tree comes from the Himalayas and southern China. The city calls it the false camphor, because the true camphor tree is a close relative and the two are easy to mix up. Even the city's own census wrote it down as the wrong one. It is not very tall, but the trunk was six and a half metres round when it was measured near the ground.",
  "You can recognise it by its short, very broad trunk and its glossy evergreen leaves that smell of camphor when they are crushed. It stands between Sucre and Echeverría.",
  [LIST, BOOK, CEN], PARK, "confirmed", census(17502), "Book 2001: 6.50 m round at 60 cm from the ground, 10 m high; census: 14 m, as C. camphora." + AIR, girth_cm=650, height_m=14),
 tree("bai_015", "The Pine of San Lorenzo in Belgrano", "Stone Pine (Pinus pinea)", ("Barrancas de Belgrano, Buenos Aires", -34.560345, -58.448579, "Belgrano"),
  "General San Martín signed the news of his first victory in Argentina under the parent of this pine. That was in 1813, after the battle of San Lorenzo, in the garden of a convent near Rosario. The old pine has died since. This is one of its offspring, and the city lists it as a historic tree of its own.",
  "You can recognise it by its flat umbrella crown and its bark in large reddish plates. It stands on the slope of the Barrancas de Belgrano.",
  [LIST, BOOK, CUYO, CEN], PARK, "confirmed", census(5271), "Book 2001: 2.10 m round, 15 m high; census: 10 m." + AIR, girth_cm=210, height_m=15),
 tree("bai_016", "The Gomero of Plaza Dante", MB, ("Plaza Dante, Avenida Pueyrredón and Avenida Figueroa Alcorta, Buenos Aires", -34.584727, -58.391277, "Recoleta"),
  "Two great figs stood in Plaza Dante when the city wrote its book in 2001, each ten to twelve metres round. From the air only one of the two crowns can be found now. The one that is left is about 25 metres high.",
  "You can recognise it by its ridges of roots and its huge round crown. It stands in the green of Plaza Dante, between the wide avenues.",
  [LIST, BOOK, CEN], FREE, "confirmed", census(14934), "Book 2001: two trees, 10 to 12 m round, 25 to 30 m high. The second (census 27681) is not on the aerial imagery of 20 January 2026; the first is.", height_m=25, girth_cm=1000),
 tree("bai_017", "The Gomeros of Plaza San Martín de Tours", MB, ("Plaza San Martín de Tours, Avenida Alvear and Posadas, Buenos Aires", -34.586868, -58.3899, "Recoleta"),
  "Children climb on the roots of these figs, and people sit down between them as if they were chairs. The city lists six in this small square, some more than 30 metres high. They stand so close that from above their crowns look like one tree.",
  "You can recognise them by the high folds of root around each trunk, taller than a child. They stand together in the square, a short walk from the great fig by the Recoleta Cemetery.",
  [LIST, CEN, C + "Bonaero_2014-07-27_29.jpg"], FREE, "confirmed", census(20324) + "; the photograph's own GPS falls 14 m away", "City list: six trees, F. macrophylla and F. microcarpa. Census: up to 34 m high. Photographed in March 2026 (iNaturalist)." + AIR,
  photo=cphoto("https://upload.wikimedia.org/wikipedia/commons/d/d9/Bonaero_2014-07-27_29.jpg", "Bonaero_2014-07-27_29.jpg", "RG72", "CC BY-SA 4.0", 3264, 2448, 7), height_m=34),
 tree("bai_018", "The Figs by the National Library", MB, ("Plaza Evita, Avenida del Libertador and Agüero, Buenos Aires", -34.584256, -58.397225, "Recoleta"),
  "Four fig trunks grow only a few metres apart here and share one crown, 22 metres high. The National Library stands beside them, on the ground where the presidential residence was. Eva Perón died in that house in 1952, and the square is named after her.",
  "You can recognise them by the single wide dome of leaves on several thick trunks. They stand in Plaza Evita, right beside the concrete tower of the National Library.",
  [CEN, W + "National_Library_of_the_Argentine_Republic", IN + "333965130"], FREE, "confirmed", census("12287, with 50812, 24568 and 37503 beside it"), "Census: 22 m high, up to 420 cm across at the base, noted as F. elastica; the photograph of 6 January 2026 shows F. macrophylla." + AIR, reg=CREG,
  photo={"url": "https://inaturalist-open-data.s3.amazonaws.com/photos/606375920/original.jpg", "license": "CC BY 4.0", "attribution": "Cody Hinchliff, via iNaturalist", "attribution_url": IN + "333965130", "status": "approved", "width": 2048, "height": 1536, "taken_month": 1, "taken_month_basis": "date of the iNaturalist observation"}, height_m=22),
 tree("bai_019", "The Magnolia of Plaza Evita", "Southern Magnolia (Magnolia grandiflora)", ("Plaza Evita, Avenida del Libertador and Austria, Buenos Aires", -34.583791, -58.397547, "Recoleta"),
  "The foot of this magnolia is about two metres across, which is huge for a tree of its kind. It is twelve metres high and flowers in summer, with white flowers as big as a plate that smell of lemon.",
  "You can recognise it by its glossy dark leaves with a brown felt underneath and its very broad foot. It stands in Plaza Evita, below the National Library.",
  [CEN, W + "Magnolia_grandiflora"], FREE, "confirmed", census(12284), "Census: 12 m high, 210 cm across." + AIR, reg=CREG, height_m=12, best_time={"months": [11, 12, 1], "kind": "flowers", "label": "White flowers in early summer"}),
 tree("bai_020", "The Ombú de la Salamanca", OM, ("Jardín de los Maestros, Paraguay and Rodríguez Peña, Buenos Aires", -34.598479, -58.391381, "Recoleta"),
  "In the folk tales of Argentina a salamanca is a cave where the devil teaches magic. This low ombú carries that name on the city's list. It grows beside the Palacio Pizzurno, the ministry of education, in a square called the Teachers' Garden. In 1978 the city measured its foot at more than nine metres round.",
  "You can recognise it by its low crown on a foot far wider than you would expect. It stands in the small square in front of the Palacio Pizzurno.",
  [LIST, B78, CEN], FREE, "confirmed", census(46213), "Book 1978: 9.25 m round; book 2001: 3 m round, 6 m high, probably another way of measuring; census: 400 cm across, 8 m high. No source found for how it got the name." + AIR, height_m=8),
 tree("bai_021", "The Olive of Plaza Vicente López", "Olive (Olea europaea)", ("Plaza Vicente López, Arenales and Montevideo, Buenos Aires", -34.593991, -58.389668, "Recoleta"),
  "This olive is hollow, leans over and rests on props, and it is still alive. Nobody remembers when it was planted. The city has kept it on its list since 1978. The trunk is about four metres round, which is a lot for an olive.",
  "You can recognise it by its hollow leaning trunk, the props below it and its narrow grey-green leaves. It stands in Plaza Vicente López.",
  [LIST, APH + "olivo-de-plaza-vicente-lopez", BOOK, CEN], FREE, "confirmed", census(36920), "Book 2001: 4 m round. City page: about 7 m high, deep hollows, several supports. Photographed on 29 August 2026 (iNaturalist)." + AIR, girth_cm=400, height_m=7),
 tree("bai_022", "The Ombú of Parque Rivadavia", OM, ("Parque Rivadavia, Avenida Rivadavia, Buenos Aires", -34.617595, -58.434096, "Caballito"),
  "Stamp collectors have met in this park for generations, and for a long time they did it under an ombú. That tree was cut down in 2018. This is another one, and it is a giant too, with a foot almost five metres across.",
  "You can recognise it by its swollen foot, wide enough to sit on, and its low spreading branches. It stands in Parque Rivadavia, in Caballito.",
  [CEN, AP + "ombu-de-los-coleccionistas", "https://www.a24.com/actualidad/adios-al-historico-ombu-del-parque-rivadavia-04172018_r169fof3f"], "Free, in a public park with a fence around it. Come during the day.", "confirmed", census(11917), "Census: 13 m high, 480 cm across at the base. The Collectors' ombú was felled in April 2018 (A24) and is not this tree." + AIR, reg=CREG, height_m=13),
 tree("bai_023", "The Tree of Artigas", "Yellow Poinciana (Peltophorum dubium)", ("Plaza 25 de Agosto, Heredia and Giribone, Buenos Aires", -34.580491, -58.462031, "Villa Ortúzar"),
  "José Artigas, the national hero of Uruguay, spent the last thirty years of his life in exile in Paraguay. He planted a tree there, and this is one of its offspring. The Uruguayans of Buenos Aires gave it to the city. The square is called after 25 August, the day of Uruguay's independence.",
  "You can recognise it by its fine feathery leaves and its tall trunk, and in summer by its upright yellow flowers. It stands in Plaza 25 de Agosto.",
  [LIST, BOOK, CEN, W + "Jos%C3%A9_Gervasio_Artigas"], FREE, "confirmed", census(33020), "Book 2001: 4.50 m round, 25 m high; census: 18 m." + AIR, girth_cm=450, height_m=18, best_time={"months": [12, 1, 2], "kind": "flowers", "label": "Yellow flowers in summer"}),
 tree("bai_024", "The Algarrobo of Plaza Pueyrredón", WA, ("Plaza Pueyrredón, Avenida Rivadavia, Flores, Buenos Aires", -34.628593, -58.46339, "Flores"),
  "This tree was planted in 1966, when Argentina had been independent for 150 years. It is a child of the algarrobo in San Isidro where San Martín and Pueyrredón are said to have talked over the war for independence. Its parent is still alive, on the grounds of the Pueyrredón museum.",
  "You can recognise it by its trunk, which forks low, and its thin feathery leaves. It stands in Plaza Pueyrredón, which people here call Plaza Flores.",
  [LIST, BOOK, INFO, CUYO, CEN], FREE, "confirmed", census(34784), "Infobae 2022: planted in 1966. Book 2001: forks at 0.60 m, 9 m high; census: 15 m. The city list writes Prosopis chilensis, the book and the census P. alba, now Neltuma alba." + AIR, age=("planted in 1966", 60, 60, "source"), height_m=15),
 tree("bai_025", "The Dismemberer's Ombú", OM, ("Plazoleta Coronel Toribio Tedín, Carlos Pellegrini and Posadas, Buenos Aires", -34.590858, -58.381659, "Retiro"),
  "On the city's official list this tree is called the Ombú del Descuartizador, the ombú of the man who cuts people into pieces. The list does not explain why. It is a huge old ombú on a small square beside the Avenida 9 de Julio, with a foot almost five metres across.",
  "You can recognise it by its enormous swollen foot in the middle of a small square. It stands between Carlos Pellegrini and the Avenida 9 de Julio, near Posadas.",
  [LIST, CEN], FREE, "confirmed", census(19443), "Census: 14 m high, 490 cm across at the base. No source found for the name." + AIR, height_m=14),
 tree("bai_026", "The Ahuehuetes of Lago Regatas", "Montezuma Cypress (Taxodium mucronatum)", ("Lago de Regatas, Parque Tres de Febrero, Buenos Aires", -34.557967, -58.433774, "Palermo"),
  "Along the lake in Palermo grows the national tree of Mexico. It is the same species as the famous giant of Tule. The city lists 25 cypresses around the water, some from Mexico and some from the swamps of the United States. The thickest are more than two metres across and up to 31 metres high.",
  "You can recognise them by their soft feathery needles and their trunks that widen towards the ground. They stand along the edge of the Lago de Regatas.",
  [LIST, CEN], PARK, "confirmed", census("23601, with 11257 and 14866 close by"), "City list: 25 trees, Taxodium distichum and T. mucronatum. Census: 223 cm across, 31 m high. Photographed in December 2024 (iNaturalist)." + AIR, dia=223, height_m=31),
 tree("bai_027", "The Ginkgo of Plaza Sicilia", "Ginkgo (Ginkgo biloba)", ("Plaza Sicilia, Parque Tres de Febrero, Buenos Aires", -34.573417, -58.412864, "Palermo"),
  "In Argentina a ginkgo is called the tree of the forty shields, after an old story that a French collector paid forty gold coins for his first ones. This one is about 30 metres high and four and a half metres round. Every May it turns yellow all at once.",
  "You can recognise it by its fan-shaped leaves and its tall straight trunk. It stands in Plaza Sicilia, among the trees of the Palermo woods.",
  [BOOK, CEN, W + "Ginkgo_biloba"], PARK, "confirmed", census(7082), "Book 2001: 4.50 m round, 29 m high; census: 31 m. Photographed on 11 December 2026 (iNaturalist)." + AIR, girth_cm=450, height_m=31, best_time={"months": [5, 6], "kind": "autumn colour", "label": "Yellow leaves in late autumn"}),
 tree("bai_028", "The Plane of Plaza Quiroga", "London Plane (Platanus x acerifolia)", ("Plaza Brigadier General Juan Facundo Quiroga, near Avenida Sarmiento, Buenos Aires", -34.571031, -58.413261, "Palermo"),
  "Planes line street after street in Buenos Aires, but there they are cut back and squeezed in between the houses. This one had room. It is 28 metres high and nearly seven metres round, on open grass in the woods of Palermo.",
  "You can recognise it by its bark, which comes off in pale patches, and its very thick trunk. It stands on the grass of Plaza Quiroga.",
  [CEN], PARK, "confirmed", census(19136), "Census: 218 cm across, 28 m high." + AIR, reg=CREG, dia=218, height_m=28),
 tree("bai_029", "The Palo Borracho of Plaza Sicilia", "Silk Floss Tree (Ceiba speciosa)", ("Plaza Sicilia, Parque Tres de Febrero, Buenos Aires", -34.575094, -58.41388, "Palermo"),
  "Palo borracho means drunken stick. The trunk swells in the middle like a bottle and is covered in fat thorns, and it holds water for the dry months. In late summer the crown fills with pink flowers. This one is about 21 metres high.",
  "You can recognise it by its bottle-shaped trunk with thick thorns and its large pink flowers. It stands in Plaza Sicilia, in the woods of Palermo.",
  [CEN, W + "Ceiba_speciosa"], PARK, "confirmed", census(6949), "Census: 170 cm across, 21 m high." + AIR, reg=CREG, dia=170, height_m=21, best_time={"months": [2, 3, 4], "kind": "flowers", "label": "Pink flowers in late summer"}),
 tree("bai_030", "The Yuchán of Plaza Quiroga", "Floss Silk Tree (Ceiba chodatii)", ("Plaza Brigadier General Juan Facundo Quiroga, Buenos Aires", -34.570759, -58.413685, "Palermo"),
  "This is the cream-flowered cousin of the pink palo borracho, and it comes from the dry Chaco in the north. There the Wichí tell that all the water and the fish in the world were once inside a yuchán. The belly of this one is more than four metres across in the city's census.",
  "You can recognise it by its round belly and its cream to yellow flowers. It stands in Plaza Quiroga, close to the big plane.",
  [CEN, W + "Ceiba_chodatii"], PARK, "confirmed", census(20016), "Census: 420 cm across, 20 m high. The crown lies just west of the pin on the aerial imagery of 20 January 2026.", reg=CREG, height_m=20),
 tree("bai_031", "The Fig of El Rosedal", MB, ("El Rosedal, Avenida Infanta Isabel and Avenida Iraola, Buenos Aires", -34.571469, -58.417042, "Palermo"),
  "People come to El Rosedal for its thousands of roses, and then there is this fig. It is 25 metres high and about four metres across at the foot.",
  "You can recognise it by its wide dark crown and the roots that stand up like walls around the trunk. It stands at the rose garden in Palermo.",
  [CEN], "Free. The rose garden is closed at night, so come during the day.", "confirmed", census(34368), "Census: 413 cm across, 25 m high. Photographed on 30 October 2026 (iNaturalist)." + AIR, reg=CREG, height_m=25),
 tree("bai_032", "The Ombú of the Planetarium", OM, ("Plaza Benjamin Gould, Avenida Sarmiento, Buenos Aires", -34.568742, -58.411594, "Palermo"),
  "The planetarium of Buenos Aires looks like a spaceship that has just landed, and this ombú stands in its garden. Its foot is almost five metres across. A second one, nearly as big, grows about fifty metres to the south.",
  "You can recognise it by its broad lumpy foot and its round crown. It stands in the open grass around the planetarium.",
  [CEN], PARK, "confirmed", census(41086), "Census: 487 cm across at the base, 16 m high; the second is census 41085, 406 cm." + AIR, reg=CREG, height_m=16),
 tree("bai_033", "The Eucalyptus of Plaza de la Asunción", "Eucalyptus (Eucalyptus sp.)", ("Plaza de la Asunción, Avenida Gaona and Gavilán, Buenos Aires", -34.616194, -58.465908, "Villa General Mitre"),
  "This eucalyptus is about nine and a half metres round. It stands in a small neighbourhood square on Avenida Gaona and rises 34 metres above it, far over the houses around.",
  "You can recognise it by its giant smooth trunk and its narrow hanging leaves. It stands in Plaza de la Asunción and is the tallest thing in the square.",
  [CEN], FREE, "confirmed", census(16169), "Census: 305 cm across, 34 m high, no species given." + AIR, reg=CREG, dia=305, height_m=34),
 tree("bai_034", "The Eucalypts of Paseo de las Artes", "River Red Gum (Eucalyptus camaldulensis)", ("Paseo de las Artes Latinoamericanas, Avenida Salvador María del Carril, Buenos Aires", -34.602527, -58.51718, "Villa Devoto"),
  "Eight old eucalypts line a strip of green along the avenue in Villa Devoto. When the city measured them for its book of 2001, the thickest was five and a half metres round. The tallest is now put at 42 metres.",
  "You can recognise them by their pale peeling bark and their height, well above the street trees. They stand in a row along Avenida Salvador María del Carril.",
  [LIST, BOOK, CEN], "Free, along a public avenue.", "confirmed", census(42328), "Book 2001: seven trees, 1.50 to 5.50 m round, 20 to 35 m high; current list: eight; census: 42 m, 192 cm across." + AIR, height_m=42),
 tree("bai_035", "The Ombú of Plaza Roma", OM, ("Plaza Roma, Avenida Leandro N. Alem, Buenos Aires", -34.601453, -58.369644, "San Nicolás"),
  "At lunchtime people from the offices sit down around this ombú. It grows on top of a small green mound, with glass towers behind it. The tree belongs to the open plains, where riders used to look for its shade.",
  "You can recognise it by the grassy mound it stands on and its round dark crown. It stands in Plaza Roma, among the office towers.",
  [CEN, C + "Plaza_Roma,_Buenos_Aires,_omb%C3%BA.jpg"], FREE, "confirmed", census(31699), "Census: 12 m high. In full leaf on the photograph of 13 January 2026.", reg=CREG,
  photo=cphoto("https://upload.wikimedia.org/wikipedia/commons/a/a0/Plaza_Roma%2C_Buenos_Aires%2C_omb%C3%BA.jpg", "Plaza_Roma,_Buenos_Aires,_omb%C3%BA.jpg", "Roberto Fiadone", "CC BY 4.0", 2927, 1646, 1), height_m=12),
 tree("bai_036", "The Palos Borrachos of Plaza San Martín", "Silk Floss Tree (Ceiba speciosa)", ("Plaza San Martín, Avenida Santa Fe, Buenos Aires", -34.594414, -58.374657, "Retiro"),
  "Forty-one bottle trees stand in Plaza San Martín, many of them in a double row. Carlos Thays, the French gardener who shaped the parks of Buenos Aires, planned it that way. Around March they all turn pink together.",
  "You can recognise them by their swollen thorny trunks and, in late summer, their pink flowers. They stand in Plaza San Martín, on the hill above Retiro station.",
  [LIST, BOOK, CEN], FREE, "confirmed", census(6373) + ", one of the group", "City list: 41 trees. Census: this one is 146 cm across, 14 m high." + AIR, height_m=14, best_time={"months": [2, 3, 4], "kind": "flowers", "label": "Pink flowers in late summer"}),
 tree("bai_037", "The Palms of Plaza de Mayo", "Canary Island Date Palm (Phoenix canariensis)", ("Plaza de Mayo, Buenos Aires", -34.60822, -58.37237, "Monserrat"),
  "Look for burn marks on the trunks. Two of these eight palms were set on fire during the protests of December 2001, when the country's economy collapsed, and the black has never quite gone. The gardener Carlos Thays planted them here around 1900, in front of the pink presidential palace. They are now up to 26 metres high.",
  "You can recognise them by their thick straight trunks and round heads of long leaves. They stand in Plaza de Mayo, in front of the Casa Rosada.",
  [LIST, APH + "palmeras-de-plaza-de-mayo", BOOK, CEN], FREE, "confirmed", "City census of park trees, one of the palms of the square", "City page: planted by Thays in the works of 1900 to 1904; the 2001 book says 1894.", age=("planted around 1900", 122, 132, "source"), height_m=26),
 tree("bai_038", "The Oak of Guernica", "Pedunculate Oak (Quercus robur)", ("Plazoleta 11 de Junio de 1580, Avenida Leandro N. Alem, Buenos Aires", -34.60696, -58.37014, "San Nicolás"),
  "The Basques of Buenos Aires planted this oak in 1919. It descends from the tree of Guernica, under which the lords of Biscay had to swear that they would respect the old freedoms of the Basques. It was moved when the new road along the harbour was built. We know the small square it stands on, beside the Casa Rosada, but not the exact spot in it, so the pin is an estimate. Go by its lobed leaves, which few other trees here have.",
  "You can recognise it by its lobed leaves and, in autumn, its acorns. It stands in the small square on the north side of the Casa Rosada.",
  [LIST, BOOK, "https://lanacion.com.ar/editoriales/arboles-historicos-y-notables-nid18112023"], FREE, "approximate", "The crown on aerial imagery of 20 January 2026, about 15 m from census tree 31610", "Book 2001: 1.50 m round, 9.50 m high; census: 12 m. La Nación 2023: planted in 1919, moved for the Paseo del Bajo.", age=("planted in 1919", 107, 107, "source"), site=("Plazoleta 11 de Junio de 1580", 40), height_m=12),
 tree("bai_039", "The Elms of Parque Avellaneda", "English Elm (Ulmus procera)", ("Parque Avellaneda, Avenida Directorio and Avenida Lacarra, Buenos Aires", -34.643387, -58.479459, "Parque Avellaneda"),
  "Elm disease has killed most of the big elms of Europe. In this park there are still 89 on the city's list, planted together, and a small train runs past them. The pin is on the thickest, which is 35 metres high and more than five and a half metres round.",
  "You can recognise them by their deeply furrowed bark and their small rough leaves with an uneven base. They stand in long groups across Parque Avellaneda.",
  [LIST, BOOK, CEN], PARK, "confirmed", census(41676) + ", the thickest of the group", "Book 2001: 120 trees, 3.80 m round on average, 25 m high; current list: 89. Census: 180 cm across, 35 m high." + AIR, dia=180, height_m=35),
 tree("bai_040", "The Timbó of Parque General Paz", "Pacara Earpod Tree (Enterolobium contortisiliquum)", ("Parque General Paz, Avenida General Paz, Buenos Aires", -34.567436, -58.50733, "Saavedra"),
  "The city lists this timbó as a tree of the park without giving the exact spot, so the pin comes from its count of the trees, which is some years old. It is 19 metres high and about five metres round. The pods of a timbó are black and curled, just like a human ear. People used to wash clothes with them, because they foam in water.",
  "You can recognise it by its fine feathery leaves and its black pods in the shape of an ear. It stands in Parque General Paz, by the edge of the city.",
  [LIST, CEN, W + "Enterolobium_contortisiliquum"], PARK, "approximate", census(14615), "Census: 162 cm across, 19 m high. The crown could not be told apart from its neighbours on aerial imagery.", dia=162, height_m=19, site=("Parque General Paz", 50)),
 tree("bai_041", "The Algarrobo of San Martín and Pueyrredón", WA, ("Museo Pueyrredón, Rivera Indarte 48, Acassuso, San Isidro", -34.470234, -58.503302, "San Isidro"),
  "San Martín and Pueyrredón are said to have sat under this tree while they planned to take an army across the Andes. The house belonged to Pueyrredón, who led the country at the time, and it is a museum now. A plaque has told the story at the foot of the tree since 1915. We do not know its exact place in the garden, so the pin is on the house. Victoria Ocampo wrote a book in which the algarrobo itself does the talking.",
  "You can recognise it by the plaque at its foot, its rough old trunk and its thin feathery leaves. It stands in the garden of the museum, above the river.",
  [LN, CUYO], "In the garden of a public museum. Check the opening hours before you go.", "approximate", "Wikidata, the museum itself; the tree stands in its garden", "Diario de Cuyo 2013: declared a historic tree in 1946, municipal natural monument by decree 2366 of 2011, in perfect health, put at more than 330 years. La Nación 2023: more than 200 years. The meeting is told as tradition.", reg=None, age=("more than 200 years", 200, 350, "source"), site=("Garden of the Museo Pueyrredón", 50)),
]

MER = [tree("mlo_001", "The Algarrobo Abuelo", WA, ("Piedra Blanca Abajo, Villa de Merlo, San Luis", -32.319853, -65.045366, "Piedra Blanca"),
  "Some of the branches of this tree have become so heavy that they lie on the ground. There are five of them, each as thick as a tree. People put its age at anything from 800 to 1,200 years. The poet Antonio Esteban Agüero was born in this village in 1917, and the tree was one of his great loves. In 1953 he published a whole book of poems about trees.",
  "You can recognise it by its huge limbs, some of them resting on the grass, inside a low ring of stone. It stands in its own small park in Piedra Blanca Abajo.",
  ["https://www.interpatagonia.com/merlo/piedra-blanca-algarrobo-abuelo-villa-de-merlo.html", IN + "201461645", C + "Algarrobo_Abuelo_por_D2000.JPG"], "You pay a small entrance fee. There is a craft market beside it. Check the opening hours before you go.",
  "confirmed", "GPS of a photograph taken at the tree on 5 March 2024, accurate to 4 metres", "Photographed alive on 20 August 2023 and 5 March 2024 (iNaturalist). The age is an estimate that differs by source.",
  photo=cphoto("https://upload.wikimedia.org/wikipedia/commons/7/76/Algarrobo_Abuelo_por_D2000.JPG", "Algarrobo_Abuelo_por_D2000.JPG", "Diegazo2000", "CC BY-SA 4.0", 4288, 3216, 1), age=("800 to 1,200 years, by local estimates", 800, 1200, "source"), reg=None)]
ISC = [tree("isc_001", "The Algarrobo of Ischilín", WA, ("Main square, Ischilín, Córdoba", -30.580213, -64.364633, "Village square"),
  "The Camino Real, the royal road from Buenos Aires to Upper Peru, ran through this village. The troops of the generals Lamadrid and Paz are said to have rested under this tree on their way north. It still stands in the square, opposite a church from 1706. The tree itself is a national historic monument, and people say it is more than 400 years old.",
  "You can recognise it by its dark twisted trunk and its broad open crown. It stands alone on the grass of the village square, in front of the old church.",
  ["https://www.cadena3.com/noticia/turismo/la-historia-del-arbol-que-tiene-mas-de-400-anos-y-se-puede-visitar-en-cordoba_356639", IN + "202638877"], "Free, in the open village square. The last part of the way is a dirt road.",
  "confirmed", "GPS of a photograph taken at the tree on 12 March 2024, accurate to 3 metres", "In leaf on 12 March 2024 (iNaturalist). Cadena 3, 2023: more than 400 years; other accounts say 700.", age=("more than 400 years, by local account", 400, 700, "source"), reg=None)]
PUR = [tree("pmm_001", "The Algarrobo of Purmamarca", WA, ("Beside the church of Santa Rosa de Lima, Purmamarca, Jujuy", -23.747053, -65.499405, "Beside the church"),
  "On the official plan of Purmamarca this tree has its own mark, Algarrobo Histórico. It grows beside the white church of Santa Rosa de Lima, where the date 1648 is carved in the wood above the door. People say the tree is about 700 years old, which would make it far older than the village the Spanish laid out here.",
  "You can recognise it by its thick twisted trunk behind a low fence, and its wide feathery crown. It stands next to the white church on the square.",
  ["https://www.interpatagonia.com/purmamarca/purmamarca-a-pie-plaza-cabildo-y-pueblo-historico.html", "https://www.interpatagonia.com/purmamarca/iglesia-santa-rosa-de-lima-de-purmamarca.html", IN + "249342163"], "Free, beside the church in the middle of the village.",
  "confirmed", "GPS of a photograph taken at the tree on 5 October 2024, with a second one 13 metres away", "In full leaf on 5 October 2024 (iNaturalist). Ages of 620 and 700 years are repeated by travel guides, no count found.", age=("about 700 years, by local account", 400, 700, "source"), reg=None)]
ALE = [tree("alj_001", "The Alerce Abuelo", "Patagonian Cypress (Fitzroya cupressoides)", ("Alerzal Milenario, Lake Menéndez, Los Alerces National Park, Chubut", -42.6111, -71.891, "Lake Menéndez"),
  "This tree adds only about a millimetre a year, and it has been doing that for some 2,600 years. It is 57 metres high. The Mapuche call the species lahuán, and this one is known as the grandfather. You can only get there by boat over Lake Menéndez, and before you may walk the path from the landing you go through a disinfection, to keep plant diseases out. We have no exact measurement of the spot, so the pin marks the end of the path. There are other old alerces along the way, and a glacier in view from the boat.",
  "You can recognise it by its huge red-brown trunk, nearly three metres across, with deep ridges. It stands behind a wooden fence with a sign, near the end of the path.",
  ["https://www.argentina.gob.ar/node/154134", "https://www.canal26.com/planeta/2026/02/07/el-imponente-arbol-argentino-que-tiene-60-metros-de-altura-y-mas-de-2600-anos-donde-se-encuentra-y-como-visitarlo/", "https://www.rionegro.com.ar/?p=3909510", IN + "105406300"], "By boat trip only, from Puerto Chucao to Puerto Sagrario, and then a path of about 2.5 kilometres. The whole trip takes about five hours. Book before you go. The national park charges an entrance fee.",
  "approximate", "Estimated from the places where walkers photographed the forest near the end of the path; none of them is certain to be at the tree itself", "The park: about 2,620 years and 60 m; Río Negro: 57 m high, 2.8 m across; Canal 26 (February 2026): 2.6 m across.", age=("about 2,600 years", 2500, 2650, "source"), site=("Alerzal Milenario", 50), reg={"name": "Parque Nacional Los Alerces, Administración de Parques Nacionales", "url": "https://www.argentina.gob.ar/node/154134"}, height_m=57)]

def save(slug, d):
    with open(f"data/cities/{slug}.json", "w") as f: json.dump(d, f, ensure_ascii=False, indent=2); f.write("\n")

def new(slug, city, trees, **t):
    save(slug, {"city": city, "country": "Argentina", "status": "needs_curation", "intro": t["intro"], "meta_description": t["meta"], "question_meta": t["qmeta"], "question_answer": t["answer"], "question_context": t["context"], "faq": [{"q": q, "a": a} for q, a in t["faq"]], "hero_tree_id": trees[0]["id"], "oldest_tree_id": trees[0]["id"], "trees": trees})

d = json.load(open("data/cities/buenos-aires.json"))
mine = {t["id"] for t in BA}
d["trees"] = [t for t in d["trees"] if t["id"] not in mine] + BA
e = next(t for t in d["trees"] if t["id"] == "bai_004")
e["species"] = "Sterculia (Sterculia monosperma)"
e["location"].update(latitude=-34.599793, longitude=-58.384723)
e.update(location_precision="confirmed", girth_cm=430, pin_source="City census of park trees; the tree was photographed 12 m from the pin in 2015 and on 23 November 2025 (iNaturalist)",
  verify_notes="The old pin was 255 m off. The city's current list calls it S. monosperma, as do the iNaturalist sightings; the 2001 book wrote S. coccinea. Book 2001: 4.30 m round at 50 cm from the ground, 8 m high." + AIR)
e["verified_sources"] = list(dict.fromkeys(e["verified_sources"] + [LIST, BOOK, CEN]))
e["story"] = e["story"].replace("It is a scarlet sterculia from the tropics of Southeast Asia", "It is a sterculia from the warm south of Asia")
f = next(t for t in d["trees"] if t["id"] == "bai_005")
f["verified_sources"] = [LIST if "2024-04/Listado" in u else u for u in f["verified_sources"]]
if "2024-04/Listado" in (f.get("official_register") or {}).get("url", ""): f["official_register"]["url"] = LIST
d.update(
 intro="The figs come first in Buenos Aires. The one by the gate of the Recoleta Cemetery is the oldest tree the city knows of, and a few minutes away six more stand so close together that they look like one. Then there are the ombúes with their swollen feet, the bottle trees that turn a whole square pink in March, and an olive in Plaza Vicente López that is hollow and still alive. In Parque Lezama a fig has swallowed a palm.",
 meta_description="Old and remarkable trees in Buenos Aires: the great figs of Recoleta, the ombúes, pink bottle trees and a fig that swallowed a palm.",
 question_answer="The Gomero de la Recoleta is the oldest tree the city of Buenos Aires knows of, a wide fig a few metres from the gate of the Recoleta Cemetery, put at roughly 250 to 300 years. One account has the Recoleto friars planting it around 1718. Another credits Martín José de Altolaguirre, who grew exotic plants here around 1781. One of its branches reaches thirty metres from the trunk, and since 2014 a statue of Atlas made from car parts has stood under it.",
 question_context="Buenos Aires has kept a list of its historic and notable trees since 1965. The current one counts 639 trees in 65 entries, and the books of 1978, 1980 and 2001 give their measurements and their stories. Most of the trees on this page are on that list. The others come from the city's count of the trees in its parks, which also gives the places. For a few trees the city only names the square, and there the page says so. Plaza Lavalle is a good place to start, with six of these trees in three blocks in front of the Teatro Colón. From the Recoleta Cemetery you can walk past the great fig, the figs of San Martín de Tours, Plaza Dante and the National Library in well under an hour. The woods of Palermo hold another group, from the ginkgo and the bottle trees to the cypresses along the Lago de Regatas. Some trees are here for what they come from. There is a child of the pine of San Lorenzo, one of the oak of Guernica and one of a tree that Artigas planted in Paraguay.",
 faq=[{"q": "What is the oldest tree in Buenos Aires?", "a": "The Gomero de la Recoleta, a wide fig by the gate of the Recoleta Cemetery, put at roughly 250 to 300 years by the city. There are two stories about who planted it."},
      {"q": "Where can I see several old trees in one walk?", "a": "In Plaza Lavalle, in front of the Teatro Colón, or from the Recoleta Cemetery to the National Library. The woods of Palermo and the Barrancas de Belgrano are good for a longer walk."},
      {"q": "Are they free to visit?", "a": "Almost all of them are, in public squares and parks. The Protomedicato magnolias grow in a school garden and you see them from the street. The algarrobo of San Isidro stands in the garden of a museum."},
      {"q": "When do the bottle trees flower?", "a": "From about February to April. The palos borrachos of Plaza San Martín turn pink together, and the yuchán flowers cream to yellow."}])
save("buenos-aires", d)

new("merlo", "Merlo", MER,
 intro="North of the centre of Merlo, in Piedra Blanca, stands an algarrobo with limbs so heavy that some of them lie on the ground. It is called the grandfather, and it is thought to be at least 800 years old. The poet Antonio Esteban Agüero was born close by and wrote about it. You can walk around it in a few minutes, and the craft market next to it is worth a look too.",
 meta="The Algarrobo Abuelo of Merlo, San Luis: a white algarrobo thought to be at least 800 years old, with branches that rest on the ground.",
 qmeta="The oldest tree in Merlo is the Algarrobo Abuelo in Piedra Blanca, put at 800 to 1,200 years.",
 answer="The oldest tree in Merlo is the Algarrobo Abuelo, a white algarrobo in Piedra Blanca Abajo. Local estimates go from 800 to 1,200 years.",
 context="Piedra Blanca was the first settlement here, from before the town itself. It lies north of the centre, against the border with Córdoba, at the foot of the Comechingones hills. The local bus marked Piedra Blanca passes the tree. The algarrobo has its own small park with a craft market. Its sweet pods were ground into flour and made into bread and drinks for centuries. The reserve El Viejo Molino is close by, with old shade trees, a shallow stream and the foundations of the first flour mill of Merlo. You can get in for free, and families come there to paddle. The house of the poet Agüero is now a museum, four blocks from the main square. The old school in Piedra Blanca is a museum too, called Lolma, which means algarrobo wood in the language of the people who lived here first. It keeps the fossil shell of a glyptodont, a giant relative of the armadillo.",
 faq=[("How old is the Algarrobo Abuelo?", "Estimates go from 800 to 1,200 years. No count of its rings has been found."), ("Do you pay to see it?", "Yes, a small entrance fee. There is a craft market beside the tree."), ("How do you get there?", "Go north from the centre of Merlo by car, or take the local bus marked Piedra Blanca.")])
new("ischilin", "Ischilín", ISC,
 intro="Ischilín is a small village of adobe houses in the north of Córdoba, on the old royal road to Peru. In the middle of its square stands an algarrobo that is a national historic monument. Soldiers of the generals Lamadrid and Paz are said to have rested below it on their way north. The church beside it is from 1706, and there is hardly any traffic.",
 meta="The historic algarrobo of Ischilín, Córdoba, a tree of more than 400 years in the village square on the old royal road to Peru.",
 qmeta="The old tree of Ischilín is the algarrobo in the village square, said to be more than 400 years old.",
 answer="The old tree of Ischilín is the algarrobo in the village square, said to be more than 400 years old. It is a national historic monument.",
 context="The village lies about 130 kilometres from the city of Córdoba, and the last part of the road is not paved. Around the square are the church of Nuestra Señora del Rosario, from 1706, an old tavern and houses of adobe, some of them open to visitors. The Camino Real between Buenos Aires and Upper Peru passed here. That is how the troops of Lamadrid and Paz came to rest under the tree, or so the story goes. The village also says it was here, in February 1835, that people heard of the ambush waiting for Facundo Quiroga at Barranca Yaco, where he was killed. Eight kilometres away, in Loza Corral, is the house of the painter Fernando Fader. It is now a museum with his own things in it, and it makes a good second stop. From Córdoba you take Ruta 9 north, then Ruta 60, and turn off at Avellaneda. Fill up with petrol before you leave the main road.",
 faq=[("Where is the algarrobo of Ischilín?", "In the middle of the village square, in front of the old church."), ("How old is it?", "It is said to be more than 400 years old. Some accounts go up to 700."), ("Is it free to visit?", "Yes, the square is always open.")])
new("purmamarca", "Purmamarca", PUR,
 intro="Purmamarca lies below the Hill of Seven Colours, at 2,275 metres. Most people come for the hill. Beside the white church on the square grows an old algarrobo that has its own mark on the plan of the village, and people say it is about 700 years old. You walk past it on the way to the craft market, so take a moment to stop at the fence.",
 meta="The historic algarrobo of Purmamarca, Jujuy, beside the white church of Santa Rosa de Lima and below the Hill of Seven Colours.",
 qmeta="The old tree of Purmamarca is the algarrobo beside the church, said to be about 700 years old.",
 answer="The old tree of Purmamarca is the Algarrobo Histórico, beside the church of Santa Rosa de Lima. It is said to be about 700 years old.",
 context="The village is a national historic place. The Spanish laid it out in the 16th century, probably where an older settlement already stood, and the church and the square set the pattern for the streets. The church has the date 1648 above its door, and the building of today is from about 1778. There is a craft market on the square every day. Come early or late in the day, when it is quieter and the low sun brings out the colours of the hill. The town hall on the square, with its arches, is one of the few old public buildings of its kind in the valley. Very little rain falls here, about 300 millimetres a year and nearly all of it in summer. For centuries the water for the houses and gardens came from springs at the foot of the hills, through small channels. In a place this dry an old tree with a wide crown is worth a lot. The feast of Santa Rosa is on 30 August.",
 faq=[("Where is the old algarrobo of Purmamarca?", "Right beside the church of Santa Rosa de Lima, on the village square."), ("How old is it?", "People say about 700 years, but no count has been found."), ("Is it free to visit?", "Yes, it stands in the middle of the village.")])
new("los-alerces-national-park", "Los Alerces National Park", ALE,
 intro="At the far end of Lake Menéndez, where only a boat can take you, stands a forest of alerces. One of them is called the grandfather and is about 2,600 years old. The boat passes a glacier on the way, and from the landing you walk through wet green forest, past a lake and rapids. It takes most of a day, and you need to book.",
 meta="The Alerce Abuelo in Los Alerces National Park, Chubut: a Patagonian cypress of about 2,600 years that you reach by boat over Lake Menéndez.",
 qmeta="The famous old tree of Los Alerces National Park is the Alerce Abuelo, about 2,600 years old.",
 answer="The famous old tree of Los Alerces National Park is the Alerce Abuelo, a Patagonian cypress of about 2,600 years and 57 metres high.",
 context="The park lies in the Andes of Chubut, near Esquel, and was made in 1937 to protect these trees. Since 2017 it has been a World Heritage Site. People used to split the wood of the alerce into roof shingles, and many of the old ones were cut for that. To visit the grandfather you first cross the Arrayanes river on a hanging footbridge and walk to Puerto Chucao. The boat goes from there to Puerto Sagrario. The path leads past Lago Cisne and through wet forest with ferns and coihues. Only about 12,000 of the 250,000 visitors a year make this trip. The rest of the old forest is closed to everybody, and some of the trees in it are thought to be older still. If you do not have the time for the boat, the path to Puerto Chucao has an alerce of its own, the Lahuán Solitario. It stands on the near side of the lake, and you can walk there. In summer the park is open from 9:00 to 20:00, and in winter until 17:00.",
 faq=[("How do you get to the Alerce Abuelo?", "By boat from Puerto Chucao to Puerto Sagrario, and then on foot along a path of about 2.5 kilometres. The trip takes about five hours."), ("How old is it?", "About 2,600 years, according to the national park."), ("Can you go on your own?", "No, you need the boat trip. Book it before you go.")])
print(len(d["trees"]))
