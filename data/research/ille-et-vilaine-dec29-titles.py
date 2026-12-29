# The titles of the 2026-12-29 Ille-et-Vilaine run, one per tree, in the order of IDS.
IDS = """rnq_001 rnq_002 rnq_003 rnq_004 rnq_005 rnq_006 rnq_007 rnq_008 rnq_009 rnq_010 rnq_011 rnq_012 rnq_013 rnq_014 rnq_015 rnq_016
lff_001 lff_002 lff_003 lff_004 ifs_001 ifs_002 ifs_003 amj_001 ppt_001 ppt_002 plq_001 plq_002""".split()

RAW = {
"en": """The Coast Redwood of the Thabor|The Atlas Cedar of the Thabor|The Cork Oak of the Thabor|The Turkish Hazel of the Thabor|The Lebanon Cedar of the Parc Oberthür|The Bald Cypress of the Parc Oberthür|The Sequoia of the Trois-Croix|The Oak of La Prévalaye
The Holm Oak of the Parc des Tanneurs|The Lookout Cedar of Kermaria|The Copper Beech of Kermaria|The Holly of Milon|The Monterey Pine of Bruz|The Lone Oak of Gévezé|The Oak of Le Bobéril|The Chestnut of Les Hauts Ruisseaux
The Roundabout Plane of Liffré|The Calvary Lime of Ercé-près-Liffré|The Redwood of Saint-Aubin-d'Aubigné|The Cypress of Saint-Germain-sur-Ille
The Hollow Yew of Saint-Brieuc-des-Iffs|The Yew of Les Iffs|The Pear Tree of La Tréhonais|The Oak of Rocmignon|The Hindrés Oak|The Yew of Le Verger|The Breslon Oak|The Chestnut of Notre-Dame du Désert""",
"nl": """De kustsequoia van de Thabor|De atlasceder van de Thabor|De kurkeik van de Thabor|De boomhazelaar van de Thabor|De libanonceder van het Parc Oberthür|De moerascipres van het Parc Oberthür|De mammoetboom van de Trois-Croix|De eik van La Prévalaye
De steeneik van het Parc des Tanneurs|De uitkijkboom van Kermaria|De rode beuk van Kermaria|De hulst van Milon|De montereyden van Bruz|De eenzame eik van Gévezé|De eik van Le Bobéril|De kastanje van Les Hauts Ruisseaux
De plataan op de rotonde van Liffré|De linde bij de calvarie van Ercé-près-Liffré|De sequoia van Saint-Aubin-d'Aubigné|De cipres van Saint-Germain-sur-Ille
De holle taxus van Saint-Brieuc-des-Iffs|De taxus van Les Iffs|De perenboom van La Tréhonais|De eik van Rocmignon|De eik van Les Hindrés|De taxus van Le Verger|De eik van Breslon|De kastanje van Notre-Dame du Désert""",
"de": """Der Küstenmammutbaum im Thabor|Die Atlaszeder im Thabor|Die Korkeiche im Thabor|Die Baumhasel im Thabor|Die Libanonzeder im Parc Oberthür|Die Sumpfzypresse im Parc Oberthür|Der Mammutbaum von Trois-Croix|Die Eiche von La Prévalaye
Die Steineiche am Parc des Tanneurs|Der Ausguckbaum von Kermaria|Die Blutbuche von Kermaria|Die Stechpalme von Milon|Die Monterey-Kiefer von Bruz|Die einsame Eiche von Gévezé|Die Eiche von Le Bobéril|Die Kastanie von Les Hauts Ruisseaux
Die Platane im Kreisverkehr von Liffré|Die Linde am Kalvarienkreuz von Ercé-près-Liffré|Der Mammutbaum von Saint-Aubin-d'Aubigné|Die Zypresse von Saint-Germain-sur-Ille
Die hohle Eibe von Saint-Brieuc-des-Iffs|Die Eibe von Les Iffs|Der Birnbaum von La Tréhonais|Die Eiche von Rocmignon|Die Eiche von Les Hindrés|Die Eibe von Le Verger|Die Eiche von Breslon|Die Kastanie von Notre-Dame du Désert""",
"fr": """Le séquoia à feuilles d'if du Thabor|Le cèdre de l'Atlas du Thabor|Le chêne-liège du Thabor|Le noisetier de Byzance du Thabor|Le cèdre du Liban du parc Oberthür|Le cyprès chauve du parc Oberthür|Le séquoia des Trois-Croix|Le chêne de La Prévalaye
Le chêne vert du parc des Tanneurs|Le thuya vigie de Kermaria|Le hêtre pourpre de Kermaria|Le houx de Milon|Le pin de Monterey de Bruz|Le chêne solitaire de Gévezé|Le chêne du Bobéril|Le châtaignier des Hauts Ruisseaux
Le platane du rond-point de Liffré|Le tilleul du calvaire d'Ercé-près-Liffré|Le séquoia de Saint-Aubin-d'Aubigné|Le cyprès de Saint-Germain-sur-Ille
L'if creux de Saint-Brieuc-des-Iffs|L'if des Iffs|Le poirier de La Tréhonais|Le chêne de Rocmignon|Le chêne des Hindrés|L'if du Verger|Le chêne de Breslon|Le châtaignier de Notre-Dame du Désert""",
"es": """La secuoya roja del Thabor|El cedro del Atlas del Thabor|El alcornoque del Thabor|El avellano turco del Thabor|El cedro del Líbano del Parc Oberthür|El ciprés calvo del Parc Oberthür|La secuoya de Trois-Croix|El roble de La Prévalaye
La encina del Parc des Tanneurs|El árbol vigía de Kermaria|El haya roja de Kermaria|El acebo de Milon|El pino de Monterrey de Bruz|El roble solitario de Gévezé|El roble de Le Bobéril|El castaño de Les Hauts Ruisseaux
El plátano de la rotonda de Liffré|El tilo del calvario de Ercé-près-Liffré|La secuoya de Saint-Aubin-d'Aubigné|El ciprés de Saint-Germain-sur-Ille
El tejo hueco de Saint-Brieuc-des-Iffs|El tejo de Les Iffs|El peral de La Tréhonais|El roble de Rocmignon|El roble de Les Hindrés|El tejo de Le Verger|El roble de Breslon|El castaño de Notre-Dame du Désert""",
"it": """La sequoia costiera del Thabor|Il cedro dell'Atlante del Thabor|La quercia da sughero del Thabor|Il nocciolo di Costantinopoli del Thabor|Il cedro del Libano del Parc Oberthür|Il cipresso calvo del Parc Oberthür|La sequoia di Trois-Croix|La quercia di La Prévalaye
Il leccio del Parc des Tanneurs|L'albero vedetta di Kermaria|Il faggio rosso di Kermaria|L'agrifoglio di Milon|Il pino di Monterey di Bruz|La quercia solitaria di Gévezé|La quercia di Le Bobéril|Il castagno di Les Hauts Ruisseaux
Il platano della rotonda di Liffré|Il tiglio del calvario di Ercé-près-Liffré|La sequoia di Saint-Aubin-d'Aubigné|Il cipresso di Saint-Germain-sur-Ille
Il tasso cavo di Saint-Brieuc-des-Iffs|Il tasso di Les Iffs|Il pero di La Tréhonais|La quercia di Rocmignon|La quercia di Les Hindrés|Il tasso di Le Verger|La quercia di Breslon|Il castagno di Notre-Dame du Désert""",
"pt": """A sequoia-vermelha do Thabor|O cedro-do-atlas do Thabor|O sobreiro do Thabor|A aveleira-turca do Thabor|O cedro-do-líbano do Parc Oberthür|O cipreste-calvo do Parc Oberthür|A sequoia de Trois-Croix|O carvalho de La Prévalaye
A azinheira do Parc des Tanneurs|A árvore de vigia de Kermaria|A faia-púrpura de Kermaria|O azevinho de Milon|O pinheiro-de-monterey de Bruz|O carvalho solitário de Gévezé|O carvalho de Le Bobéril|O castanheiro de Les Hauts Ruisseaux
O plátano da rotunda de Liffré|A tília do calvário de Ercé-près-Liffré|A sequoia de Saint-Aubin-d'Aubigné|O cipreste de Saint-Germain-sur-Ille
O teixo oco de Saint-Brieuc-des-Iffs|O teixo de Les Iffs|A pereira de La Tréhonais|O carvalho de Rocmignon|O carvalho de Les Hindrés|O teixo de Le Verger|O carvalho de Breslon|O castanheiro de Notre-Dame du Désert""",
"ja": """タボール公園のセコイア|タボール公園のアトラスシーダー|タボール公園のコルクガシ|タボール公園のトルコハシバミ|オベルチュール公園のレバノンシーダー|オベルチュール公園のラクウショウ|トロワ・クロワのジャイアントセコイア|ラ・プレヴァレのオーク
タヌール公園のセイヨウヒイラギガシ|ケルマリアの見張りの木|ケルマリアの紫葉ブナ|ミロンのセイヨウヒイラギ|ブリュのモントレーマツ|ジェヴゼの一本オーク|ル・ボベリルのオーク|レ・オー・リュイソーのヨーロッパグリ
リフレのロータリーのプラタナス|エルセ・プレ・リフレの十字架のシナノキ|サン・トーバン・ドービニェのセコイア|サン・ジェルマン・シュル・イルのイトスギ
サン・ブリウー・デ・ジフの洞のあるイチイ|レ・ジフのイチイ|ラ・トレオネのセイヨウナシ|ロクミニョンのオーク|レ・ザンドレのオーク|ル・ヴェルジェのイチイ|ブレロンのオーク|ノートルダム・デュ・デゼールのヨーロッパグリ""",
"ko": """타보르 공원의 세쿼이아|타보르 공원의 아틀라스시더|타보르 공원의 코르크참나무|타보르 공원의 터키개암나무|오베르튀르 공원의 레바논시더|오베르튀르 공원의 낙우송|트루아크루아의 자이언트세쿼이아|라프레발레의 참나무
타뇌르 공원의 홀름참나무|케르마리아의 망루 나무|케르마리아의 자주잎너도밤나무|밀롱의 서양호랑가시나무|브뤼의 몬터레이소나무|제브제의 외딴 참나무|르보베릴의 참나무|레오뤼소의 유럽밤나무
리프레 로터리의 플라타너스|에르세프레리프레 십자가 옆 피나무|생토뱅도비녜의 세쿼이아|생제르맹쉬르일의 사이프러스
생브리외데지프의 속 빈 주목|레지프의 주목|라트레오네의 서양배나무|로크미뇽의 참나무|레쟁드레의 참나무|르베르제의 주목|브렐롱의 참나무|노트르담뒤데제르의 유럽밤나무""",
}


def titles():
    out = {}
    for lang, raw in RAW.items():
        names = [n.strip() for line in raw.splitlines() for n in line.split("|")]
        assert len(names) == len(IDS), (lang, len(names))
        out[lang] = dict(zip(IDS, names))
    return out
