"""Source text of the 2026-12-29 Wallonia run: writes wallonia-dec29-trees.json, -places.json and -titles.json.

    python3 data/research/wallonia-dec29-build.py <l0.json, the AHREM layer as downloaded>

Each row: slug, id, register OBJECTID, name, species, metres to move the register's point (east, north) or
an exact lat/lon, precision, small site, story, recognition line, access, age, pin note, extra sources.
"""
import json, math, sys
F = {f["attributes"]["OBJECTID"]: f for f in json.load(open(sys.argv[1])) if f.get("geometry")}
URL = "https://geoservices.wallonie.be/arcgis/rest/services/FAUNE_FLORE/AHREM/MapServer/0/query?where=OBJECTID%%3D%d&outFields=*&outSR=4326&f=html"
SP = {"oak": "Pedunculate Oak (Quercus robur)", "sess": "Sessile Oak (Quercus petraea)", "ll": "Large-leaved Lime (Tilia platyphyllos)",
      "sl": "Small-leaved Lime (Tilia cordata)", "cl": "Common Lime (Tilia x europaea)", "beech": "European Beech (Fagus sylvatica)",
      "copper": "Copper Beech (Fagus sylvatica f. purpurea)", "plane": "London Plane (Platanus x acerifolia)", "cedar": "Cedar of Lebanon (Cedrus libani)",
      "cork": "Amur Cork Tree (Phellodendron amurense)", "wing": "Caucasian Wingnut (Pterocarya fraxinifolia)", "thuja": "Western Red Cedar (Thuja plicata)"}
A26 = "The crown stands alone and clear on the Walloon region's aerial photographs of 2023 and spring 2026; the register's point was laid on it."
OSM = "OpenStreetMap node %s, a tree mapped on its own, beside the register's point; the site looked at on the region's aerial photograph of spring 2026."
SITE = "The register's point. The trees at the site stand on the region's aerial photograph of spring 2026, but the trunk could not be told from its neighbours."
T = []
def t(slug, oid, name, sp, pin, site, story, rec, access, age=None, note=None, src=()):
    T.append(dict(slug=slug, oid=oid, name=name, sp=sp, pin=pin, site=site, story=story, rec=rec, access=access, age=age, note=note, src=list(src)))
ROAD = "Free, at all times. It stands beside a public road or path."

t("enghien", 2447, "The Great Oak of Enghien Park", "oak", (0, 0), None,
  "In 2020 this oak measured 7.86 metres round, the thickest of the great oaks on the register in the park of Enghien. Its crown reaches about sixteen metres from the trunk on average, and there was a cavity at its foot. It is 33 metres tall.",
  "You can recognise it by the trunk, almost eight metres round, and a crown that has room on every side. It stands in the grass on the south side of a path, a few steps from a second oak almost as thick.",
  "In the Park of Enghien, on Avenue Elisabeth. A path runs past the tree. The park's opening times change with the season, so look them up before you go.")
t("enghien", 19187, "Le Vieux Cèdre of Enghien", "cedar", (50.6936866, 4.0451672), None,
  "The street was named after this cedar: Avenue du Vieux Cèdre. The register, which calls it Le Gros Cèdre, put it at 250 to 300 years old in 1993. It was 6.15 metres round then and only 18 metres high.",
  "You can recognise it by the wide, flat, dark green crown on a trunk more than six metres round. It stands beside the flats and the sports pitch on Avenue du Vieux Cèdre.",
  "It stands among the flats on Avenue du Vieux Cèdre, beside the park of Enghien. Look at it from the street.", ("250 to 300 years in 1993, by the register", 280, 340), OSM % "14096486101")
t("morlanwelz", 20240, "The Cork Tree of Mariemont", "cork", (3.6, 5.3), None,
  "Wallonia's register says this Amur cork tree may be the thickest in Europe. It was 4.45 metres round in 2012 and 21 metres tall. The species comes from the far east of Russia, China and Korea, and is named after its soft, corky bark. It grows in the park of the old royal estate of Mariemont.",
  "You can recognise it by the pale, corky, deeply furrowed bark on a trunk 4.45 metres round. It stands at the edge of a large lawn, next to a dark purple beech.",
  "Free. The Mariemont park is open all year; the museum in it has its own hours and tickets.", None, None, ["https://www.info-lux.com/domaine-de-mariemont-morlanwelz/"])
t("sivry-rance", 12176, "L'Arbre des Quatre Frères", "sess", (50.1233146, 4.2552779), None,
  "Around 1860 almost the whole wood was cleared to grow grain, and the head forester asked to spare one oak. Its trunk splits into four, all alike, so people called it the Four Brothers. In 1870 it stood alone in the middle of the fields. The wood has since closed around it again. It has been protected since 1944 and was six metres round in 1993.",
  "You can recognise it by the four equal trunks that rise from one base, six metres round. It stands in the Bois Massart, the wood along Rue de la Fagne.",
  "Free. In the communal wood of Bois Massart, on foot. A memorial stone marks the entrance.", None, OSM % "5282754331",
  ["https://www.parismatch.be/lifestyle/voyages/2022/10/08/plongee-sur-les-arbres-classes-et-remarquables-de-wallonie-BP2ROKQN6RAW3LCKELB4ACH7VM/", "http://lampspw.wallonie.be/dgo4/site_thema/index.php/dossier/view/BC_PAT/56016-CLT-0003-01"])
t("viroinval", 5469, "The Lightning Lime of Le Mesnil", "ll", (12, 2.6), "Wayside cross on Rue de Oignies, Le Mesnil",
  "On 18 June 1838 lightning killed a man of 78, and the register of remarkable trees has kept the day beside this lime. The trunk is hollow. It was 4.60 metres round when it was measured in 1992.",
  "You can recognise it by the hollow trunk, more than four and a half metres round. It stands near the wayside cross where Rue Trieux de la Balle meets Rue de Oignies.", ROAD)
t("chimay", 5812, "The Lime of the Moulin à Vent", "sl", (3.4, 3.8), None,
  "Fire took most of this lime in 1918. Two branches lived, and between them they grew a whole new crown. It has been protected since 1986, and in 2008 it was 5.45 metres round. The spot is called Moulin à Vent, the windmill.",
  "You can recognise it at once: it is the only tree in the meadow, a round crown on a trunk about five and a half metres round, a few steps from the lane.",
  "It stands in a private meadow at Bailièvre. Look at it from the lane that passes beside it, off the Route de Salles.")
t("feluy", 12836, "The Hollow Lime of Feluy", "sl", (3.6, 0), None,
  "This lime was hollow once, and the opening has almost grown shut again. In twenty years it put on 32 centimetres, from 5.20 metres round in 1992 to 5.52 in 2012. It is 28 metres tall.",
  "You can recognise it by the seam on the trunk where the hollow has nearly closed. It stands beside no. 1 on Square du Centenaire; the dark purple tree up the road is the beech.", ROAD)
