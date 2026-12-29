"""Tree names in nine languages for the 2026-12-29 Murcia pick, from the (kind, proper) pairs in murcia-dec29-source.py."""
import os, runpy
L = ("nl", "de", "fr", "es", "it", "pt", "ja", "ko")
K = {
 "juniper": ("Spaanse jeneverbes", "Der Spanische Wacholder", "Le genévrier thurifère", "La sabina albar", "Il ginepro spagnolo", "O zimbro-espanhol", "スペインビャクシン", "스페인향나무"),
 "phoenicea": ("Fenicische jeneverbes", "Der Phönizische Wacholder", "Le genévrier de Phénicie", "La sabina mora", "Il ginepro fenicio", "A sabina-das-praias", "フェニキアビャクシン", "페니키아향나무"),
 "oxycedrus": ("stekelige jeneverbes", "Der Stechwacholder", "Le genévrier cade", "El enebro", "Il ginepro rosso", "O zimbro-bravo", "ケードネズ", "케이드향나무"),
 "holm": ("steeneik", "Die Steineiche", "Le chêne vert", "La carrasca", "Il leccio", "A azinheira", "セイヨウヒイラギガシ", "털가시나무"),
 "faginea": ("Portugese eik", "Die Portugiesische Eiche", "Le chêne du Portugal", "El quejigo", "La quercia portoghese", "O carvalho-português", "ポルトガルガシ", "포르투갈참나무"),
 "olive": ("olijfboom", "Der Olivenbaum", "L'olivier", "La olivera", "L'olivo", "A oliveira", "オリーブ", "올리브나무"),
 "walnut": ("walnoot", "Der Walnussbaum", "Le noyer", "La noguera", "Il noce", "A nogueira", "クルミの木", "호두나무"),
 "mastic": ("mastiekboom", "Der Mastixbaum", "Le lentisque", "El lentisco", "Il lentisco", "A aroeira", "マスティックの木", "매스틱나무"),
 "ash": ("smalbladige es", "Die Schmalblättrige Esche", "Le frêne", "El fresno", "Il frassino", "O freixo", "ホソバトネリコ", "좁은잎물푸레나무"),
 "hackberry": ("netelboom", "Der Zürgelbaum", "Le micocoulier", "El latonero", "Il bagolaro", "O lódão", "ヨーロッパエノキ", "남유럽팽나무"),
 "pine": ("aleppoden", "Die Aleppo-Kiefer", "Le pin d'Alep", "El pino", "Il pino d'Aleppo", "O pinheiro-de-alepo", "アレッポマツ", "알레포소나무"),
 "stonepine": ("parasolden", "Die Pinie", "Le pin parasol", "El pino piñonero", "Il pino domestico", "O pinheiro-manso", "イタリアカサマツ", "우산소나무"),
 "poplar": ("zwarte populier", "Die Schwarzpappel", "Le peuplier noir", "El chopo", "Il pioppo nero", "O choupo-negro", "クロポプラ", "유럽흑포플러"),
 "whitepoplar": ("witte abeel", "Die Silberpappel", "Le peuplier blanc", "El álamo", "Il pioppo bianco", "O choupo-branco", "ウラジロハコヤナギ", "은백양"),
 "eucalyptus": ("eucalyptus", "Der Eukalyptus", "L'eucalyptus", "El eucalipto", "L'eucalipto", "O eucalipto", "ユーカリ", "유칼립투스"),
 "elm": ("iep", "Die Ulme", "L'orme", "El olmo", "L'olmo", "O ulmeiro", "ニレ", "느릅나무"),
 "strawberry": ("aardbeiboom", "Der Erdbeerbaum", "L'arbousier", "El madroño", "Il corbezzolo", "O medronheiro", "イチゴノキ", "아르부투스"),
 "plane": ("plataan", "Die Platane", "Le platane", "El plátano", "Il platano", "O plátano", "プラタナス", "플라타너스"),
 "tamarisk": ("tamarisk", "Die Tamariske", "Le tamaris", "El taray", "La tamerice", "A tamargueira", "ギョリュウ", "위성류"),
 "sandarac": ("cipres van Cartagena", "Die Cartagena-Zypresse", "Le cyprès de Carthagène", "El ciprés de Cartagena", "Il cipresso di Cartagena", "O cipreste-de-cartagena", "カクミヒバ", "산다락나무"),
 "carob": ("johannesbroodboom", "Der Johannisbrotbaum", "Le caroubier", "El garrofero", "Il carrubo", "A alfarrobeira", "イナゴマメの木", "캐럽나무"),
 "almond": ("amandelboom", "Der Mandelbaum", "L'amandier", "El almendro", "Il mandorlo", "A amendoeira", "アーモンドの木", "아몬드나무"),
 "fig": ("moretonbayvijg", "Die Großblättrige Feige", "Le figuier de la baie de Moreton", "El ficus", "Il ficus", "A figueira-da-austrália", "モートンベイイチジク", "모턴베이무화과나무"),
}
P = {  # proper name: Japanese, Korean
 "Bancales Llanos": ("バンカレス・リャノス", "반칼레스 야노스"), "Martín Herrero": ("マルティン・エレロ", "마르틴 에레로"),
 "La Molata": ("ラ・モラタ", "라 몰라타"), "El Servalejo": ("エル・セルバレホ", "엘 세르발레호"), "El Instituto": ("エル・インスティトゥート", "엘 인스티투토"),
 "Casa Zoya": ("カサ・ソヤ", "카사 소야"), "Cañada del Gallego": ("カニャーダ・デル・ガジェゴ", "카냐다 델 가예고"), "Priego": ("プリエゴ", "프리에고"),
 "Cañada de la Cruz": ("カニャーダ・デ・ラ・クルス", "카냐다 데 라 크루스"), "Las Fuentes del Marqués": ("ラス・フエンテス・デル・マルケス", "라스 푸엔테스 델 마르케스"),
 "Cueva de los Negros": ("クエバ・デ・ロス・ネグロス", "쿠에바 데 로스 네그로스"), "La Encarnación": ("ラ・エンカルナシオン", "라 엔카르나시온"),
 "Hoya Quemada": ("オヤ・ケマダ", "오야 케마다"), "Archivel": ("アルチベル", "아르치벨"), "Ruipérez": ("ルイペレス", "루이페레스"), "La Atalaya": ("ラ・アタラヤ", "라 아탈라야"),
 "Santuario de la Esperanza": ("エスペランサ聖所", "에스페란사 성소"), "Maripinar": ("マリピナル", "마리피나르"), "El Madroñal": ("エル・マドロニャル", "엘 마드로냘"),
 "Casa de los Pozos": ("カサ・デ・ロス・ポソス", "카사 데 로스 포소스"), "Juan Marcos": ("フアン・マルコス", "후안 마르코스"), "Las Coberteras": ("ラス・コベルテラス", "라스 코베르테라스"),
 "Blanca": ("ブランカ", "블랑카"), "La Molineta": ("ラ・モリネタ", "라 몰리네타"), "Puente de Archena": ("アルチェナの橋", "아르체나 다리"),
 "La Cueva": ("ラ・クエバ", "라 쿠에바"), "Río Mula": ("ムラ川", "물라강"), "Huerta Espuña": ("ウエルタ・エスプーニャ", "우에르타 에스푸냐"), "Malvariche": ("マルバリチェ", "말바리체"),
 "Las Lentejas": ("ラス・レンテハス", "라스 렌테하스"), "Viguegicos": ("ビゲヒコス", "비게히코스"), "Casa de Peseta": ("カサ・デ・ペセタ", "카사 데 페세타"), "El Hortillo": ("エル・オルティーヨ", "엘 오르티요"),
 "El Talayón": ("エル・タラヨン", "엘 탈라욘"), "Cuesta de Gos": ("クエスタ・デ・ゴス", "쿠에스타 데 고스"), "Plaza Santo Domingo": ("サント・ドミンゴ広場", "산토도밍고 광장"),
 "Estación de Murcia": ("ムルシア駅", "무르시아역"), "Floridablanca": ("フロリダブランカ庭園", "플로리다블랑카 정원"), "Churra": ("チューラ", "추라"), "Mayayo": ("マヤヨ", "마야요"),
 "La Murta": ("ラ・ムルタ", "라 무르타"), "Galifa": ("ガリファ", "갈리파"), "El Vivero": ("苗圃", "묘목장"), "Zurca": ("スルカ", "수르카"),
}
O = {
 "friendship": ("De olijfboom van de vriendschap", "Der Olivenbaum der Freundschaft", "L'olivier de l'amitié", "El Olivo de la Amistad", "L'olivo dell'amicizia", "A oliveira da amizade", "友情のオリーブ", "우정의 올리브나무"),
 "ghosts": ("De olijfboom van de spoken", "Der Olivenbaum der Gespenster", "L'olivier des fantômes", "La Olivera de los Fantasmas", "L'olivo dei fantasmi", "A oliveira dos fantasmas", "幽霊のオリーブ", "유령의 올리브나무"),
 "fat": ("De Olivera Gorda", "Die Olivera Gorda", "L'Olivera Gorda", "La Olivera Gorda", "L'Olivera Gorda", "A Olivera Gorda", "オリベラ・ゴルダ", "올리베라 고르다"),
 "eagles": ("De den van de adelaars", "Die Kiefer der Adler", "Le pin des aigles", "El Pino de las Águilas", "Il pino delle aquile", "O pinheiro das águias", "ワシの松", "독수리 소나무"),
 "pass": ("De den van de bergpas", "Die Kiefer am Pass", "Le pin du col", "El Pino del Puerto", "Il pino del valico", "O pinheiro do passo", "峠の松", "고갯길 소나무"),
 "fatplane": ("De dikke plataan van Avilés", "Die dicke Platane von Avilés", "Le gros platane d'Avilés", "El Plátano Gordo de Avilés", "Il grande platano di Avilés", "O plátano gordo de Avilés", "アビレスの大プラタナス", "아빌레스의 큰 플라타너스"),
}
SPECIAL = {
 ("poplar", "El Hortillo"): ("De Italiaanse populier van El Hortillo", "Die Pyramidenpappel von El Hortillo", "Le peuplier d'Italie d'El Hortillo", "El chopo del Hortillo", "Il pioppo cipressino di El Hortillo", "O choupo-lombardo de El Hortillo", "エル・オルティーヨのイタリアポプラ", "엘 오르티요의 이탈리아포플러"),
 ("juniper", "Martín Herrero"): ("De jeneverbes Martín Herrero", "Der Wacholder Martín Herrero", "Le genévrier Martín Herrero", "La Sabina de Martín Herrero", "Il ginepro Martín Herrero", "O zimbro Martín Herrero", "マルティン・エレロのビャクシン", "마르틴 에레로 향나무"),
 ("sandarac", "El Vivero"): ("De cipres van Cartagena bij de kwekerij", "Die Cartagena-Zypresse der Baumschule", "Le cyprès de Carthagène de la pépinière", "El ciprés de Cartagena del Vivero", "Il cipresso di Cartagena del vivaio", "O cipreste-de-cartagena do viveiro", "苗圃のカクミヒバ", "묘목장의 산다락나무"),
 ("olive", "El Instituto"): ("De olijfboom bij het Instituto", "Der Olivenbaum am Instituto", "L'olivier de l'Instituto", "La Olivera del Instituto", "L'olivo dell'Instituto", "A oliveira do Instituto", "インスティトゥートのオリーブ", "인스티투토의 올리브나무"),
 ("whitepoplar", "Santuario de la Esperanza"): ("De witte abeel bij het Santuario de la Esperanza", "Die Silberpappel am Santuario de la Esperanza", "Le peuplier blanc du Santuario de la Esperanza", "El álamo del Santuario de la Esperanza", "Il pioppo bianco del Santuario de la Esperanza", "O choupo-branco do Santuario de la Esperanza", "エスペランサ聖所のウラジロハコヤナギ", "에스페란사 성소의 은백양"),
 ("plane", "Puente de Archena"): ("De plataan bij de brug van Archena", "Die Platane an der Brücke von Archena", "Le platane du pont d'Archena", "El Plátano del Puente de Archena", "Il platano del ponte di Archena", "O plátano da ponte de Archena", "アルチェナの橋のプラタナス", "아르체나 다리의 플라타너스"),
 ("tamarisk", "Río Mula"): ("De tamarisk aan de Río Mula", "Die Tamariske am Río Mula", "Le tamaris du Río Mula", "El taray del río Mula", "La tamerice del Río Mula", "A tamargueira do Río Mula", "ムラ川のギョリュウ", "물라강의 위성류"),
 ("sandarac", "Huerta Espuña"): ("De cipres van Cartagena in Huerta Espuña", "Die Cartagena-Zypresse in Huerta Espuña", "Le cyprès de Carthagène à Huerta Espuña", "La Sabina de Huerta Espuña", "Il cipresso di Cartagena a Huerta Espuña", "O cipreste-de-cartagena em Huerta Espuña", "ウエルタ・エスプーニャのカクミヒバ", "우에르타 에스푸냐의 산다락나무"),
 ("fig", "Plaza Santo Domingo"): ("De vijgenboom van de Plaza Santo Domingo", "Der Feigenbaum der Plaza Santo Domingo", "Le figuier de la Plaza Santo Domingo", "El ficus de la plaza de Santo Domingo", "Il ficus di Plaza Santo Domingo", "A figueira da Plaza Santo Domingo", "サント・ドミンゴ広場のモートンベイイチジク", "산토도밍고 광장의 모턴베이무화과나무"),
 ("eucalyptus", "Estación de Murcia"): ("De eucalyptus bij het station van Murcia", "Der Eukalyptus am Bahnhof von Murcia", "L'eucalyptus de la gare de Murcie", "El Eucalipto de la Estación de Murcia", "L'eucalipto della stazione di Murcia", "O eucalipto da estação de Múrcia", "ムルシア駅のユーカリ", "무르시아역의 유칼립투스"),
 ("plane", "Floridablanca"): ("De plataan in de Jardín de Floridablanca", "Die Platane im Jardín de Floridablanca", "Le platane du Jardín de Floridablanca", "El Plátano del Jardín de Floridablanca", "Il platano del Jardín de Floridablanca", "O plátano do Jardín de Floridablanca", "フロリダブランカ庭園のプラタナス", "플로리다블랑카 정원의 플라타너스"),
}


