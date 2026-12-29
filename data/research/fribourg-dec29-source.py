"""Source for the 2026-12-29 Fribourg pick. Run from the repo root:
python3 data/research/fribourg-dec29-source.py  writes fribourg-dec29-{trees,titles}.json
Facts: the canton's fact sheets (one PDF per tree); place, crown and paths: swisstopo, aerial of 2023."""
import json, math
REG = "https://maps.fr.ch/ags/rest/services/OpenData/Arbres_spectaculaires/MapServer/0"
F = "https://maps.fr.ch/SFN/SFF_Arbres_spectaculaires/FICHES_FR/%s_FICHE_FR.pdf"
SP = {"qr": "Pedunculate Oak (Quercus robur)", "qp": "Sessile Oak (Quercus petraea)", "sy": "Sycamore (Acer pseudoplatanus)",
      "sp": "Norway Spruce (Picea abies)", "fi": "Silver Fir (Abies alba)", "as": "European Ash (Fraxinus excelsior)",
      "be": "European Beech (Fagus sylvatica)", "ye": "European Yew (Taxus baccata)", "li": "Large-leaved Lime (Tilia platyphyllos)",
      "pl": "London Plane (Platanus x acerifolia)", "ho": "Horse Chestnut (Aesculus hippocastanum)", "pi": "Scots Pine (Pinus sylvestris)",
      "ce": "Swiss Pine (Pinus cembra)", "ew": "European White Elm (Ulmus laevis)", "we": "Wych Elm (Ulmus glabra)"}
# id, slug, sheet, objectid, species, lat, lon, (shift E,N m), diameter cm, height m, precision, name, address, neighbourhood, story, recognise, access, note, age(tuple)
T = []
def t(*a, age=None, src=()): T.append((a, age, src))

t("mub_001", "murten", "les_trolls", 26, "pl", 46.93824420, 7.13763714, (0, 0), 177, 30, "confirmed", "The Trolls of Löwenberg",
  "Schloss Löwenberg, 3280 Murten, Switzerland", "Löwenberg",
  "Three enormous plane trees stand around a picnic place near Schloss Löwenberg, and together they roof it over. The canton of Fribourg calls them the Trolls. The one it measured is about 5.5 metres round and 30 metres high. A large lime stands with them. Planes are city trees here, so three of this size out in the country are a rare sight.",
  "You can recognise them by the flaking, patchy bark and by standing as three around the picnic place, their crowns grown into one roof. The big lime beside them has furrowed bark.",
  "Free. Beside a picnic place, a few steps from the lanes at Schloss Löwenberg and about 350 metres in a straight line from Muntelier-Löwenberg station.",
  "Three planes, one destination with one place to stand; girth is of the one the canton measured.")

t("uef_001", "ueberstorf", "pummel", 14, "ye", 46.86368153, 7.32492887, (0, 3), 150, 14, "confirmed", "Pummel, the Yew of Umbertsried",
  "Umbertsried, 3182 Ueberstorf, Switzerland", "Umbertsried",
  "For centuries people cut yews down, for bows and because the needles poison livestock. This one was left alone. The canton of Fribourg puts it at more than 500 years. It stands alone where field tracks meet, on a rise above the hamlet of Umbertsried, with a bench under its crown and a view to the Jura. The director of Fribourg's botanical garden thinks people planted it and says villagers still tend it with care.",
  "You can recognise it by its place: a dark, round evergreen standing alone at a fork of field tracks, with a bench under it. It is a male tree, so it carries no red berries.",
  "Free. Beside a farm track, about 100 metres from the road through Umbertsried.",
  "Second source: column by the director of the university botanical garden, Freiburger Nachrichten 2020-11-12: 'a few hundred years', male, probably planted. A second big yew stands at Geretsried in the same municipality (lead).",
  age=("more than 500 years, by the canton's estimate; a botanist says several hundred", 300, 550), src=("https://www.unifr.ch/jardin-botanique/de/assets/public/files/media/FN%20Kolumne%20Eibe.pdf",))