t("feluy", 6221, "The 1830 Beech of Feluy", "copper", (9.6, 11.3), None,
  "The register says this beech was planted in 1830, the year Belgium became independent. The memorial for both world wars has been put beside it since. It has a short trunk, and between 1992 and 2012 that trunk grew from 3.57 to 4.40 metres round.",
  "You can recognise it by the dark purple leaves and the short trunk, 4.40 metres round. It stands in the triangle between two streets, behind the war memorial.", ROAD, ("planted in 1830, by the register", 190, 200))
t("liege", 1735, "The Plane of the Botanical Garden", "plane", (50.6343073, 5.5637093), None,
  "This plane has been here as long as Liège's botanical garden: it was planted when the garden was laid out. By 1993 it was 38 metres tall and 4.92 metres round.",
  "You can recognise it by the pale, flaking bark on a trunk about five metres round. It stands beside the path on the Rue Louvrex side of the garden, with another plane next to it.", "Free. In the Jardin botanique, a public park in Liège, near Rue Louvrex.", None, OSM % "11445937091")
t("seraing", 1971, "The Plane of Val Saint-Lambert", "plane", (-1.9, 1.9), None,
  "In twenty-one years this plane put on 1.20 metres, from 4.10 metres round in 2001 to 5.30 in 2022. It is partly hollow. It stands in the old courtyard of Val Saint-Lambert, a protected site known for its crystal.",
  "You can recognise it by the hollow in a trunk 5.30 metres round. It stands between the long buildings of Cour du Val, and a second plane, 5.13 metres round, is close by.", "Free. On Cour du Val in Seraing.")
t("limbourg", 18445, "The Hollow Lime of Place Saint-Georges", "cl", (-7, 8.6), None,
  "The trunk of this lime is hollow from top to bottom. When the botanist Jean Chalon wrote it down in 1910 it was 3.95 metres round, and by 1997 it had reached 4.64. It stands on Place Saint-Georges, in the old upper town of Limbourg.",
  "You can recognise it by the completely hollow trunk, 4.64 metres round. It stands in the small patch of green at the end of Place Saint-Georges.", "Free. On a public square, Place Saint-Georges in Limbourg.")
t("chaudfontaine", 7944, "The Copper Beech of Avenue des Thermes", "copper", (3.6, 4), None,
  "This beech was protected as a site of its own in 1958. Half a metre above the ground it was 5.42 metres round in 2015, against 4.88 in 1998. It is 29 metres tall. It stands across the road from the Vesdre, the river of the spa town of Chaudfontaine.",
  "You can recognise it by the wide, dark purple crown that hangs towards the road. It is the largest tree on the grass beside Avenue des Thermes, on the side away from the river.", "Look at it from Avenue des Thermes and its cycle path. The ground under the tree is listed as private.")
t("tournai", 9816, "The Wingnut of Square Marie-Louise", "wing", (0, 0), "Square Marie-Louise",
  "This wingnut grew almost a metre and a half in twenty-one years, from 3.58 metres round in 1992 to 5.01 in 2013. The species comes from the Caucasus. It stands on Square Marie-Louise, opposite the law courts of Tournai.",
  "You can recognise it by the long feathered leaves, and in summer by the strings of small winged nuts. It stands on the little triangle of Square Marie-Louise, on a trunk about five metres round.", "Free. On a public square, opposite the Palais de Justice in Tournai.")
t("lasne", 10503, "The Lime of the Chapelle Robert", "cl", (1.2, 10.8), None,
  "The old stump of this lime has grown around a small stone shrine. It was put up in 1756 in memory of a shepherd who had been murdered. The lime holds it in its wood, at a crossing of farm tracks among the fields.",
  "You can recognise it by the shrine of 1756, held tight in the old stump. It is the clump of green where the farm tracks meet, with open fields on every side.", "Free, on foot, along the farm tracks. It stands beside Chemin de la Chapelle Robert.")
t("jodoigne", 4265, "The Crossroads Lime of Sart-Mélin", "cl", (5, 14.4), None,
  "Five farm tracks meet at this lime, and there is nothing else around it but fields. The register asks, with a question mark, whether it was a tree of justice, the kind under which people were once tried. It was 4.40 metres round in 2000 and 20 metres tall.",
  "You can recognise it from far away: it is the only tree at the crossing of Rue de Sclimpré and Chemin des Hougardiers.", "Free, at all times, along the farm tracks north of Jodoigne.")
t("verlaine", 15000, "The Tilleul del Motte", "sl", (-4, -7), None,
  "The trunk of this lime has split in two and is hollow through and through. It was already on the maps of Belgium's National Geographic Institute, and the street is named after it. In 1910 it was three metres round; in 2001 the two halves together measured 7.80.",
  "You can recognise it by the hollow trunk, split into two halves. It stands alone between the lane and the field on Rue Tilleul del Motte.", ROAD)
t("rahier", 14959, "The Church Oak of Rahier", "oak", (-13, 8), None,
  "The register gives this oak more than 370 years. It stands at the door of the church of Saint Paul in Rahier, a place that has been protected since 1977. Four metres up it divides into its great branches, and in 2008 it was 5.95 metres round.",
  "You can recognise it by the trunk, almost six metres round, which divides four metres up. It is the one large tree by the church, beside the wall of the churchyard.", "Free. Beside the church of Saint-Paul in Rahier.", ("more than 370 years, by the register", 370, 450))
t("warsage", 2996, "The Appelboom", "ll", (0, 0), "The Appelboom, beside Chemin du Sart",
  "The name sounds like apple tree, but this is a lime. It is explained as the tree of the call: until 1860 a procession came here from Sint-Martens-Voeren, and the people of Saint-Jean-Sart gathered at the tree for the feast afterwards. It also marked the border between Aubel and Warsage. Lightning has struck it, and in 2020 bad weather broke it in two. It has put out new shoots.",
  "You can recognise it by the information board beside the lane, on walk number 13. Look for the broken, hollow trunk with young shoots.", "It stands on private land. Look at it from Chemin du Sart, where there is a board.", None, None,
  ["https://www.parismatch.be/lifestyle/voyages/2022/10/08/plongee-sur-les-arbres-classes-et-remarquables-de-wallonie-BP2ROKQN6RAW3LCKELB4ACH7VM/"])
t("waimes", 1130, "The Lime of Walk", "sl", (-6, -12), "The chapel of Walk",
  "This lime has been measured again and again: 4.30 metres round in 1977, 4.56 in 1989 and 5.13 in 2003. It is 30 metres tall and grows beside the chapel of Walk, a hamlet of Waimes.",
  "You can recognise it by its size, 30 metres tall on a trunk of more than five metres round. It stands beside the chapel in Walk.", "Free. Beside the chapel, on the road through Walk.")
t("fosse-sur-salm", 17391, "The Oak of Saint-Jacques", "oak", (1.5, 1), None,
  "This oak is completely hollow and was only eight metres high when it was measured in 1994, on a trunk of 4.36 metres round. It is said to have been planted in the seventeenth century. It stands at the entrance of the churchyard of Saint-Jacques.",
  "You can recognise it by the hollow trunk. It stands at the corner of the churchyard wall, right by the entrance.", "Free. At the churchyard entrance in Saint-Jacques, by the road.", ("said to be of the 17th century", 325, 425))
