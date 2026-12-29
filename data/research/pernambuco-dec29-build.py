#!/usr/bin/env python3
"""Recife, Olinda, Ipojuca and Cabo de Santo Agostinho, register run of 2026-12-29.
Writes the four place files. Run from the repo root; safe to run again."""
import json

DP = "https://www.diariodepernambuco.com.br/vida-urbana/2026/10/11724947-plantado-por-pessoas-escravizadas-baoba-revela-raizes-do-bairro-do-fundao-no-recife.html"
DPN = "https://www.diariodepernambuco.com.br/vida-urbana/2026/10/11726537-prefeitura-do-recife-derruba-arvores-na-rua-astronauta-neil-armstrong-apos-destombamento.html"
MUK = "https://www.osbaobas.com.br/raízes"
SAN = "https://repositorio.ufpe.br/jspui/bitstream/123456789/17998/1/Disserta%c3%a7%c3%a3o%20SANTOS%2c%20Fernando%20Batista%20dos.%20PPGA-UFPE.2016..pdf"
APC = "https://journals.ufrpe.br/index.php/apca/article/download/42/40/175"
OEC = "https://www.oeco.org.br/wp-content/uploads/wp-post-to-pdf-enhanced-cache/1/24002-a-capital-dos-baobas.pdf"
FOL = "https://www.folhape.com.br/cultura/parque-nacional-da-abolicao-no-engenho-massangana-reabre-para-o/237564/"
GOV = "https://www.gov.br/pt-br/servicos/visitar-as-exposicoes-do-museu-do-homem-do-nordeste-e-engenho-massangana"
LIST = "https://web.archive.org/web/20260210015144/http://www.dados.recife.pe.gov.br/dataset/arvores-tombadas"
O = "https://oxerecife.com.br/"
IN = "https://www.inaturalist.org/observations/"
REG = {"name": "Árvores tombadas, Prefeitura do Recife", "url": LIST}
NOP = {"url": None, "license": None, "attribution": None, "status": "missing"}
BAO, FIG = "Baobab (Adansonia digitata)", "Fig (Ficus sp.)"
AIR = " A crown stands at the pin on aerial imagery."

def tree(id, name, species, loc, story, rec, src, access, prec, pin, notes, age=None, reg=None, photo=None, **kw):
    t = {"id": id, "name": name, "species": species}
    if age: t.update(age_estimate=age[0], age_min=age[1], age_max=age[2], age_basis=age[3])
    else: t.update(age_estimate="not documented", age_min=None, age_max=None)
    t.update(kw)
    t["location"] = {"address": loc[0], "latitude": loc[1], "longitude": loc[2], "neighbourhood": loc[3]}
    t.update(story=story, how_to_recognise=rec, verified_sources=src, access=access, location_precision=prec,
             pin_source=pin, verify_notes=notes, photo=photo or dict(NOP), photos=[], curation_status="flagged")
    if reg: t["official_register"] = dict(reg)
    return t