t("cou_001", "courtepin", "obelix", 1, "qr", 46.87453376, 7.11902701, (-26, -4), 200, 30, "approximate", "Obélix, the Oak of Wallenried",
  "Pré du Château, 1784 Wallenried, Switzerland", "Wallenried",
  "Obélix is about 6.3 metres round and one of the thickest trees the canton of Fribourg has listed. The oak stands in the big meadow behind the château of Wallenried, leaning against the hill, with other oaks, maples, ashes and chestnuts around it. It is 30 metres high and its bark is deeply cracked.",
  "You can recognise it by the trunk, about two metres across, the thickest in the meadow. It stands on the upper side of the Pré du Château, near the edge of the ploughed field.",
  "Seen from the path through the Pré du Château, about 75 metres away. The meadow around the tree is farmland, so stay on the path when the grass is high.",
  "The register point lies in the open 26 m east of the nearest crown; the pin is moved to that crown, present on the aerials of 2017 and 2023, and stays approximate. An older sheet calls it a sessile oak, the 2020 one and the register say Quercus robur.")

t("cou_002", "courtepin", "saint_maurice", 49, "ho", 46.85686896, 7.16101587, (0, 0), 135, 32, "confirmed", "The Horse Chestnut of Saint-Maurice",
  "Church of Saint-Maurice, 1783 Barberêche, Courtepin, Switzerland", "Barberêche",
  "One admirer of this horse chestnut told the canton of Fribourg it had to date from the sixteenth century. The foresters doubted it, so the admirer went and investigated, and came back with a smaller number. It is over 150 years old. It is 32 metres high, stands between the presbytery and the cemetery of the church of Barberêche, and is about 4.2 metres round.",
  "You can recognise it by its place between the old presbytery and the churchyard wall. It is the broad crown closest to the church, and in May it carries upright white flower candles.",
  "Free. Beside the church and its cemetery, reached by the village lane.",
  "The proposer's name is on the sheet and is not copied. May flowering is the species' normal habit.", age=("over 150 years", 150, None))

t("tvx_001", "treyvaux", "le_protecteur", 5, "we", 46.71625213, 7.13298156, (36, -92), 190, 28, "approximate", "Le Protecteur, the Elm of Mont d'Amont",
  "Chemin du Mont, 1733 Treyvaux, Switzerland", "Le Mont d'Amont",
  "Dutch elm disease took most of the big elms in the canton of Fribourg in the 1980s. This wych elm came through. It is about six metres round and 28 metres high, and it stands so close to the farmhouse of Mont d'Amont, above Treyvaux, that the canton named it Le Protecteur, the protector.",
  "You can recognise it from the road: the tallest crown beside the farmhouse of Mont d'Amont, on the side where the drive comes in, with a trunk that divides into several heavy, twisting limbs.",
  "Seen from the Chemin du Mont, the public lane about 90 metres below the farm. The tree stands in a private farmyard, so please do not walk up the drive.",
  "Pin on the viewing place on the Chemin du Mont, not on the trunk. The trunk stands at 46.716252, 7.132982 against the farmhouse; full crown on the 2023 aerial.")

t("lvr_001", "la-verrerie", "le_vainqueur", 3, "qr", 46.58777797, 6.90850151, (0, 2), 136, 16, "confirmed", "Le Vainqueur, the Oak on the Rock",
  "Au Biochu, 1624 Progens, La Verrerie, Switzerland", "Valley of the Mionna",
  "There were once two oaks here, grown up side by side. One fell, and its stump still lies next to the one that is left, which the canton of Fribourg named Le Vainqueur, the winner. It holds on to a boulder that its twisting roots have almost swallowed. The oak is about 4.3 metres round and stands beside a barn in the little valley of the Mionna.",
  "You can recognise it by the rock under it, wrapped in roots, and by the old stump lying alongside. It stands about 20 metres from the barn at Au Biochu.",
  "Free. The marked footpath through the valley passes about 20 metres away, in pasture that may hold cattle.",
  "Stump and rock: sheet of 2020.")