t("soumagne", 14425, "The Churchyard Lime of Évegnée", "ll", (-2.4, -13.5), None,
  "This lime is built into the churchyard wall. It has been protected since 1936, and an old book about the historic trees of the Liège region already had it. It was about five metres round in 2001, by an estimate. The trunk is hollow, and in 2006 it had to be cut back.",
  "You can recognise it by the wall: the trunk is set into the churchyard wall of Notre-Dame, on the side of the road.", "Free. By the road, at the church of Notre-Dame in Évegnée.")
t("soumagne", 15280, "The Justice Lime of Tignée", "sl", (13.5, 8.7), None,
  "In Tignée this lime is known as the Tree of Justice. It was 3.24 metres round in 2001 and 20 metres tall, and the register calls it very beautiful.",
  "You can recognise it by the full, round crown between the houses. It is the largest tree at the bend on Rue Champs de Tignée.", "Free, from the street. It stands between houses, so stay on the road.")
t("clavier", 6286, "The Two Limes of Pair", "cl", (0, 0), None,
  "These two limes have been protected since 1937. The botanist Jean Chalon measured them in 1911, just above the roots, and found 4.50 and 4.40 metres. In 1997 the thicker one was 4.96 metres round and the other 4.53. They are 26 metres tall and stand beside the church of Pair.",
  "You can recognise them by their size, two tall crowns side by side at the church. The thicker trunk is almost five metres round.", "Free. Beside the church in Pair.")
t("anthisnes", 18186, "The Lime of Les Floxhes", "cl", (2.8, 0.8), None,
  "A boundary stone of 1768 stands with this lime on a small green island between the roads. Steel cables hold the crown together. It has been protected since 1966, was 4.63 metres round in 2020 and is 30 metres tall.",
  "You can recognise it by the cables in the crown and the stone of 1768. It stands on the island in the middle of the junction.", ROAD)
t("grace-hollogne", 4291, "The Hollow Oak of Rue du Vieux Chêne", "oak", (9.3, 3.6), None,
  "The street is called Rue du Vieux Chêne, and this is the old oak. The trunk is completely hollow, yet the tree was still growing strongly in 2022. It put on 51 centimetres in twenty years and is now 5.61 metres round.",
  "You can recognise it by the hollow trunk under a small, low crown. It stands beside no. 10.", "Free, from Rue du Vieux Chêne. It stands next to a house, so stay on the road.")
t("sippenaeken", 4431, "The Border Oak of Beusdael", "sess", (-6, 19), None,
  "This oak stands on the border of Belgium and the Netherlands, at boundary post number 12. The post dates from 1843. The spot is called De Eik, the oak, and the tree was 3.83 metres round in 1994.",
  "You can recognise it by the broad crown, the largest beside the road here, and by border post number 12.", "Free. On Rue de Beusdael, at the Dutch border.")
t("sarolay", 9102, "The Lime of Sarolay", "cl", (5.4, 6), None,
  "The register says this lime was planted in 1532. If that is right it is nearly five hundred years old, and it was only 4.54 metres round when it was measured in 1993.",
  "You can recognise it by the trunk, about four and a half metres round. It stands in the bend of Rue de Sarolay, on the corner.", ROAD, ("planted in 1532, by the register", 490, 500))
t("nisramont", 19186, "The Beech of Nisramont", "beech", (7.4, -5.5), None,
  "This beech stands with a cross at the Croix Saint-Martin, and its trunk has been filled with masonry. It was 5.33 metres round in 1994. It is the only tree along this piece of road, above the valley of the Ourthe.",
  "You can recognise it by the masonry in the trunk and the cross beside it. It stands right on the edge of the road, with open fields on both sides.", ROAD)
t("rendeux", 16860, "The Old Beech of the Bois des Fanges", "beech", (6.7, -6.2), None,
  "Its trunk is hollow and has come apart in two halves, but this beech was still in leaf in the spring of 2026. It stands on the boundary between two communes, all alone in a dark spruce wood. It was five metres round in 1997.",
  "You can recognise it easily: it is the only broad-leaved tree among the spruces. It stands beside the ride through the wood, with a trunk split in two.", "On foot, along the forest ride in the Bois des Fanges, near Gênes. Keep to the tracks.")
t("oizy", 1628, "The Chapel Limes of Oizy", "cl", (4, -9), "The Chapelle Notre-Dame du Bon Secours, Oizy",
  "The thicker of these two limes is 7.04 metres round, one of the thickest in Belgium by the register. In 1900 it was 5.10. They stand before the chapel of Notre-Dame du Bon Secours, and the second one was 3.92 metres round in 2012.",
  "You can recognise them by the chapel behind them, at a bend in the road. The thick one is seven metres round, almost twice the other.", ROAD)
t("furnaux", 3127, "The Tchabotte de Saint-Nicolas", "ll", (50.3078031, 4.7254409), None,
  "This lime is called the clog of Saint Nicholas. It is one of the thickest in Belgium, 7.16 metres round in 2009, and has been a protected monument since 2011. Around 1900, when somebody photographed it, it was still 6.10.",
  "You can recognise it by the trunk, more than seven metres round. It stands beside a path at the edge of the wood, Sentier no. 36.", "Free, on foot, along the public path at the end of Rue du Gros Tilleul in Furnaux.", None, OSM % "6720970411")
t("fenffe", 10799, "The Justice Oak of Fenffe", "oak", (21, -5), "The wayside cross of Fenffe",
  "People call this oak the Chêne de la Justice. A cross stands with it, opposite no. 7 in the hamlet of Fenffe. The register found dead wood in it in 2000, but in the summer of 2025 the oaks at this corner were green. It was 5.63 metres round.",
  "You can recognise it by the trunk, more than five and a half metres round, and by the cross. It stands at the corner where the lane meets the road.", ROAD)
t("mohiville", 12310, "The Church Lime of Mohiville", "ll", (8, 3), None,
  "The trunk of this lime is hollow like a chimney and splits in two at two metres. One of its main branches broke in 2005. It stands beside the church of 1765 and was already in a photograph of 1900. In 2007 it was 4.82 metres round.",
  "You can recognise it by the hollow trunk that splits at two metres. It stands right beside the church.", "Free. At the church of Mohiville.")
t("ohey", 13672, "The Chapel Lime of Ohey", "cl", (11, -2), None,
  "Young shoots have taken root and now help to hold this old lime up. It is only eleven metres high on a trunk of 4.50 metres round, and beside it is a small chapel of Our Lady of Lourdes. In 1900 it was already on a photograph, and it was almost as thick then, 4.37 metres.",
  "You can recognise it by the short, thick shape and the shoots around the trunk. It stands beside the small chapel on Rue du Tilleul.", ROAD)
t("franchimont", 17827, "The Chapel Lime of Franchimont", "ll", (21.6, -1.2), None,
  "Each time somebody came back this lime was thicker: 4.70 metres round in 1900, 5.56 in 1992, 5.74 in 2000 and 5.90 in 2007. It stands by the chapel of Saint Anne, alone between the fields.",
  "You can recognise it from far away. It is the only large tree beside the road here, with the chapel of Saint Anne at its foot.", ROAD)