REC = [
 tree("rec_001", "The Baobab of the Jardim do Baobá", BAO, ("Jardim do Baobá, Rua Madre Loyola, Graças, Recife", -8.041405, -34.90453, "Graças"),
  "The bend in the river here is this baobab's doing. In the 1970s the Capibaribe was to be dug out against the floods, and the tree was in the way. People protested, led by a professor, and the government moved the channel around it. In the flood of 1975 the water took the mango trees beside it, but the baobab did not move. After that it stood for decades on waste ground behind a restaurant, where hardly anybody saw it.\n\nIn 2016 the city made a small park around it, with a floating pier on the river. The trunk is 17 metres round, about as much as the tree is high.",
  "You can recognise it by its enormous grey trunk, 17 metres round, on the river bank. It stands in the middle of the Jardim do Baobá, close to the floating pier.",
  [LIST, SAN, MUK, OEC, O + "jardim-do-baoba-esta-detonado/", O + "no-caminho-dos-baobas/", DP], "Free, in an open public park on the river.",
  "confirmed", "OpenStreetMap, with the GPS of a photograph taken at the tree 14 metres away (iNaturalist)",
  "City list no. 13, decree 14.288/88. Girth 17 m in both the UFPE study of 2016 and the baobab survey of 2019 to 2025, which gives 17.5 m high and about 100 years.",
  age=("about 100 years, by estimate", 90, 130, "source"), reg=REG, girth_cm=1700, height_m=17.5),
 tree("rec_002", "The Baobab of Praça da República", BAO, ("Praça da República, Santo Antônio, Recife", -8.060513, -34.877314, "Santo Antônio"),
  "The poet João Cabral de Melo Neto wrote a poem about this baobab. In parts of Africa poets were buried inside the trunk of a baobab, and he had that in mind here. The photographer Pierre Verger took its picture in 1947. When the city started a campaign for its baobabs in 1980, the governor, the mayor and the National Ballet of Senegal all came to this tree.\n\nOne account says it grew from seeds that a doctor brought from Senegal in 1872. Others think it was planted early in the last century. The trunk is about 14 metres round.",
  "You can recognise it by its huge swollen trunk, much wider than any other in the square. It stands in Praça da República, opposite the governor's palace.",
  [LIST, SAN, MUK, APC, O + "em-frente-ao-campo-das-princesas-praca-da-republica-impede-acesso-de-mortais-comuns/", DP], "Free. The square has a railing, and the gates have been found locked. You can see the tree well from the pavement.",
  "confirmed", "OpenStreetMap, with the GPS of a photograph taken at the tree on 31 October 2026 (iNaturalist)",
  "City list no. 20. Photographed alive on 31 October 2026. Girth 11 m at 1.30 m in 2004 (UFRPE), 14 m in the survey of 2019 to 2025, which gives 12 m high and about 100 years. Gates locked in 2023 (OxeRecife).",
  age=("100 to 150 years, accounts differ", 100, 154, "source"), reg=REG, girth_cm=1400, height_m=12),
 tree("rec_003", "The Barriguda of Fundão", BAO, ("Rua Coronel Urbano Ribeiro de Sena, Fundão, Recife", -8.016696, -34.886168, "Fundão"),
  "In Fundão a pharmacy, a market and a football team are all named after this baobab. People here call it the Barriguda, the one with the big belly. They say enslaved people planted it more than 200 years ago. Others in the street say it is about 100, and the city gives no age at all.\n\nThe foot of the tree was once a place to dump rubbish. Now there is a garden with a railing, and neighbours sweep in and around the trunk every other day. On Sundays there is music under it.",
  "You can recognise it by its fat trunk and its height, about 22 metres, far above the houses. It stands in the street itself, inside a railing with a small garden.",
  [LIST, DP, SAN], "Free, in a public street. The trunk is behind a low railing.",
  "confirmed", "The city's own point, on a single large crown on aerial imagery",
  "City list no. 7, decree 14.288/88. Alive in October 2026 (Diario de Pernambuco): 22 m high, more than 200 years by residents. Residents told the UFPE study of 2016 about 100 years." + AIR,
  age=("100 to more than 200 years, by local accounts", 100, 220, "source"), reg=REG, height_m=22),
 tree("rec_004", "The Baobab of Casa Forte", BAO, ("Rua Marquês de Tamandaré, Casa Forte, Recife", -8.032664, -34.924881, "Casa Forte"),
  "In 1874 a doctor put a notice in a Recife newspaper. He had given away baobab seeds from Dakar, and they were to be planted in Casa Forte. More than a hundred years later an engineer showed a historian this tree in Casa Forte. The engineer turned out to be a descendant of that same doctor, and he had never heard of the seeds. Whether this baobab grew from one of them, nobody can say.",
  "You can recognise it by its thick smooth grey trunk beside the street. It stands along Rua Marquês de Tamandaré, across from number 160.",
  [LIST, SAN, DP], "Free, along a public street.",
  "confirmed", "The city's own point, on a large street crown on aerial imagery",
  "City list no. 1, decree 14.288/88. The baobab of Casa Forte is on the city's current list as reported in October 2026. The story is told by the UFPE study of 2016, after a historian's article of 1986." + AIR, reg=REG),
 tree("rec_005", "The Baobab of Encruzilhada", BAO, ("Praça do Baobá da Encruzilhada, Encruzilhada, Recife", -8.036207, -34.892397, "Encruzilhada"),
  "This baobab started out in a dentist's garden. He had a summer house in Porto de Galinhas, brought home some fruits from a baobab there, and grew the seeds behind his house in Encruzilhada. His seedlings ended up in squares all over Recife. This one has the roundabout behind the market to itself, and the place is now called after it, Praça do Baobá. Fairs are held around the trunk.",
  "You can recognise it by its thick grey trunk in the middle of a roundabout. It stands behind the Mercado da Encruzilhada.",
  [LIST, SAN, DP, O + "brasilidades-feira-criativa-tem-mais-uma-edicao-dessa-vez-no-baoba-da-encruzilhada/"], "Free, on a public roundabout behind the market. Mind the traffic.",
  "confirmed", "OpenStreetMap, on a large crown on the roundabout on aerial imagery",
  "City list no. 37, decree 18.862/01. On the city's current list as reported in October 2026. Origin told by the UFPE study of 2016." + AIR, reg=REG),
 tree("rec_006", "The Baobab of the Law Faculty", BAO, ("Praça Adolfo Cirne, Boa Vista, Recife", -8.057983, -34.882757, "Boa Vista"),
  "This trunk is already eight metres round, and the tree was only planted in the 1980s. It came as a seedling from a dentist in the city who grew baobabs in his garden. A plaque gives its name in Yoruba, Igi Oxè. There are two more baobabs in the square, both smaller. We could not tell for certain which crown is which from above, so look for the thickest one.",
  "You can recognise it as the largest of the three baobabs in the square, about 19 metres high, with a plaque. It stands in front of the old law faculty.",
  [LIST, MUK, SAN, DP], "Free, in the square in front of the law faculty.",
  "approximate", "The city's own point; there are three baobabs in the square",
  "City list no. 43, decree 20.041/03. Survey of 2019 to 2025: 19 m high, 8 m round, planted between 1986 and 1988. The baobab of Boa Vista is on the city's list as reported in October 2026.",
  age=("about 40 years", 38, 46, "source"), reg=REG, girth_cm=800, height_m=19, location_site={"name": "Praça Adolfo Cirne", "radius_m": 50}),
 tree("rec_007", "The Baobab of the University Campus", BAO, ("Centro de Ciências Sociais Aplicadas, UFPE campus, Cidade Universitária, Recife", -8.048706, -34.950907, "Cidade Universitária"),
  "A professor came home from Guinea-Bissau in the early 1990s with baobab seeds, and this tree grew from one of them. It has company. About twenty baobabs stand on this campus, and the university has laid out a walk that takes you past them. This is the one at the entrance of the social sciences building. The pin is close, but not exactly on the trunk.",
  "You can recognise it by its smooth grey trunk, thick at the foot. It stands by the entrance of the Centro de Ciências Sociais Aplicadas.",
  [LIST, SAN, O + "ufpe-tera-trilha-ecologica-pela-maior-concentracao-de-baobas-do-brasil/", O + "circuito-dos-baobas-mobiliza-o-campus-da-ufpe-inscreva-se-para-o-passeio/", DP], "Free, on the open grounds of the university.",
  "approximate", "The city's own point, near the entrance of the building",
  "City list no. 36, decree 18.862/01. The baobab of Cidade Universitária is on the city's list as reported in October 2026. Seeds brought by a professor in the early 1990s (UFPE study of 2016). Another baobab on the campus is given as 60 years old; that is not this one.",
  age=("about 35 years", 30, 37, "source"), reg=REG, location_site={"name": "UFPE campus", "radius_m": 50}),
 tree("rec_008", "The Jackfruit of Várzea", "Jackfruit (Artocarpus heterophyllus)", ("Rua Mário Campelo, Várzea, Recife", -8.05104, -34.9596, "Várzea"),
  "Feliciana was sitting in front of her house eating a jackfruit when a neighbour rode up with the news. It was May 1888, and slavery had been abolished in Brazil. She had been enslaved herself, and was freed when she married a French engineer. She planted one of the seeds on the spot, for everyone who had lived and died in captivity. That is how Várzea tells it, and this is the tree.\n\nHer house is gone. When flats were built here, a teacher and her pupils made a ring around the tree so that it would not be cut down. In August 2022 it was cut back to the trunk and two thick limbs. The people in the flats stopped the work and asked the city to protect it. We only know the street, so the pin is not exact.",
  "You can recognise it by its thick old trunk with two heavy limbs in the shape of a V, squeezed between a wall and a block of flats. It stands along Rua Mário Campelo.",
  [O + "parem-de-derrubar-arvores-365-jaqueira-historica-degolada-movimenta-a-varzea-por-tombamento/", O + "arvores-guardam-historias-memorias-afetos-mulungu-iroko-mangueira/"], "You can see it from the street. It stands beside a block of flats, so please stay on the pavement.",
  "approximate", "Placed by the street and the flats named in the reports",
  "Cut back in August 2022, still standing by a report of April 2026. The planting in May 1888 is local memory, also told in a book of memories of Várzea. Not on the city's list we have.",
  age=("about 138 years, by local account", 138, 139, "source"), location_site={"name": "Conjunto Morada Verde", "radius_m": 50}),
 tree("rec_009", "The Mango of Rua Neil Armstrong", "Mango (Mangifera indica)", ("Rua Astronauta Neil Armstrong, Casa Amarela, Recife", -8.030003, -34.910039, "Casa Amarela"),
  "This little street, named after the first man on the moon, had ten protected trees, more for its size than any other street in Recife. A jackfruit was felled in 2014. In October 2026 a mango and a sapodilla followed, after the city had taken them off its list. This mango has been protected since 1979 and is one of those that are left. The pin is the city's own, and it can be a few metres off.",
  "You can recognise it by its broad dark green crown of long narrow leaves, the largest kind of tree in the street. It stands close to the corner of Estrada do Arraial.",
  [LIST, O + "parem-de-derrubar-arvores-546-tombadas-destombadas-esquartejadas/", DPN, DP], "Free, along a public street.",
  "approximate", "The city's own point; several protected mangoes stand close together",
  "City list no. 31, decree 11.379/79. The city's list still has seven mangoes in Casa Amarela by a report of October 2026, the month in which one mango and one sapodilla in this street were felled.", reg=REG, location_site={"name": "Rua Astronauta Neil Armstrong", "radius_m": 50}),
 tree("rec_010", "The Gameleira of Espinheiro", FIG, ("Rua Conselheiro Portela, beside the Matriz do Espinheiro, Espinheiro, Recife", -8.042669, -34.89446, "Espinheiro"),
  "A journalist once came out into this street with a revolver, ready for whoever would cut down the gameleira. It worked. The tree was left alone, and many years later it fell by itself. The gameleira you see now is a child of that one. It is not as big as its parent was, but the city protects it too.",
  "You can recognise it by its wide shady crown and the roots that show at the foot of the trunk. It stands beside the parish church of Espinheiro.",
  [LIST, O + "a-gameleira-e-sua-sombra-generosa/", DP], "Free, along a public street beside the church.",
  "approximate", "The city's own point, near a large crown on aerial imagery",
  "City list no. 19. The gameleira of Espinheiro is on the city's list as reported in October 2026. The original tree fell; this is its offspring (OxeRecife 2022).", reg=REG, location_site={"name": "Matriz do Espinheiro", "radius_m": 50}),
]
OLI = [tree("oln_001", "The Baobab of Praça do Fortim", BAO, ("Praça do Fortim do Queijo, Carmo, Olinda", -8.015903, -34.846692, "Carmo"),
  "The white flowers of this baobab open at night, and bats come for them. In April 2012 the bats were photographed while they carried the pollen from flower to flower. The fruits have travelled too. Seedlings from this tree were sent to Candomblé houses in Salvador, in Bahia, where the baobab is sacred.",
  "You can recognise it by its thick smooth grey trunk and its big hanging pods. It stands in the open square by the Fortim do Queijo, close to the sea.",
  [SAN, IN + "199350119"], "Free, in an open public square.",
  "confirmed", "GPS of a photograph taken at the tree on 1 July 2026, accurate to 3 metres (iNaturalist)",
  "Photographed alive on 1 July 2026. Probably from the seedlings of the same dentist who grew the Encruzilhada baobab in Recife (UFPE study of 2016). No age or girth found.")]