t("lvr_002", "la-verrerie", "le_bigarre", 56, "qr", 46.58642733, 6.90822773, (-9, 3), 130, 28, "confirmed", "Le Bigarré, the Leaning Oak",
  "Above Au Biochu, 1624 Progens, La Verrerie, Switzerland", "Valley of the Mionna",
  "This oak leans like the tower of Pisa, and a big wild cherry and a thick ivy have grown up with it. In autumn the leaves of all three mix, which gave it the name Le Bigarré, the many-coloured one. The canton of Fribourg describes it as a hundred-year-old tree and a whole ecosystem. It is about 4.1 metres round, and Le Vainqueur, the oak on the rock, stands 150 metres down the slope.",
  "You can recognise it by the lean and by the company it keeps: a wild cherry and a heavy ivy growing right against the trunk. It is the larger of the two crowns close together on the open slope.",
  "Free. In open pasture about 50 metres from the marked footpath through the valley of the Mionna.",
  "'Chêne centenaire' on the sheet of 2020.", age=("a hundred years or more", 100, None))

t("siv_001", "siviriez", "le_petit_hydre", 55, "be", 46.62794149, 6.89464396, (0, -13), 150, 25, "approximate", "Le Petit Hydre, the Many-Headed Beech",
  "Bois de Six Ecus, 1678 Siviriez, Switzerland", "Edge of the Bois de Lieffrens",
  "Two beeches near each other show what light does to a tree. This one had room on one side and grew into a tangle of big mossy limbs reaching out of the wood, about 4.7 metres round. Deeper in the forest stands Le Régulier, hemmed in by conifers, which went straight up without a kink. The canton of Fribourg lists both and named this one the little hydra.",
  "You can recognise it by the many thick, mossy limbs that start low and reach out over the meadow. It stands at the edge of the forest, where the tracks meet at the boundary of two municipalities.",
  "Free. At the edge of the forest, a few steps from the marked footpath.",
  "Le Régulier: 120 cm in diameter, 25 m, 46.631624, 6.897232, some 450 m away.")

t("ruz_001", "rue", "l_alchimiste", 54, "ho", 46.62544138, 6.82921304, (1, 2), 90, 17, "confirmed", "L'Alchimiste, the Witch's Tree",
  "Fin des Fourches, 1675 Rue, Switzerland", "Above Rue",
  "People in Rue call this the witch's tree. The story goes that a woman was burned as a witch on this knoll, where the horse chestnut now stands on its own above the fields. The canton of Fribourg writes the tale down as a tale and named the tree L'Alchimiste, for the way it turns from one colour to the next through the year. It is 17 metres high.",
  "You can recognise it from far off, the only tree on the rounded knoll east of the village.",
  "Seen from the village side, some 100 metres off. The knoll lies between ploughed fields and no path is marked to the tree, so keep off the crops.",
  "No source beyond the sheet for the burning; told as a story only.")

t("csd_001", "chatel-saint-denis", "le_vacancier", 59, "sp", 46.51287583, 6.94774023, (0, 0), 130, 23, "approximate", "Le Vacancier, the Spruce of the Lac des Joncs",
  "Lac des Joncs, 1619 Les Paccots, Switzerland", "Les Paccots",
  "Holidaymakers were coming to the Lac des Joncs before the Second World War, and this old spruce on the shore has seen them all come and go. The canton of Fribourg named it Le Vacancier, the holidaymaker who stayed on. It is about 4.1 metres round and 23 metres high, thick for its height, at 1,230 metres above sea level.",
  "You can recognise it by the thickness: about four metres round, with heavy limbs, among the conifers on the east shore of the lake.",
  "Free. On the path around the lake, near the inn and its car park.",
  "The register point falls on the waterline beside three conifer crowns, so which one it is cannot be told from the air.")

t("csd_002", "chatel-saint-denis", "le_drole_d_oiseau", 60, "be", 46.53326713, 6.97943829, (0, 5), None, 10, "confirmed", "Le Drôle d'Oiseau, Half Beech, Half Rowan",
  "Chemin de Teysachaux, La Pudze, 1619 Les Paccots, Switzerland", "La Pudze",
  "Half of this tree is a beech and the other half is a rowan. The two have grown into each other so far that they make one crown, ten metres high and shaped like a bonsai. A beech alone in a pasture at 1,217 metres is odd enough by itself. The canton of Fribourg calls it Le Drôle d'Oiseau, the odd bird.",
  "You can recognise it by the two kinds of leaves in one crown, plain oval beech leaves and feathered rowan leaves. It stands alone in the bend of the road above the chalet of La Pudze.",
  "Free. In open pasture about 15 metres from the road, which is also a marked footpath.",
  "The sheet gives no diameter.")