t("laneffe", 10778, "The Two Limes of La Salette", "sl", (0.8, 9.5), None,
  "Two limes stand with the chapel of Our Lady of La Salette, built in 1861. They were photographed in 1900, when they were 3.40 and 3.22 metres round. By 2007 the thicker one had reached 4.65 metres. The other is hollow.",
  "You can recognise them by the chapel of 1861 beside them. The hollow one is the thinner of the two.", "Free. On Rue Saint-Marcoux in Laneffe, by the road.")
t("crupet", 15562, "The Lime of Jassogne", "ll", (-2.3, 5.7), None,
  "Around 1780 the Count de Ferraris had the whole of the Austrian Netherlands mapped, and this lime is on his map. It stands on a small island in the road, opposite the farm of Jassogne. In 2000 it was 4.27 metres round and only eleven metres high.",
  "You can recognise it by its place, on the island in the middle of the road, opposite the great farm.", ROAD, ("on a map of about 1780", 250, 400))
t("haut-le-wastia", 1149, "The Lime of Place des Français", "cl", (0, 0), "The green of Place des Français",
  "Iron collars once held this lime together, and newer straps have taken over the work. In 1900, when it was photographed, it was 3.85 metres round. By 2007 it had reached 5.47 metres.",
  "You can recognise it by the old iron collars on a trunk almost five and a half metres round. It stands on the green of Place des Français, where there is another tree close by.", "Free. On the village square of Haut-le-Wastia.")
t("hamois", 6938, "The Revolution Lime of Hamois", "cl", (5.4, 6.9), None,
  "A villager planted this lime to mark the year 1789, by order of the French revolutionary government. A storm damaged it in 2010. There is a bench beside it, among the fields, and in 1999 it was 3.42 metres round.",
  "You can recognise it by the bench. It is the large tree beside the farm track, with open fields around it.", "Free, at all times, on Rue Pire Fosse, a farm road.", ("planted soon after 1789", 225, 237))
t("hastiere", 6986, "The Red Cedar of Hastière", "thuja", (0, 0), "The churchyard of Saint-Pierre, Hastière-par-delà",
  "Three enormous limbs leave the trunk of this red cedar at one metre from the ground. Down at the roots it was 6.10 metres round in 2013. The species comes from the west coast of North America, and this one is 30 metres tall, close to the church of Saint-Pierre.",
  "You can recognise it by the three huge limbs that start at one metre from the ground, under flat, scaly green sprays. It stands close to the church.", "Free. By the church and cemetery of Hastière-par-delà.")
t("presgaux", 15392, "The Oak of Notre-Dame de Messine", "oak", (18.6, -2), None,
  "This oak is said to be as old as the chapel beside it, which is from 1671. It is only twelve metres high, on a trunk of 5.22 metres round. There is a photograph of it from 1900, when it was 3.90. The square around it has the name of the chapel, Notre-Dame de Messine.",
  "You can recognise it by the low crown on a very thick trunk. It is the tree on the green in the middle of the square.", "Free. On Place Notre-Dame de Messine in Presgaux.", ("from 1671, by the register", 340, 360))
t("stambruges", 3749, "The Nail Oak of Stambruges", "oak", (0, 0), "The chapel of Notre-Dame de l'Arconpuits",
  "People come to this oak to leave an illness behind, with a nail in the bark. The nail tree here used to be a black locust, but it fell, and the oak has taken over. It stands by the chapel of Notre-Dame de l'Arconpuits and was 3.45 metres round in 2019.",
  "You can recognise it by the nails in the bark. It stands in the wood, right by the small chapel.", "Free, on foot. A path through the wood leads to the chapel.", None, None, ["https://www.komoot.com/highlight/2571987"])