IPO = [
 tree("ipj_001", "The Baobab of Nossa Senhora do Ó", BAO, ("Praça do Baobá, Nossa Senhora do Ó, Ipojuca", -8.442828, -35.012314, "Nossa Senhora do Ó"),
  "It takes more than twenty people holding hands to get around this baobab. The trunk is 17 metres round and the tree is 16 metres high, so it is wider around than it is tall. People here say that enslaved Africans planted it. Its age is anybody's guess. A survey of the baobabs of Pernambuco says about 200 years, and guides to the beaches nearby say 400.",
  "You can recognise it by its vast grey trunk, 17 metres round, with thick branches starting low. It stands in the Praça do Baobá in the middle of Nossa Senhora do Ó.",
  [MUK, SAN, IN + "96035526"], "Free, in an open public square in the village.",
  "confirmed", "GPS of a photograph taken at the tree on 6 October 2026, accurate to 13 metres (iNaturalist)",
  "Photographed alive on 6 October 2026. Survey of 2019 to 2025: 17.1 m round, 16 m high, about 200 years; its introduction says more than 300." + AIR,
  age=("200 to 400 years, by local estimates", 200, 400, "source"), girth_cm=1710, height_m=16,
  photo={"url": "https://inaturalist-open-data.s3.amazonaws.com/photos/159499028/original.jpeg", "license": "CC BY 4.0", "attribution": "Issao Shinobe, via iNaturalist", "attribution_url": IN + "96035526", "status": "approved", "width": 1536, "height": 2048, "taken_month": 2, "taken_month_basis": "date of the iNaturalist observation"}),
 tree("ipj_002", "The Gameleira of Outeiro de Maracaípe", FIG, ("In front of the church of Nossa Senhora da Conceição do Outeiro, Maracaípe, Ipojuca", -8.524938, -35.02597, "Maracaípe"),
  "For followers of the Afro-Brazilian religions a gameleira is a sacred tree, and the sign beside this one explains why. It shares the top of a hill with a Catholic church from the 17th century. The sign also says the tree is centuries old. You walk up to it along a trail from Maracaípe.",
  "You can recognise it by its single wide crown and the sign beside it. It stands on top of the hill, in front of the old church.",
  [O + "maracaipe-trilhas-ecologia-historia/", O + "a-gameleira-e-sua-sombra-generosa/", IN + "406344928"], "Free. You go up on foot, along a trail.",
  "confirmed", "GPS of a photograph taken at the tree on 5 October 2026 (iNaturalist)",
  "Photographed alive on 5 October 2026. The sign says centuries old; no year or count found." + AIR),
]
CAB = [tree("cso_001", "The Baobab of Engenho Massangana", BAO, ("Engenho Massangana, PE-60 km 10, Cabo de Santo Agostinho", -8.356099, -35.016496, "Engenho Massangana"),
  "Joaquim Nabuco, who led the fight against slavery in Brazil, spent his childhood on this sugar estate. One story says that his family planted the baobab. A survey of the baobabs of Pernambuco makes it only 36 years old, and then it came more than a century after them. The trunk is 6.5 metres round and the tree 18 metres high, and a baobab can get there in a few decades. The estate is a museum now. Our pin is on the main house, and the tree is close to it.",
  "You can recognise it by its swollen grey trunk, 6.5 metres round, among much thinner trees. It stands on the grounds of the old estate, near the main house.",
  [MUK, FOL, GOV], "Free, on the grounds of a museum. Open Tuesday to Saturday from 9:00 to 16:30 and Sunday from 10:00 to 15:00. Check before you go.",
  "approximate", "The estate house on Wikidata; the tree stands on its grounds",
  "Survey of 2019 to 2025: 18 m high, 6.5 m round, 36 years. The museum's foundation has linked it to the Nabuco family, which would make it far older. Opening hours from the Folha de Pernambuco.",
  girth_cm=650, height_m=18, location_site={"name": "Engenho Massangana", "radius_m": 100})]