t("sem_001", "semsales", "l_epicea_de_la_treme", 45, "sp", 46.56134248, 6.98381615, (0, 0), 113, 48, "approximate", "The Spruce of the Trême",
  "Joux Noire, valley of the Trême, 1623 Semsales, Switzerland", "Valley of the Trême",
  "At 48 metres this spruce may be the tallest tree in the canton of Fribourg. That is how the canton's foresters put it, and they hope it will one day beat the tallest spruce known in Switzerland, 53.6 metres, in the Emmental. It is about 200 years old and stands at the back of the valley of the Trême. Its crown is unusually narrow, a column rather than a cone.",
  "You can recognise it by the crown, a narrow column where the spruces around it are cones, and by the height. It stands on the uphill side of the forest road.",
  "Free. In the forest, about 25 metres from the forest road along the Trême. A long walk in from the villages.",
  "48 m and 'peut-être l'arbre le plus haut du canton' on the sheet, updated 2019. La Perche's sheet (47 m) claims the record among native trees in the inventory; the two disagree and only this tree gets the claim.", age=("about 200 years", 180, 220))

t("gye_001", "gruyeres", "la_perche", 12, "fi", 46.57554682, 7.06788921, (0, 0), 89, 47, "approximate", "La Perche, the Fir of Chésalles",
  "Bois de Chésalles, 1663 Pringy, Gruyères, Switzerland", "Pringy",
  "La Perche means the pole. This silver fir goes up 47 metres, straight as a mast, without a branch until the crown. It is only about 2.8 metres round. The canton of Fribourg puts it at about 150 years. It stands in the wood of Chésalles below Gruyères, just off an old track once used to drag out timber.",
  "You can recognise it by the bare, straight trunk with no branches until high up. It stands on the left of the old timber track, about 200 metres in.",
  "Free. In the forest. From the cross in the middle of the wood take the level path, go straight on where it climbs to the left, and follow the old timber track for about 200 metres. The track is not on the map.",
  "Directions are the canton's own, from the sheet (updated 2019).", age=("about 150 years, by the canton's estimate", 150, 170))

t("mlo_001", "morlon", "la_pepite_des_laviaux", 58, "ew", 46.62582407, 7.09373589, (0, 0), 80, 22, "approximate", "La Pépite, the White Elm of Les Laviaux",
  "Les Laviaux, 1638 Morlon, Switzerland", "Les Laviaux, Lac de la Gruyère",
  "You could probably count the known white elms around the Lac de la Gruyère on one hand. This is one of them. The species is among the rarest trees in Switzerland and in danger of disappearing, which is why the canton of Fribourg calls this one La Pépite, the gold nugget. It is 22 metres high and stands by the lakeside path at Les Laviaux.",
  "You can recognise it by the leaves, clearly lopsided at the base and soft underneath. It stands in the row of trees right beside the path, next to the vegetable garden.",
  "Free. Right beside the marked footpath along the lake, near the Buvette Les Laviaux.",
  "Chosen for the rarity, not the size. The register point falls in a closed row of crowns.")

t("bxc_001", "broc", "le_gardien", 22, "li", 46.59265298, 7.10132091, (0, 0), 180, 29, "confirmed", "Le Gardien, the Lime of Les Marches",
  "Chapelle Notre-Dame des Marches, 1636 Broc, Switzerland", "Les Marches",
  "Everyone who comes to the pilgrimage chapel of Les Marches passes this lime. The canton of Fribourg says it was almost certainly planted when the chapel was built, in 1705. It is about 5.7 metres round and 29 metres high, and spreads over the square between the chapel and the inn. On the wooded slope beyond Broc, larches planted among the spruces in the 1940s form a Swiss cross, which shows best when they turn yellow in autumn.",
  "You can recognise it by its place, a single huge crown over the square between the chapel, the inn and the car park.",
  "Free. On the open square in front of the chapel of Notre-Dame des Marches.",
  "The cross: this sheet says just after the Second World War, the sheet of Le Patriote says during it; the story says the 1940s.", age=("about 320 years, if planted with the chapel in 1705", 310, 325), src=("https://www.fr.ch/culture-et-tourisme/tradifri/pelerinage-a-notre-dame-des-marches",))