SPT = {
 "lime": "Limes were the usual tree for a chapel, a church or a crossroads in this part of Belgium. They can lose the whole inside of the trunk and go on growing for centuries, because only the outer layers are alive. In June and July they flower, and on a warm day the smell carries a long way.",
 "oak": "Oaks were often left standing when the land around them was cleared, to mark a boundary or a meeting place. A hollow trunk does not mean that an oak is dying. The living wood is a thin layer under the bark, and an oak can carry on like that for a very long time.",
 "beech": "A beech rarely grows as old as an oak or a lime, so a trunk of five metres round is a rare thing. The bark stays smooth and grey all its life. The new leaves open in the last days of April, and in late October they turn copper and stay on the lower branches.",
 "plane": "The London plane is a cross between the oriental plane and the American one. It was planted in towns all over Europe because it puts up with smoke, pruning and hard ground. The bark falls off in plates and leaves pale patches, which makes the tree easy to know in winter as well.",
 "cork": "The Amur cork tree is seldom planted in Belgium, and mostly in old collections like this one. Its leaves are feathered, a little like those of an ash, and turn yellow early in the autumn. The bark is soft enough to give under a thumb. It is not the cork oak that wine corks come from.",
 "wing": "The Caucasian wingnut belongs to the walnut family and comes from the wet valleys south of the Caucasus. It grows fast and likes to stand near water. The green strings of fruit hang down from June until the autumn and can be half a metre long. Most in Belgium stand in parks.",
 "thuja": "The western red cedar is not a cedar but a relative of the cypress. In its own country, along the Pacific coast of North America, it is the tree that canoes and totem poles were made from. In Europe it was planted from the middle of the nineteenth century, often near churches and big houses.",
}
REG = "The girth and height come from Wallonia's official list of remarkable trees and hedges, which has more than twenty thousand entries. Some of its trees were measured a few years ago and others in the 1990s, so the trunk may well be thicker today. We compared the place with the region's aerial photograph of spring 2026. A photograph taken on the spot is very welcome."
P = {}
def p(slug, city, intro, ctx, fam): P[slug] = (city, intro, ctx, fam)
p("enghien", "Enghien", "Enghien, called Edingen in Dutch, lies on the language border in Hainaut. Its castle park belonged to the lords of Arenberg and has some of the thickest oaks in Wallonia. The thickest is almost eight metres round. Just outside the old wall an ancient cedar gave its name to a street.", "The oak and the cedar are within a walk of each other. More of the park's trees are on the register, among them other oaks of around seven metres, an atlas cedar and a giant sequoia. The cedar stands outside the park, among flats that were built around it.", "oak")
p("morlanwelz", "Morlanwelz", "Mariemont, in Morlanwelz, was a country estate of the rulers of the Low Countries, and later of a family of coal owners who planted trees from all over the world. The park is now public. One of its trees, a cork tree from the Amur, may be the thickest of its kind in Europe.", "The park is about 45 hectares large, with the Musée royal de Mariemont in the middle. The cork tree stands at the edge of a lawn. The register also names a tulip tree, ginkgos and a cucumber magnolia here.", "cork")
p("sivry-rance", "Sivry-Rance", "Sivry-Rance lies in the far south of Hainaut, against the French border. In one of its woods stands an oak with four equal trunks, the Arbre des Quatre Frères. When the wood was cleared for grain around 1860, this was the tree that people kept, and ten years later it stood alone in the fields.", "The wood is about 200 hectares and was left to the commune by its last owner. The head forester chose the tree for its shape. Another oak of the commune, in Sautin, is said to have been planted on the spot where a lost child was found.", "oak")
p("viroinval", "Viroinval", "Viroinval is a commune of eight villages along the river Viroin, in the south of Namur. In one of them, Le Mesnil, an old hollow lime stands near a wayside cross. In June 1838 a man of 78 was killed there by lightning. The register of remarkable trees still gives the date.", "Le Mesnil lies on the plateau above the valley, close to France, and the lime stands where two roads of the village meet. It was measured in 1992, and we have found no newer figure. The register also has an oak with a crucifix in a niche, in the woods of nearby Olloy.", "lime")
p("chimay", "Chimay", "Chimay is known for its castle and the beer of its abbey. In the village of Bailièvre, which belongs to it, a lime stands alone in a meadow at a place called the windmill. A fire in 1918 left it with two branches. It made a new crown out of those two.", "Bailièvre is a small village on the edge of the commune, close to the French border. In 1910 the tree was about 3.30 metres round and in 1969 about 4.30, so it kept growing after the fire. The meadow is private, but the lane passes very close.", "lime")
p("feluy", "Feluy", "Feluy is a village of stone houses in Hainaut, built on its own quarries. Two old trees share one small square there. One is a lime whose hollow trunk has almost closed again. The other is a beech with purple leaves, planted according to the register in 1830, the year of Belgium's independence.", "The two trees are less than a minute apart, on Square du Centenaire. The name of the square means a hundred years, and the memorial beside the beech is for the dead of both world wars. A tree of 1830 was a common sight in Belgian villages, and not many are left.", "lime")
p("liege", "Liège", "The botanical garden of Liège is a quiet park behind the Rue Louvrex, a short walk from the centre. The plane in its corner was planted when the garden was laid out. It has grown to 38 metres, higher than most houses around it, and the paths run right under the branches.", "The garden is a public park today, with old greenhouses in it. A second plane stands close to this one, so look at both trunks. The register also lists a black walnut and a ginkgo in the garden.", "plane")
p("seraing", "Seraing", "Seraing, on the Meuse above Liège, is a town of steel and glass. The crystal works of Val Saint-Lambert opened in the buildings of an old abbey, and in the courtyard stand two hollow planes. The thicker one is 5.30 metres round and was measured as recently as 2022.", "The whole site of Val Saint-Lambert is protected. More planes stand in rows on the esplanade in front of it, but the two in the courtyard are the thickest. The second has an old, dry wound at the foot and was 5.13 metres round in 2022.", "plane")
p("limbourg", "Limbourg", "The old town of Limbourg stands on a rock above the Vesdre, around one long cobbled square. At the end of Place Saint-Georges grows a lime with a trunk that is completely hollow. It was already a known tree in 1910, when the botanist Jean Chalon measured it for his book.", "Limbourg was once the capital of a duchy, and the lower town of Dolhain lies at its foot. The square is the reason most people climb up here, and the lime is at the end of it. The register gives 1910 as a year of planting too, which cannot be right for a tree that was almost four metres round that year.", "lime")
p("chaudfontaine", "Chaudfontaine", "Chaudfontaine is a spa town in the valley of the Vesdre, near Liège, and its spring water is sold all over Belgium. Beside the road along the river stands a copper beech that was protected in 1958. Its trunk is 5.42 metres round and the crown hangs out towards the road.", "The beech stands on Avenue des Thermes, where the road and the cycle path run between the tree and the river. In seventeen years it grew more than half a metre in girth, which is a lot for a beech of this size. The ground belongs to a private owner.", "beech")
p("tournai", "Tournai", "Tournai is one of the oldest towns in Belgium, with a cathedral that has five towers. Near the law courts, on the small Square Marie-Louise, stands a wingnut from the Caucasus. It has grown very fast, from 3.58 to 5.01 metres round in twenty-one years.", "The square is a triangle of grass between two streets, with several trees on it. The wingnut is the one with the long leaves made of many leaflets. In 1992 the tree was already 19 metres tall, and it had the same height in 2013, so it has only grown thicker.", "wing")
p("lasne", "Lasne", "Lasne lies in the green hills of Walloon Brabant, south-east of Brussels. Among its fields, where farm tracks meet, an old lime has closed its wood around a small shrine. The shrine is from 1756 and remembers a shepherd who was murdered. The place is still called after a chapel, the Chapelle Robert.", "The tracks here are good for a walk, with a wide view over the fields, and the clump of green is easy to see from a distance. The lime is illustrated in Géants au pied d'argile, a book about the remarkable trees of the region. Who the shepherd was, the register does not say.", "lime")
p("jodoigne", "Jodoigne", "Jodoigne is a small town in the open farmland of Walloon Brabant. North of it, near the hamlet of Sart-Mélin, five tracks come together at a single lime. It can be seen from every one of them. It may have been a tree of justice, though nobody is certain.", "The tracks are flat and quiet, and good on foot or by bicycle. A tree at a crossing helped travellers to find the way before there were signs. The register puts a question mark after its note about justice, and we have left it there.", "lime")
p("verlaine", "Verlaine", "Verlaine is a farming commune in the Hesbaye, west of Liège. Beside a lane near Bodegnée stands the Tilleul del Motte, a lime that has given its name to the road. The trunk is hollow and has split into two halves. Together they measured 7.80 metres round in 2001.", "In 1910 the lime was about three metres round and in 1969 about four. The large number of 2001 comes from the split, because the tape now goes around both halves. The land here is wide and flat, so the tree stands out from far away.", "lime")
p("rahier", "Rahier", "Rahier is a village of grey stone in the hills above the Amblève. An oak of almost six metres round stands beside its church. The register of remarkable trees gives it more than 370 years, and the place around it has been protected since 1977. It is the only large tree by the churchyard.", "The botanist Jean Chalon put this oak in his list of Belgium's old trees as number 925, more than a hundred years ago. It was pruned with care in 1998. The village lies between Stoumont and Trois-Ponts, in good walking country.", "oak")
p("warsage", "Warsage", "Warsage lies near the point where Belgium, the Netherlands and Germany come close together. Outside the village stands the Appelboom, which is a lime and not an apple tree. People gathered here for a procession until 1860. Bad weather broke it in two in 2020, and it has started again.", "The lime is thought to go back to the first half of the fifteenth century, when the land belonged to the abbey of Val-Dieu. That age is a tradition, and nobody has counted rings. It has been protected since 1964, and walk number 13 passes its board.", "lime")
p("waimes", "Waimes", "Waimes, or Weismes in German, lies on the edge of the Hautes Fagnes. In the hamlet of Walk a lime of 30 metres stands beside the chapel. It turns up in one book after another, always a little thicker, from 4.30 metres round in 1977 to 5.13 metres in 2003.", "Walk is a handful of houses on the road between Waimes and the lake of Robertville. There are other trees around the chapel, so look for the thickest trunk. The hills behind it lead up to the open moor of the Fagnes.", "lime")
p("fosse-sur-salm", "Fosse-sur-Salm", "Saint-Jacques is a small village above the Salm, in the commune of Trois-Ponts. At the entrance of its churchyard stands a completely hollow oak, called after the same saint. It is low and wide rather than tall. People say it was planted in the seventeenth century, and nobody has measured it since 1994.", "The oak stands at the corner of the churchyard wall, where the road bends around the church. In the summer of 2023 it had a full, green crown, as the region's aerial photograph shows. A new measurement of the trunk would be useful, because the last one is more than thirty years old.", "oak")
p("soumagne", "Soumagne", "Soumagne lies in the hills between Liège and Verviers. Two neighbouring villages of the commune, Évegnée and Tignée, each kept an old lime. One is set into the churchyard wall and has been protected since 1936. The other is known as the Tree of Justice and stands between the houses.", "The two limes are about a kilometre apart, so one walk takes in both. In a village without a courthouse, a large tree was a natural place to meet and to settle a quarrel, and quite a few limes in Wallonia have the name. For Tignée we have the name only, and no written story.", "lime")
p("clavier", "Clavier", "Clavier lies in the Condroz, the rolling farmland south of Huy. In the hamlet of Pair two limes stand beside the church, side by side. They have been protected since 1937. The thicker one is almost five metres round, and both are about 26 metres tall.", "The botanist Jean Chalon had the pair in his list as number 308. He measured just above the roots, where a trunk is widest, and that is why his numbers from 1911 look so close to those of today. The church and the trees are in the middle of the hamlet.", "lime")
p("anthisnes", "Anthisnes", "Anthisnes is a village of farms and castles in the Condroz, between the Ourthe and the Hoyoux. In its hamlet Les Floxhes a lime of 30 metres stands on an island between the roads, together with a boundary stone from 1768. Cables in the crown keep the heavy branches safe.", "The register looked at this lime again in 2020, so its numbers are fresh. It had grown 27 centimetres since 1993. The stone at its foot is older than Belgium, from the time when the prince-bishops of Liège ruled a good part of this country.", "lime")
p("grace-hollogne", "Grâce-Hollogne", "Grâce-Hollogne is best known for the airport of Liège, which lies in it. At the edge of the fields, in a street called Rue du Vieux Chêne, stands the oak that the name is about. The trunk is quite hollow, but in 2022 the tree was still growing strongly.", "The oak was 5.10 metres round in 2002 and 5.61 metres in 2022. It is only fifteen metres high, with a small crown on a very thick trunk. It stands between a house and the fields, and the street is a quiet one.", "oak")
p("sippenaeken", "Sippenaeken", "Sippenaeken is a village in the valley of the Geul, close to the place where Belgium, the Netherlands and Germany meet. On the road to Beusdael an oak stands right on the Dutch border, at post number 12 of 1843. The place is called De Eik, which is Dutch for the oak.", "The border posts were set after Belgium and the Netherlands had agreed on their frontier, and many of them are still in place. The castle of Beusdael is close by. This is walking country, with paths that cross from one country to the other without a sign.", "oak")
p("sarolay", "Sarolay", "Sarolay is a small village on the heights above the Meuse, between Liège and Visé. On the corner of its main street stands a lime that, by the register, was planted in 1532. That would make it one of the oldest trees in the region with a year to its name.", "We have not found the document behind the year 1532, so take it as a tradition. The trunk was 4.54 metres round in 1993, which is not much for such an age. The road bends around the tree, so mind the traffic when you look up.", "lime")
p("nisramont", "Nisramont", "Nisramont lies on the plateau above the two arms of the Ourthe, which meet at the dam below the village. On the road outside it stands a single beech with a cross. Its trunk was hollow, and somebody filled it with masonry. In 1994 it was 5.33 metres round.", "The place is called Croix Saint-Martin. From here it is a short way to the lake and the viewpoints over the Ourthe, where most walkers go. The aerial photographs of the summer of 2025 show the beech in full leaf at the side of the road.", "beech")
p("rendeux", "Rendeux", "Rendeux lies along the Ourthe between Hotton and La Roche. In the Bois des Fanges, above the hamlet of Gênes, one old beech stands in the middle of a spruce plantation. Its trunk has split into two hollow halves. In the spring of 2026 its fresh leaves were the only light green in the wood.", "The beech is known simply as Le Vieux Hêtre, the old beech. It is a boundary tree, which is probably why it was spared when the spruces were planted. The way there is a forest ride, so wear good shoes and mind the days when the wood is closed for hunting.", "beech")
p("oizy", "Oizy", "Oizy is a village in the Ardennes, in the commune of Bièvre. Just outside it two limes stand before the chapel of Notre-Dame du Bon Secours. The thicker one is more than seven metres round. It was measured in 1900 as well, and the register follows its growth since that year.", "The thick lime went from 5.10 metres round in 1900 to 6.40 in 1989 and 7.04 in 2012. The chapel is small and stands at a bend of the road. Behind it the woods begin that run south to the Semois.", "lime")
p("furnaux", "Furnaux", "Furnaux is a village in the commune of Mettet, in the province of Namur. On a path at the edge of the wood stands a lime with a name in Walloon, the Tchabotte de Saint-Nicolas. In French it is called the clog of Saint Nicholas. The trunk is more than seven metres round.", "The path begins at the end of a street that is named after the tree as well, Rue du Gros Tilleul. The lime grew only sixteen centimetres between 1988 and 2009. The village church has a twelfth-century font that people come to see.", "lime")
p("fenffe", "Fenffe", "Fenffe is a hamlet of a few farms near Ciergnon, in the south of Namur. At the corner of its lane stands an oak that is called the Chêne de la Justice, with a cross beside it. It was 5.63 metres round when it was last measured, in the year 2000.", "There are two large trees at this corner, and the cross helps to tell which one is meant. The register advised care for the oak in 2000, because of the dead wood. The country around it is quiet, with the valley of the Lesse a short way off.", "oak")
p("mohiville", "Mohiville", "Mohiville is a village in the Condroz, in the commune of Hamois. Beside its church, built in 1765, stands a lime that is hollow from the foot to the fork, like a chimney. A main branch broke off in 2005. The tree is still there, and its crown was green on the aerial photograph of 2023.", "A photograph of 1900 shows this lime when it was 4.20 metres round. The church stands beside a large farm, and the tree is between the two. Another old lime of the commune, planted for the French Revolution, is near the village of Hamois itself.", "lime")
p("ohey", "Ohey", "Ohey lies in the Condroz, south of Andenne. In Rue du Tilleul, the street of the lime, an old lime stands beside a small chapel. It is short and very thick. Shoots from its foot have taken root and carry part of the weight, like crutches that it grew for itself.", "The botanist Jean Chalon listed this lime as number 857, and a photograph of 1900 shows it. It has grown only thirteen centimetres since then, and tree surgeons treated it in the 1990s.", "lime")
p("franchimont", "Franchimont", "Franchimont is a village near Philippeville, in the province of Namur. Along the road outside it stands a single lime with a chapel of Saint Anne. It has been measured four times since 1900 and has grown by 1.20 metres. In 2007 it was 5.90 metres round and in fine shape.", "The register calls it a very fine tree, and also warns that the plough comes too close to its roots. If you walk up to it, keep to the road side. The fields around it are open, so the crown can be seen from a distance.", "lime")
p("laneffe", "Laneffe", "Laneffe is a village in the commune of Walcourt, between the Sambre and the Meuse. Two limes stand there with a chapel of 1861, built for Our Lady of La Salette. Somebody took a photograph of them in 1900. The thicker of the two is 4.65 metres round, and the other is hollow.", "Both trees were already well over three metres round in 1900, so they may be older than the chapel. La Salette is a place in the French Alps where two children said they saw Mary in 1846. Walcourt itself is known for its basilica and its yearly procession.", "lime")
p("crupet", "Crupet", "Crupet is counted among the most beautiful villages of Wallonia, with a tower house in a pond. A short way outside it, at the farm of Jassogne, a lime stands on a small island in the road. It was already drawn on a map of about 1780.", "The Ferraris map was made for the army between 1770 and 1778, and it shows single trees when they were useful as landmarks. This one still is. The farm on the other side of the road is a large old one, and a good walk leads back to Crupet.", "lime")
p("haut-le-wastia", "Haut-le-Wastia", "Haut-le-Wastia lies on a hill above the Molignée and the Meuse, near Dinant. Its square is called Place des Français. On the green in the middle stands a lime that was held together with iron collars.", "Other trees stand on the same green, so look for the iron. In 1996 this one measured 5.55 metres round and in 2007 it was 5.47, so it has hardly grown lately. The valley of the Molignée, with its ruined castle and its abbeys, is close by.", "lime")
p("hamois", "Hamois", "Hamois lies in the Condroz, in the valley of the Bocq. Beside a farm road among the fields stands a lime that was planted for the French Revolution. It was put there by order of the new government. It has a bench, and a view over the land.", "Liberty trees were planted all over this country after the French armies came in the 1790s, and most were soon cut down again. This one stands far from the village square, which may have helped. A storm in 2010 broke part of the crown, and it has closed again since.", "lime")
p("hastiere", "Hastière", "Hastière lies on both banks of the Meuse, close to France. On the right bank, by the old abbey church of Saint-Pierre, stands an American red cedar with three huge limbs. They leave the trunk only one metre above the ground. The tree is 30 metres tall.", "The church is a Romanesque one from the eleventh century, and worth the stop as well. In 1992 the red cedar was 5.30 metres round and in 2013 it was 5.80, so it is still growing fast. Other tall evergreens stand near it, and the low limbs tell it apart.", "thuja")
p("presgaux", "Presgaux", "Presgaux is a village in the commune of Couvin, near the French border. Its small square has the name of a chapel, Notre-Dame de Messine, that was built in 1671. The oak on the green is said to be from the same year. It is low, broad and more than five metres round.", "The oak was 3.90 metres round in 1900, when it was photographed, 5.07 in 1993 and 5.22 in 2007. An oak of 1671 could well have that size. The chapel, the oak and the houses stand close together, so everything can be seen at once.", "oak")
p("stambruges", "Stambruges", "Stambruges lies at the edge of a large wood in Hainaut, near the castle of Beloeil. A path leads to a little chapel where people still ask for a cure. They leave the illness in a tree, with a nail. The old nail tree there has fallen, and an oak beside it has taken over.", "The custom is an old one in Wallonia. In 2003 there were still 57 trees with nails or rags, and ten years later 28. The nail was first rubbed on the sore place and then driven into the bark. The oak at Herchies, also in Hainaut, is the best known of those that are left.", "oak")