def new(slug, city, trees, oldest, **t):
    with open(f"data/cities/{slug}.json", "w") as f:
        json.dump({"city": city, "country": "Brazil", "status": "needs_curation", "intro": t["intro"], "meta_description": t["meta"], "question_meta": t["qmeta"], "question_answer": t["answer"], "question_context": t["context"], "faq": [{"q": q, "a": a} for q, a in t["faq"]], "hero_tree_id": trees[0]["id"], "oldest_tree_id": oldest, "trees": trees}, f, ensure_ascii=False, indent=2)
        f.write("\n")

new("recife", "Recife", REC, "rec_003",
 intro="In the 1970s Recife moved the channel of its river to save a baobab. The tree still stands on the bank, with a trunk 17 metres round and a small park of its own. The city protects 71 trees by decree, and 14 of them are baobabs. One grows on a roundabout behind a market, another across from the governor's palace. In Fundão the neighbours sweep around theirs every other day.",
 meta="The great baobabs of Recife and other old trees: the one that moved a river, the Barriguda of Fundão and a jackfruit planted at the end of slavery.",
 qmeta="The oldest tree in Recife may be the Barriguda, a baobab in Fundão that residents put at more than 200 years.",
 answer="The oldest tree in Recife may be the Barriguda, a baobab in Fundão. Residents say it was planted by enslaved people more than 200 years ago, but others in the street say about 100, and the city gives no age.",
 context="The baobab comes from Africa, and Recife has at least 150 of them by the city's own count. Some of the seeds have a known story. A doctor brought them from Senegal in 1872, a professor from Guinea-Bissau in the early 1990s, and a dentist in Encruzilhada raised seedlings in his garden that now stand in squares around the city. The university campus alone has about twenty. Recife has protected single trees by decree since the 1970s, and most of the trees here are on that list. Being on it does not always help. In October 2026 two trees in Casa Amarela lost their protection and were felled. The easiest baobab to visit is the one in the Jardim do Baobá, beside the river in Graças. The one in Praça da República is in the old centre. The baobab of Encruzilhada goes well with a visit to the market, which is right beside it.",
 faq=[("Where is the biggest baobab in Recife?", "In the Jardim do Baobá in Graças, a small park on the Capibaribe. Its trunk is 17 metres round."),
      ("Why are there so many baobabs in Recife?", "People kept bringing seeds from Africa. Tradition says enslaved Africans planted some of the trees, and later a doctor, a dentist and a professor grew others."),
      ("Are they free to visit?", "Yes. They stand in streets, squares and parks. Praça da República has a railing that can be locked, but you can see the baobab from the pavement.")])