t("cvm_001", "chatel-sur-montsalvens", "le_perche", 38, "pi", 46.62321183, 7.12345616, (0, 0), 60, 8, "approximate", "Le Perché, the Pine on the Ridge",
  "Sur les Sauts, 1653 Châtel-sur-Montsalvens, Switzerland", "Sur les Sauts",
  "Lightning split this Scots pine down the trunk and it kept growing. It is only eight metres high and balances on the edge of the cliff at Sur les Sauts, 1,231 metres up, looking down on the Lac de la Gruyère. The canton of Fribourg calls it Le Perché, the one on its perch. An Italian maple, uncommon in this canton, has settled near it.",
  "You can recognise it by the long lightning scar down the trunk. It stands right on the crest beside the path, with the lake far below.",
  "Free. The marked footpath along the ridge passes a few metres away. The far side of the crest is a cliff, so mind children and wet ground.",
  "Érable à feuilles d'obier is Acer opalus, Italian maple. Aerial: dark ridge, crown not separable.")

BI = "Bas-Intyamon"
t("bif_001", "bas-intyamon", "le_jardinier", 53, "sy", 46.54326126, 7.05172323, (1, -16), 220, 28, "confirmed", "Le Jardinier, the Sycamore of La Chia",
  "La Chia, Bas-Intyamon, Switzerland", "La Chia",
  "On an aerial photograph from 1943 this sycamore already looks bigger than every tree around it. It is about 6.9 metres round now and 28 metres high, and stands alone in the pasture of La Chia. So many kinds of plants grow on its broad base that the canton of Fribourg named it Le Jardinier, the gardener.",
  "You can recognise it by the size, a trunk more than two metres across, and by the small plants growing all over its base. It stands alone between the road and the farm track.",
  "Free. In open mountain pasture close to the Bois des Combes road. There may be cattle.",
  "The register point lies 16 m north of the only crown there; the pin is on that crown.")
t("bif_002", "bas-intyamon", "la_corne_blanche", 46, "sy", 46.54078077, 7.04977248, (1, -3), 175, 24, "confirmed", "La Corne Blanche, the White Horn",
  "La Moille, Bas-Intyamon, Switzerland", "La Moille",
  "Two of its main limbs curve up like the horns of a rhinoceros, and when the sun is on the bark it looks almost white. That is how this sycamore came to be called La Corne Blanche. It is about 5.5 metres round and stands at 1,286 metres. In May small white spring flowers carpet the ground around its flared foot. Le Jardinier, the biggest sycamore on the canton's list, stands across the stream.",
  "You can recognise it by the two limbs that curve up like horns and by the pale bark between the moss. It stands alone in the pasture below the track.",
  "Free. In open mountain pasture about 30 metres from the farm track, some 100 metres from a marked footpath. There may be cattle.",
  "Perce-neige on the sheet; at that height in May the species is not certain, so the story says small white spring flowers. 'Biggest on the list' = largest diameter among the list's sycamores, 220 cm.")
t("bif_003", "bas-intyamon", "l_ange_gardien", 23, "sy", 46.56862973, 7.14829668, (0, -4), 155, 12, "confirmed", "L'Ange Gardien of Le Vaju",
  "Le Vaju, valley of the Motélon, Bas-Intyamon, Switzerland", "Valley of the Motélon",
  "This sycamore is about 4.9 metres round and only 12 metres high, a huge trunk under a small, wild crown. It stands on the pasture of Le Vaju at 1,358 metres and looks as if it is keeping watch, so the canton of Fribourg called it L'Ange Gardien, the guardian angel. From its foot you see the head of the Motélon valley and the ridge between the Dent de Brenleire and the Vanil de la Monse.",
  "You can recognise it by the proportions, a very thick trunk under a low, ragged crown. It stands alone just above the hairpin in the track.",
  "Free. In open mountain pasture about 15 metres from the marked footpath up the valley side. A mountain walk, and there may be cattle.",
  "The crown is thinner on the 2023 aerial than in 2017, but in leaf.")