X = {
 "enghien": "The oak was measured in 2020, so its number is a recent one.",
 "morlanwelz": "It was 4.45 metres round in 2012.",
 "sivry-rance": "It has been protected since 1944.",
 "viroinval": "The trunk is more than four and a half metres round.",
 "chimay": "It was 5.45 metres round in 2008.",
 "feluy": "Both were last measured in 2012.",
 "liege": "The trunk was almost five metres round in 1993.",
 "seraing": "It grew 1.20 metres in girth in twenty-one years.",
 "limbourg": "By 1997 it was 4.64 metres round.",
 "chaudfontaine": "It is 29 metres tall and has dark purple leaves.",
 "tournai": "In summer long strings of green, winged nuts hang from its branches.",
 "lasne": "The wood has closed around the stone on both sides.",
 "jodoigne": "It is a common lime of 20 metres, more than four metres round.",
 "verlaine": "The tree is only 14 metres high, and still makes new leaves.",
 "rahier": "Four metres above the ground it divides into large branches.",
 "warsage": "The tree is on private land, but it can be seen from the lane.",
 "waimes": "The register calls the tree very beautiful.",
 "fosse-sur-salm": "It was 4.36 metres round then.",
 "soumagne": "Both were last measured in 2001, and both are green.",
 "clavier": "A botanist measured them as early as 1911.",
 "anthisnes": "It has been a protected tree since 1966.",
 "grace-hollogne": "It is 5.61 metres round, half a metre more than in 2002.",
 "sippenaeken": "Its trunk was 3.83 metres round in 1994.",
 "sarolay": "The register simply calls it the Tilleul de Sarolay.",
 "nisramont": "It has open fields on both sides, so it is easy to find.",
 "rendeux": "It was five metres round in 1997.",
 "oizy": "The second lime is almost four metres round.",
 "furnaux": "It has been a protected monument since 2011.",
 "fenffe": "The name means the oak of justice, and nothing more is written about it.",
 "mohiville": "It was 4.82 metres round in 2007, and sixteen metres high.",
 "ohey": "The trunk is 4.50 metres round.",
 "franchimont": "It is 24 metres tall.",
 "laneffe": "Both are small-leaved limes, about 27 metres tall.",
 "crupet": "It is 4.27 metres round and only eleven metres high.",
 "haut-le-wastia": "It is 26 metres tall, and somebody took a photograph of it as early as 1900.",
 "hamois": "It was 3.42 metres round in 1999.",
 "hastiere": "It was last measured in 2013.",
 "presgaux": "A photograph of 1900 shows it already.",
 "stambruges": "It is an ordinary oak of 24 metres."
}
for k, v in {'chimay': ' It has been protected since 1986.', 'feluy': ' The lime is hollow.', 'seraing': ' The site around it is protected.', 'limbourg': ' It is 20 metres tall.', 'tournai': ' It is 19 metres tall.', 'waimes': ' It is a small-leaved lime.', 'fosse-sur-salm': ' It is only eight metres high.', 'clavier': ' The numbers he wrote down are still in the register today.', 'anthisnes': ' It is 4.63 metres round.', 'oizy': ' A road passes right beside them.', 'ohey': ' It is on the register as a common lime.', 'franchimont': ' It is a large-leaved lime with a wide crown.', 'crupet': ' It is a large-leaved lime.', 'haut-le-wastia': ' It was 5.47 metres round in 2007, the last time it was measured.', 'hamois': ' The road is quiet and open on both sides.', 'hastiere': ' The church and its cemetery are beside the road.'}.items(): X[k] += v
PRE = dict(zip("enghien morlanwelz sivry-rance viroinval chimay feluy liege seraing limbourg chaudfontaine tournai lasne jodoigne verlaine rahier warsage waimes fosse-sur-salm soumagne clavier anthisnes grace-hollogne sippenaeken sarolay nisramont rendeux oizy furnaux fenffe mohiville ohey franchimont laneffe crupet haut-le-wastia hamois hastiere presgaux stambruges".split(),
               "egh mrw svr vrv cmy flu lgb srg lmx chf tnx lsx jdg vrl rhr wsx wms fss smg clx anx grh spx sly nsr rdx oiz fnx fnf mhv ohy frx lnf crp hlx hmo hsx pgx sbx".split()))