new("olinda", "Olinda", OLI, "oln_001",
 intro="Bats visit the baobab of Olinda at night, when its white flowers open. The tree stands in an open square in Carmo, by the small fort called the Fortim do Queijo and close to the sea. Seedlings from its fruits went to Candomblé houses in Salvador. You can walk right up to it, and the old town on the hill begins a few streets away.",
 meta="The baobab of Olinda, in the square by the Fortim do Queijo: white flowers that open at night, and bats that come to pollinate them.",
 qmeta="The remarkable tree of Olinda is the baobab in the square by the Fortim do Queijo, in Carmo.",
 answer="The remarkable tree of Olinda is the baobab in the square by the Fortim do Queijo, in Carmo. Its age is not known.",
 context="Olinda lies just north of Recife, and its old town is a World Heritage Site. The baobab is down by the sea, in the flat part of Carmo, next to a small old fort. A baobab flower opens after dark and lasts about a night, so by day you often find the fallen white petals under the tree. The bats that come for the nectar carry pollen from one flower to the next, and here they were photographed doing it in April 2012. The fruits that follow are long hanging pods with a velvety skin. The tree probably came from a dentist in Recife who grew baobabs in his garden and gave the seedlings away. In Recife, the baobabs of Encruzilhada and the law faculty square came from him too. People in Africa eat the dry white flesh of the fruit, and they make rope from the bark. The bark grows back afterwards, which most trees cannot do.",
 faq=[("Where is the baobab of Olinda?", "In the square by the Fortim do Queijo in Carmo, close to the sea."), ("How old is it?", "Nobody has written down a year. It probably came from seedlings a dentist in Recife grew."), ("Is it free to visit?", "Yes, it stands in an open public square.")])