t("haf_001", "haut-intyamon", "heimdall", 44, "sy", 46.53294815, 7.02757854, (7, 1), 195, 25, "confirmed", "Heimdall, the Sycamore of Plan Maro",
  "Plan Maro, Haut-Intyamon, Switzerland", "Plan Maro",
  "A spruce is growing in the middle of this sycamore's crown. The tree is about 6.1 metres round, covered in moss, and stands alone in the pasture of Plan Maro at 1,150 metres. The canton of Fribourg named it after Heimdall, the watchman of Norse myth who guards the way between the gods and people.",
  "You can recognise it by the small spruce growing out of the middle of the crown and by the moss on its very wide trunk.",
  "Free. In open mountain pasture, about 100 metres above the marked footpath, with no path to the tree itself. There may be cattle.",
  "Spruce in the crown: sheet updated 2020.")
t("haf_002", "haut-intyamon", "le_garde_genisse", 39, "sy", 46.49814056, 7.02424813, (-1, -11), 170, 28, "confirmed", "Le Garde-Génisse, the Heifer Keeper",
  "Route des Prés, Les Prés d'Albeuve, 1669 Haut-Intyamon, Switzerland", "Les Prés d'Albeuve",
  "The fence wire runs straight through the trunk of this sycamore, which has swallowed it over the years. The tree stands beside a chalet at the corner of two cow pastures below the Dent de Lys, with one limb held out as if to push the cows back. The canton of Fribourg calls it the heifer keeper. It is about 5.3 metres round, and its roots have grown over the rock beside it.",
  "You can recognise it by the fence wire that goes into the trunk and comes out the other side. It stands right against the chalet, with its roots over a rock.",
  "Free to see from the Route des Prés, about 30 metres away. It stands beside a chalet in fenced pasture.",
  "Register point 11 m off the crown centre; pin on the crown.")
t("haf_003", "haut-intyamon", "le_kraken_d_allieres", 40, "sp", 46.47415661, 7.00940621, (0, 3), 150, 27, "confirmed", "The Kraken of Allières",
  "Parc aux Boeufs, Allières, Haut-Intyamon, Switzerland", "Allières",
  "The limbs of this spruce are so thick and so many that they wrap the trunk from all sides, like the arms of a sea monster. The canton of Fribourg calls it the Kraken. It is about 4.7 metres round and stands alone on a steep pasture above the railway halt of Allières. A small hawthorn grows at its foot.",
  "You can recognise it by the huge limbs that leave the trunk low down and curl upwards around it, and by the small hawthorn at its foot.",
  "Free. In open mountain pasture about 30 metres from the lane, which is also a marked footpath. Allières station is about 500 metres off in a straight line and lower down. There may be cattle.",
  "")
t("haf_004", "haut-intyamon", "les_gues_de_montelon_1", 41, "sy", 46.47515911, 7.00808314, (-4, 0), 180, 22, "confirmed", "The Sycamore of the Parc aux Boeufs",
  "Parc aux Boeufs, Allières, Haut-Intyamon, Switzerland", "Allières",
  "This mossy sycamore and an ash higher up the same road are listed by the canton of Fribourg as a pair of watchmen. Their roots are so heavy that the canton says they look frozen on guard for ever. The sycamore is about 5.7 metres round. It stands behind an old barn at 1,180 metres, on the slope of the Vanil des Artses, and the Kraken spruce is 150 metres below it.",
  "You can recognise it by the thick, exposed roots and the moss. It stands against the upper side of the barn at the Parc aux Boeufs.",
  "Free. In open mountain pasture beside a barn, about 40 metres from the lane. There may be cattle.",
  "The barn roof was partly open on the 2023 aerial. The sheet's name says Motélon, the place is Allières.")