ADR = {"egh_001": "Avenue Elisabeth", "egh_002": "Avenue du Vieux Cèdre", "mrw_001": "Parc de Mariemont, Rue du Parc", "svr_001": "Bois Massart, Rue de la Fagne", "vrv_001": "Rue de Oignies, Le Mesnil", "cmy_001": "Route de Salles, Bailièvre", "flu_001": "Square du Centenaire", "flu_002": "Square du Centenaire", "lgb_001": "Jardin botanique, Rue Louvrex", "srg_001": "Cour du Val, Val Saint-Lambert", "lmx_001": "Place Saint-Georges", "chf_001": "Avenue des Thermes", "tnx_001": "Square Marie-Louise", "lsx_001": "Chemin de la Chapelle Robert", "jdg_001": "Rue de Sclimpré, Sart-Mélin", "vrl_001": "Rue Tilleul del Motte, Bodegnée", "rhr_001": "Église Saint-Paul", "wsx_001": "Chemin du Sart", "wms_001": "Walk", "fss_001": "Saint-Jacques", "smg_001": "Rue du Thier, Évegnée", "smg_002": "Rue Champs de Tignée, Tignée", "clx_001": "Rue de Pair, Pair", "anx_001": "Les Floxhes", "grh_001": "Rue du Vieux Chêne", "spx_001": "Rue de Beusdael", "sly_001": "Rue de Sarolay", "nsr_001": "Croix Saint-Martin", "rdx_001": "Bois des Fanges, Gênes", "oiz_001": "Rue de la Chapelle", "fnx_001": "Rue du Gros Tilleul", "fnf_001": "Fenffe, near Ciergnon", "mhv_001": "Rue de Scy", "ohy_001": "Rue du Tilleul", "frx_001": "Rue de Franchimont", "lnf_001": "Rue Saint-Marcoux", "crp_001": "Rue Jassogne", "hlx_001": "Place des Français", "hmo_001": "Rue Pire Fosse", "hsx_001": "Rue Moussia, Hastière-par-delà", "pgx_001": "Place Notre-Dame de Messine", "sbx_001": "Rue du Grippet"}
MEAS = "https://geoservices.wallonie.be/arcgis/rest/services/IMAGERIE/ORTHO_2026_PRINTEMPS/MapServer"
out, count = [], {}
for x in T:
    a, g = F[x["oid"]]["attributes"], F[x["oid"]]["geometry"]
    count[x["slug"]] = n = count.get(x["slug"], 0) + 1
    d1, d2 = x["pin"]
    if d1 > 40: lat, lon = d1, d2
    else: lat, lon = g["y"] + d2 / 111320, g["x"] + d1 / (111320 * math.cos(math.radians(g["y"])))
    city = P[x["slug"]][0]
    e = {"id": "%s_%03d" % (PRE[x["slug"]], n), "slug": x["slug"], "name": x["name"], "species": SP[x["sp"]], "girth_cm": a["CIRC"], "height_m": a["H"],
         "location": {"address": ADR["%s_%03d" % (PRE[x["slug"]], n)] + ", " + city, "latitude": round(lat, 6), "longitude": round(lon, 6), "neighbourhood": city},
         "story": x["story"], "how_to_recognise": x["rec"], "access": x["access"], "verified_sources": [URL % x["oid"], MEAS] + x["src"],
         "official_register": {"name": "Arbres et haies remarquables de Wallonie (AHREM)", "url": URL % x["oid"]},
         "location_precision": "approximate" if x["site"] else "confirmed", "pin_source": x["note"] or (SITE if x["site"] else A26),
         "verify_notes": "AHREM site %s, tree %s, last measured %s. DOMAINE %s. Alive: crown on the region's aerial photographs of 2023 and spring 2026; no visit and no recent photograph from the ground found (2026-12-29)." % (a["SITEAR"], a["AR"], a["ANOBS"], a["DOMAINE"])}
    if x["sp"] == "copper": e["verify_notes"] += " The purple leaves show on the 2023 aerial photograph."
    if x["site"]: e["location_site"] = {"name": x["site"], "radius_m": 40}
    if x["age"]: e.update(age_estimate=x["age"][0], age_min=x["age"][1], age_max=x["age"][2], age_basis="source")
    out.append(e)