new("ipojuca", "Ipojuca", IPO, "ipj_001",
 intro="On the way to the beaches of Porto de Galinhas, in the village of Nossa Senhora do Ó, stands a baobab that more than twenty people can only just reach around. Its trunk measures 17 metres. Further south, on a hill above Maracaípe, an old gameleira shares the top with a 17th-century church. You can see both in one day between two swims.",
 meta="The giant baobab of Nossa Senhora do Ó, 17 metres round, and the sacred gameleira on the hill of Maracaípe, near Porto de Galinhas.",
 qmeta="The famous old tree of Ipojuca is the baobab of Nossa Senhora do Ó, put at 200 to 400 years.",
 answer="The famous old tree of Ipojuca is the baobab of Nossa Senhora do Ó. Local estimates go from 200 to 400 years, and its trunk is 17 metres round.",
 context="Ipojuca is the municipality south of Recife that holds Porto de Galinhas and its beaches. The baobab stands inland, in a square of its own in the village of Nossa Senhora do Ó, so many visitors drive past it on their way to the sea. People say that Africans who were enslaved on the sugar estates here planted it. The gameleira of Maracaípe is a different kind of tree, a wild fig. In the Afro-Brazilian religions the gameleira is sacred. It grows in front of the church of Nossa Senhora da Conceição do Outeiro, in the same yard at the top of the hill, and a trail leads up to it. The church dates from the 17th century. The wood of the gameleira is soft, and people carved it into bowls called gamelas. That is where the name comes from. Its small figs feed birds, bats and monkeys. Maracaípe is about three kilometres from Porto de Galinhas, so the hill is easy to combine with a day at the beach.",
 faq=[("Where is the big baobab near Porto de Galinhas?", "In the Praça do Baobá in Nossa Senhora do Ó, a village in the municipality of Ipojuca."), ("How old is it?", "Nobody knows. Estimates go from 200 to 400 years."), ("How do you get to the gameleira of Maracaípe?", "On foot, along a trail up the hill to the church.")])