t("haf_005", "haut-intyamon", "les_gues_de_montelon_2", 42, "as", 46.47497533, 7.00471220, (4, -4), 170, 29, "confirmed", "The Ash of Orgevau",
  "Orgevau, Allières, Haut-Intyamon, Switzerland", "Allières",
  "The mountain road to Orgevau makes its hairpin around this ash. It is about 5.3 metres round and 29 metres high, thick with moss, and looks out over the Villars mountains from 1,250 metres. Ash dieback has hit the species hard, but this one was in full leaf on the aerial photograph of 2023.",
  "You can recognise it by standing inside the hairpin bend itself, with the road on three sides. The leaves are feathered, with nine to fifteen leaflets.",
  "Free. At the hairpin on the road to Orgevau, which is also a marked footpath. Allières station is about 650 metres off in a straight line and some 250 metres lower.",
  "Massif des Villards on the sheet. Dieback: the sheet's species note.")

t("vdc_001", "val-de-charmey", "grossvater", 19, "fi", 46.68461326, 7.22230773, (0, 0), 240, 34, "approximate", "Grossvater, the Grandfather Fir",
  "Route de Plasselb, Plasselbschlund, Val-de-Charmey, Switzerland", "Plasselbschlund",
  "This silver fir used to have seven tops. The storm Lothar broke most of them off in 1999 and two are left, both of them side limbs that grew out over the road and turned up towards the light. The trunk is about 7.5 metres round, the thickest on the canton of Fribourg's whole list. Foresters call it Grossvater, grandfather.",
  "You can recognise it by the trunk, about 2.4 metres across, with broken tops and two big limbs that reach out towards the road.",
  "Free. In the forest, about 15 metres from the mountain road through the Plasselbschlund.",
  "Thickest on the list = 240 cm, largest of all 60 sheets. Last seen: sheet updated 2017; the 2023 aerial shows closed living conifers at the point, so this tree alone cannot be told apart.")
t("vdc_002", "val-de-charmey", "moosiger", 20, "sy", 46.65240623, 7.27403812, (4, 0), 145, 21, "confirmed", "Moosiger, the Mossy Sycamore",
  "Unteri Rippa, above Schwarzsee, Val-de-Charmey, Switzerland", "Above Schwarzsee",
  "Wood sorrel grows in the crook of one of this sycamore's limbs, in a bed of moss as thick as a cushion. Woodpeckers come for the trunk, which is full of holes. The hills behind Schwarzsee are full of old sycamores and this one, Moosiger or the mossy one, is the pick of them for the canton of Fribourg. It is about 4.6 metres round and stands among boulders at 1,312 metres.",
  "You can recognise it by the holes in the trunk and the thick moss in the forks. It stands alone among scattered boulders just above a chalet.",
  "Free. In open mountain pasture about 30 metres from the alp road, which you climb from Schwarzsee. There may be cattle.",
  "")
t("vdc_003", "val-de-charmey", "l_ambassadeur", 57, "ce", 46.56130303, 7.24792105, (0, 0), 90, 19, "approximate", "L'Ambassadeur, the Swiss Pine of Fréjima",
  "Fréjima Derrey, Val-de-Charmey, Switzerland", "Fréjima Derrey",
  "The Swiss pine is a relic of the ice ages and a common tree in the central Alps, but in the canton of Fribourg it hangs on only in rough places that are often out of reach. This one stands beside the path at 1,652 metres, split into two equal trunks and 19 metres high. The canton calls it L'Ambassadeur, because it speaks for all the ones you will never get to.",
  "You can recognise it by the two equal trunks and by the needles, which grow in bunches of five. It stands right beside the path.",
  "Free. Beside a marked mountain path at about 1,650 metres. A proper mountain hike, for the snow-free months.",
  "Closed forest on the aerial; the point is 5 m from the path.")

t("jnn_001", "jaun", "saule", 11, "as", 46.60170558, 7.23941192, (0, 0), 160, 25, "confirmed", "Säule, the Ash of the Stützli",
  "Stutzli, Im Fang, 1656 Jaun, Switzerland", "Im Fang",
  "Before there was a road, this ash held up the goods lift that hauled supplies from the valley to the alp of Stützli. The canton of Fribourg calls it Säule, the pillar. It is about five metres round, stands beside the alp building above Im Fang and can be seen from far down the valley. A little spruce grows between two of its mossy limbs.",
  "You can recognise it by the small spruce growing in a fork between two mossy limbs. It stands alone beside the alp building, high on the slope.",
  "Free. The marked footpath from Im Fang passes about 25 metres below it. The village bus stop is about 240 metres off in a straight line, with a steep climb between.",
  "Full crown on the 2023 aerial.")