W = lambda s: len(s.split())
places = {}
bad = []
for slug, (city, intro, ctx, fam) in P.items():
    ts = [e for e in out if e["slug"] == slug]; h = ts[0]
    intro = " ".join((intro + " " + X[slug]).split()); ctx = " ".join((ctx + " " + SPT[fam] + " " + REG).split())
    old = max(ts, key=lambda e: e.get("age_min") or 0)
    f = "%.2f metres round" % (h["girth_cm"] / 100)
    nm = h["name"] if h["name"].startswith(("Le ", "L'")) else h["name"][0].lower() + h["name"][1:]
    md = "%s, near %s in Wallonia, Belgium: %s, with its place on the map and how to see it." % (h["name"], city, f)
    if city in h["name"]: md = "%s in Wallonia, Belgium: %s, with its place on the map and how to see it." % (h["name"], f)
    places[slug] = {"city": city, "country": "Belgium", "status": "needs_curation", "intro": intro, "meta_description": md, "question_meta": md,
        "question_answer": "The tree to see in %s is %s, a trunk %s on Wallonia's list of remarkable trees." % (city, nm, f), "question_context": ctx,
        "faq": [{"q": "Can I visit %s?" % nm, "a": h["access"]}, {"q": "How thick is %s?" % nm, "a": "It was %s when Wallonia's register last measured it, in %d." % (f, F[[x for x in T if x["slug"] == slug][0]["oid"]]["attributes"]["ANOBS"])}],
        "hero_tree_id": h["id"], "oldest_tree_id": old["id"]}
    if not 60 <= W(intro) <= 100: bad.append((slug, "intro", W(intro)))
    if not 150 <= W(ctx) <= 200: bad.append((slug, "context", W(ctx)))
    if len(md) > 155: bad.append((slug, "meta", len(md)))
for e in out:
    if len(e["how_to_recognise"]) >= 240: bad.append((e["id"], "rec", len(e["how_to_recognise"])))
    if W(e["story"]) > 80: bad.append((e["id"], "story", W(e["story"])))
import os
R = os.path.dirname(os.path.abspath(__file__))
for n, d in (("trees", out), ("places", places)):
    with open(os.path.join(R, "wallonia-dec29-%s.json" % n), "w", encoding="utf-8") as fh: json.dump(d, fh, ensure_ascii=False, indent=1); fh.write("\n")
print(len(out), len(places), "PROBLEMS", bad)