new("cabo-de-santo-agostinho", "Cabo de Santo Agostinho", CAB, "cso_001",
 intro="Joaquim Nabuco, who fought to end slavery in Brazil, spent his childhood at Engenho Massangana. The sugar estate is a museum now, and a baobab 18 metres high grows on its grounds. Some say his family planted it, others that it is only a few decades old. The house and the tree are both free to visit from Tuesday to Sunday.",
 meta="The baobab of Engenho Massangana, on the sugar estate where the abolitionist Joaquim Nabuco spent his childhood. Free, on the grounds of a museum.",
 qmeta="The remarkable tree of Cabo de Santo Agostinho is the baobab of Engenho Massangana, 18 metres high.",
 answer="The remarkable tree of Cabo de Santo Agostinho is the baobab of Engenho Massangana, 18 metres high and 6.5 metres round. Its age is disputed.",
 context="Engenho Massangana lies along the PE-60, the road south from Recife. It was a sugar estate, worked by enslaved people. Joaquim Nabuco lived here as a boy, and he later became one of the leading voices against slavery in Brazil. The estate now belongs to a national foundation and is called the Parque Nacional da Abolição. The old house holds exhibitions, some of them about the people who were enslaved here. The baobab stands outside, on the grounds. Its trunk says little about its age, because baobabs grow fast when they are young. In Recife there is one planted in the 1980s that is already eight metres round, thicker than this one. The other old trees of this part of Pernambuco are not far. Ipojuca, the next municipality to the south, has a baobab of 17 metres round in the village of Nossa Senhora do Ó. The museum is closed on Mondays.",
 faq=[("Where is the baobab of Engenho Massangana?", "On the grounds of the old estate, along the PE-60 in Cabo de Santo Agostinho."), ("How old is it?", "One survey says 36 years. A family story would make it more than 150."), ("What does it cost?", "Nothing. The museum is free, but check the opening hours before you go.")])
print(len(REC + OLI + IPO + CAB))