t("jnn_002", "jaun", "drehling", 10, "sy", 46.62204079, 7.30389915, (4, 2), 140, 21, "confirmed", "Drehling, the Twisted Sycamore",
  "Unter Münchenberg, 1656 Jaun, Switzerland", "Unter Münchenberg",
  "The trunk of this sycamore is twisted like a wrung cloth. Moss, lichen and grass have filled its many hollows. It stands beside a chalet above Jaun at 1,361 metres, the only maple there, with small woods of spruce all around. It is about 4.4 metres round, and the canton of Fribourg calls it Drehling, the twisted one.",
  "You can recognise it by the spiral in the trunk. It stands right beside the chalet of Unter Münchenberg and is the only maple there.",
  "Free to see from the track to the chalet, about 30 metres away. It stands beside a private alp chalet at the end of that track.",
  "")

t("lbq_001", "la-brillaz", "le_roi_des_rosys", 29, "qp", 46.75796062, 6.99520303, (22, 28), 143, 22, "approximate", "Le Roi des Rosys, the Oak that Eats Iron",
  "La Malaterra, 1745 Lentigny, La Brillaz, Switzerland", "Le Rosy",
  "A second oak used to stand next to this one, until lightning struck it. When the sawyer tried to use the heartwood, barbed wire buried inside ruined his blade. The canton of Fribourg is sure the survivor has swallowed iron too. It is about 4.5 metres round, and its crown was once so wide that the weight of snow pressed the branches to the ground.",
  "You can recognise it by the wide, round crown. It is the large oak standing in the fields just off the road, beside the start of a farm track.",
  "Seen from the small road between La Malaterra and Le Sécheron. It stands in farmland, so stay off the crops.",
  "The register point lies in open field by the road; the only large crown is about 35 m to the northeast, there in 2017 and 2023, and matches the free-standing oak on the sheet. Pin on that crown, approximate.")

NAMES = {}
trees = []
for a, age, src in T:
    (i, slug, sheet, oid, sp, la, lo, (dx, dy), dia, h, prec, name, addr, nb, story, rec, acc, note) = a
    la2 = round(la + dy / 111190, 6); lo2 = round(lo + dx / (111320 * math.cos(math.radians(la))), 6)
    x = {"id": i, "slug": slug, "name": name, "species": SP[sp],
         "location": {"address": addr, "latitude": la2, "longitude": lo2, "neighbourhood": nb},
         "story": story, "how_to_recognise": rec, "access": acc,
         "verified_sources": [F % sheet, REG] + list(src), "location_precision": prec,
         "pin_source": ("Register point of the canton of Fribourg, " + ("on a single crown on" if prec == "confirmed" else "checked against") + " the swisstopo aerial photograph (state 2023)."),
         "official_register": {"name": "Arbres spectaculaires du canton de Fribourg", "url": F % sheet},
         "height_m": h}
    if dia: x["girth_cm"] = int(round(dia * math.pi / 5.0) * 5)
    x["age_estimate"], x["age_min"], x["age_max"] = age or ("not documented", None, None)
    if age: x["age_basis"] = "source"
    x["verify_notes"] = ("Canton register row %d. " % oid) + (("Diameter %d cm on the sheet, girth is that times pi. " % dia) if dia else "") + "Life: 2023 aerial and the sheet's last visit. Paths: swissTLM3D. " + note
    trees.append(x)
json.dump(trees, open("data/research/fribourg-dec29-trees.json", "w"), ensure_ascii=False, indent=1)
print(len(trees), sum(t["location_precision"] == "confirmed" for t in trees), "confirmed")
for t in trees: print(t["id"], t["girth_cm"] if "girth_cm" in t else "-", len(t["story"].split()), len(t["how_to_recognise"]))