def one(kind, proper):
    if proper is None or kind in O:
        return O[kind]
    if (kind, proper) in SPECIAL:
        return SPECIAL[(kind, proper)]
    k, (ja, ko), v = K[kind], P[proper], proper[0] in "AEIOU"
    es = "de " + proper
    if proper.startswith("El "):
        es = "del " + proper[3:]
    elif proper.startswith(("La ", "Las ")) or proper.split()[0] in ("Cueva", "Cuesta", "Cañada", "Casa"):
        es = "de " + proper[0].upper() + proper[1:]
    return ("De %s van %s" % (k[0], proper), "%s von %s" % (k[1], proper), "%s %s%s" % (k[2], "d'" if v else "de ", proper),
            "%s %s" % (k[3], es), "%s di %s" % (k[4], proper), "%s de %s" % (k[5], proper), ja + "の" + k[6], ko + "의 " + k[7])


def titles():
    T = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "murcia-dec29-source.py"))["T"]
    out = {"en": {r[0]: r[4] for r in T}}
    for i, l in enumerate(L):
        out[l] = {r[0]: one(*r[5])[i] for r in T}
    return out


if __name__ == "__main__":
    t = titles()
    for k in t["en"]:
        print(k, " | ".join(t[l][k] for l in ("en",) + L))
