# The titles of the 2026-12-29 Haut-Rhin run, one line per tree, in the order of IDS.
IDS = """cmj_001 cmj_002 cmj_003 cmj_004 rbv_001 rbv_002 rbv_003 rbv_004 rbv_005 kay_001 kay_002 kay_003 kay_004 kay_005
mst_001 mst_002 mst_003 gbw_001 gbw_002 gbw_003 gbw_004 gbw_005 tha_001 tha_002 tha_003 tha_004 tha_005 tha_006
mlh_001 mlh_002 mlh_003 mlh_004 mlh_005 atk_001 atk_002 atk_003 ftt_001 ftt_002 ftt_003 ftt_004 ftt_005 ftt_006""".split()

RAW = {
"en": """The Judas Tree of Colmar|The Gros Chêne of the Niederwald|The Plane of the Square Méquillet|The Weeping Beech of Colmar
The Bergheim Lime|The Prince Imperial's Sequoia|The Giant Douglas Fir of Ribeauvillé|The Kutzig Buech Beech|The Service Tree of Riquewihr
The Lime of Kientzheim|The Sequoia of Lapoutroie|The Sequoia of Orbey|The Lime of Creux d'Argent|The Twisted Beech of Ammerschwihr
The Four-Trunked Chestnut of Griesbach|The Chêne Millet|The Mountain Beech of Mittlach
The Douglas Fir of La Rolle|The Pasture Beech of Linthal|The Planes of Issenheim|The Bald Cypress of Hartmannswiller|The Sycamore of the Molkenrain
The Poplar of the Witches' Tower|The Six-Trunked Oak of Thann|The Elm of Wesserling|The White Pine of Wesserling|The Silver Fir of Oderen|The Beech of the Lochberg
The Planes of the Commandery at Rixheim|The Plane of Lutterbach|The Big Oak of Pfastatt|The Oak of Saint Louis|The Chapel Lime of Dietwiller
The Oak of Hirtzbach|The Oak of Saint-Ulrich|The Pollard Willow of Tagsdorf
The Napoleon Oak of Sondersdorf|The Oak of Morimont|The Beech of Les Ebourbettes|The Great Larch of Durmenach|The Pear Tree of Muespach|The Tafelbaum of Stetten""",
"nl": """De judasboom van Colmar|De Gros Chêne van het Niederwald|De plataan van de Square Méquillet|De treurbeuk van Colmar
De linde van Bergheim|De sequoia van de keizerlijke prins|De reuzendouglas van Ribeauvillé|De beuk Kutzig Buech|De peervormige lijsterbes van Riquewihr
De linde van Kientzheim|De sequoia van Lapoutroie|De sequoia van Orbey|De linde van Creux d'Argent|De gedraaide beuk van Ammerschwihr
De vierstammige kastanje van Griesbach|De Chêne Millet|De bergbeuk van Mittlach
De douglas van La Rolle|De weidebeuk van Linthal|De platanen van Issenheim|De moerascipres van Hartmannswiller|De esdoorn van de Molkenrain
De populier van de Heksentoren|De zesstammige eik van Thann|De iep van Wesserling|De weymouthden van Wesserling|De zilverspar van Oderen|De beuk van de Lochberg
De platanen van de commanderij in Rixheim|De plataan van Lutterbach|De dikke eik van Pfastatt|De eik van de heilige Lodewijk|De kapellinde van Dietwiller
De eik van Hirtzbach|De eik van Saint-Ulrich|De knotwilg van Tagsdorf
De Napoleonseik van Sondersdorf|De eik van Morimont|De beuk van Les Ebourbettes|De grote lariks van Durmenach|De perenboom van Muespach|De Tafelbaum van Stetten""",
"de": """Der Judasbaum von Colmar|Der Gros Chêne im Niederwald|Die Platane am Square Méquillet|Die Trauerbuche von Colmar
Die Linde von Bergheim|Der Mammutbaum des kaiserlichen Prinzen|Die Riesendouglasie von Ribeauvillé|Die Kutzig Buech|Der Speierling von Riquewihr
Die Linde von Kientzheim|Der Mammutbaum von Lapoutroie|Der Mammutbaum von Orbey|Die Linde von Creux d'Argent|Die Drehbuche von Ammerschwihr
Die vierstämmige Kastanie von Griesbach|Der Chêne Millet|Die Bergbuche von Mittlach
Die Douglasie von La Rolle|Die Weidbuche von Linthal|Die Platanen von Issenheim|Die Sumpfzypresse von Hartmannswiller|Der Bergahorn am Molkenrain
Die Pappel am Hexenturm|Die sechsstämmige Eiche von Thann|Die Ulme von Wesserling|Die Weymouthkiefer von Wesserling|Die Weißtanne von Oderen|Die Buche am Lochberg
Die Platanen der Kommende in Rixheim|Die Platane von Lutterbach|Die dicke Eiche von Pfastatt|Die Sankt-Ludwigs-Eiche|Die Kapellenlinde von Dietwiller
Die Eiche von Hirtzbach|Die Eiche von Saint-Ulrich|Die Kopfweide von Tagsdorf
Die Napoleonseiche von Sondersdorf|Die Eiche von Morimont|Die Buche von Les Ebourbettes|Die große Lärche von Durmenach|Der Birnbaum von Muespach|Der Tafelbaum von Stetten""",
"fr": """L'arbre de Judée de Colmar|Le Gros Chêne du Niederwald|Le platane du square Méquillet|Le hêtre pleureur de Colmar
Le tilleul de Bergheim|Le séquoia du Prince impérial|Le douglas géant de Ribeauvillé|Le hêtre Kutzig Buech|Le cormier de Riquewihr
Le tilleul de Kientzheim|Le séquoia de Lapoutroie|Le séquoia d'Orbey|Le tilleul du Creux d'Argent|Le hêtre vrillé d'Ammerschwihr
Le châtaignier à quatre troncs de Griesbach|Le Chêne Millet|Le hêtre de montagne de Mittlach
Le douglas de la Rolle|Le hêtre de pâturage de Linthal|Les platanes d'Issenheim|Le cyprès chauve de Hartmannswiller|L'érable du Molkenrain
Le peuplier de la tour des Sorcières|Le chêne à six troncs de Thann|L'orme de Wesserling|Le pin de Weymouth de Wesserling|Le sapin d'Oderen|Le hêtre du Lochberg
Les platanes de la Commanderie de Rixheim|Le platane de Lutterbach|Le Gros Chêne de Pfastatt|Le chêne de Saint-Louis|Le tilleul de la chapelle de Dietwiller
Le chêne de Hirtzbach|Le chêne de Saint-Ulrich|Le saule têtard de Tagsdorf
Le chêne Napoléon de Sondersdorf|Le chêne du Morimont|Le hêtre des Ebourbettes|Le grand mélèze de Durmenach|Le poirier de Muespach|Le Tafelbaum de Stetten""",
"es": """El árbol de Judas de Colmar|El Gros Chêne del Niederwald|El plátano de la plaza Méquillet|El haya llorona de Colmar
El tilo de Bergheim|La secuoya del Príncipe Imperial|El abeto de Douglas gigante de Ribeauvillé|El haya Kutzig Buech|El serbal común de Riquewihr
El tilo de Kientzheim|La secuoya de Lapoutroie|La secuoya de Orbey|El tilo de Creux d'Argent|El haya retorcida de Ammerschwihr
El castaño de cuatro troncos de Griesbach|El Chêne Millet|El haya de montaña de Mittlach
El abeto de Douglas de La Rolle|El haya de los pastos de Linthal|Los plátanos de Issenheim|El ciprés calvo de Hartmannswiller|El arce del Molkenrain
El chopo de la Torre de las Brujas|El roble de seis troncos de Thann|El olmo de Wesserling|El pino blanco de Wesserling|El abeto de Oderen|El haya del Lochberg
Los plátanos de la Encomienda de Rixheim|El plátano de Lutterbach|El gran roble de Pfastatt|El roble de San Luis|El tilo de la capilla de Dietwiller
El roble de Hirtzbach|El roble de Saint-Ulrich|El sauce desmochado de Tagsdorf
El roble de Napoleón de Sondersdorf|El roble de Morimont|El haya de Les Ebourbettes|El gran alerce de Durmenach|El peral de Muespach|El Tafelbaum de Stetten""",
"it": """L'albero di Giuda di Colmar|Il Gros Chêne del Niederwald|Il platano dello Square Méquillet|Il faggio piangente di Colmar
Il tiglio di Bergheim|La sequoia del Principe Imperiale|La douglasia gigante di Ribeauvillé|Il faggio Kutzig Buech|Il sorbo domestico di Riquewihr
Il tiglio di Kientzheim|La sequoia di Lapoutroie|La sequoia di Orbey|Il tiglio di Creux d'Argent|Il faggio ritorto di Ammerschwihr
Il castagno dai quattro tronchi di Griesbach|Lo Chêne Millet|Il faggio di montagna di Mittlach
La douglasia di La Rolle|Il faggio dei pascoli di Linthal|I platani di Issenheim|Il cipresso calvo di Hartmannswiller|L'acero del Molkenrain
Il pioppo della Torre delle Streghe|La quercia dai sei tronchi di Thann|L'olmo di Wesserling|Il pino strobo di Wesserling|L'abete bianco di Oderen|Il faggio del Lochberg
I platani della Commenda di Rixheim|Il platano di Lutterbach|La grande quercia di Pfastatt|La quercia di San Luigi|Il tiglio della cappella di Dietwiller
La quercia di Hirtzbach|La quercia di Saint-Ulrich|Il salice capitozzato di Tagsdorf
La quercia di Napoleone di Sondersdorf|La quercia di Morimont|Il faggio di Les Ebourbettes|Il grande larice di Durmenach|Il pero di Muespach|Il Tafelbaum di Stetten""",
"pt": """A árvore-de-judas de Colmar|O Gros Chêne do Niederwald|O plátano da praça Méquillet|A faia-chorona de Colmar
A tília de Bergheim|A sequoia do Príncipe Imperial|O abeto-de-douglas gigante de Ribeauvillé|A faia Kutzig Buech|A sorveira de Riquewihr
A tília de Kientzheim|A sequoia de Lapoutroie|A sequoia de Orbey|A tília de Creux d'Argent|A faia retorcida de Ammerschwihr
O castanheiro de quatro troncos de Griesbach|O Chêne Millet|A faia de montanha de Mittlach
O abeto-de-douglas de La Rolle|A faia dos pastos de Linthal|Os plátanos de Issenheim|O cipreste-calvo de Hartmannswiller|O bordo do Molkenrain
O choupo da Torre das Bruxas|O carvalho de seis troncos de Thann|O ulmeiro de Wesserling|O pinheiro-branco de Wesserling|O abeto de Oderen|A faia do Lochberg
Os plátanos da Comenda de Rixheim|O plátano de Lutterbach|O grande carvalho de Pfastatt|O carvalho de São Luís|A tília da capela de Dietwiller
O carvalho de Hirtzbach|O carvalho de Saint-Ulrich|O salgueiro podado de Tagsdorf
O carvalho de Napoleão de Sondersdorf|O carvalho de Morimont|A faia de Les Ebourbettes|O grande lariço de Durmenach|A pereira de Muespach|O Tafelbaum de Stetten""",
"ja": """コルマールのセイヨウハナズオウ|ニーデルヴァルトのグロ・シェーヌ|メキエ広場のプラタナス|コルマールのシダレブナ
ベルクハイムの菩提樹|皇太子のセコイア|リボヴィレの巨大ダグラスファー|クッツィヒ・ブエヒのブナ|リクヴィルのナナカマド
キーンツハイムの菩提樹|ラプトロワのセコイア|オルベのセコイア|クルー・ダルジャンの菩提樹|アンメルシュヴィルのねじれブナ
グリースバッハの四本幹のクリ|シェーヌ・ミレ|ミットラックの山のブナ
ラ・ロルのダグラスファー|リンタルの牧場のブナ|イッセンハイムのプラタナス|アルトマンスヴィレールのラクウショウ|モルケンラインのカエデ
魔女の塔のポプラ|タンの六本幹のオーク|ヴェッセルリングのニレ|ヴェッセルリングのストローブマツ|オードランのモミ|ロッホベルクのブナ
リクスハイム騎士団領のプラタナス|リュッテルバッハのプラタナス|プファスタットの大オーク|聖ルイのオーク|ディートヴィレール礼拝堂の菩提樹
イルツバッハのオーク|サン＝チュルリックのオーク|タグスドルフの刈り込みヤナギ
ゾンデルスドルフのナポレオンのオーク|モリモンのオーク|エブルベットのブナ|デュルメナックの大カラマツ|ミュスパックの梨の木|シュテッテンのターフェルバウム""",
"ko": """콜마르의 유다나무|니더발트의 그로 셴|메키예 광장의 플라타너스|콜마르의 처진너도밤나무
베르크하임의 피나무|황태자의 세쿼이아|리보빌레의 거대한 미송|쿠치히 부에흐 너도밤나무|리크비르의 마가목
킨츠하임의 피나무|라푸트루아의 세쿼이아|오르베의 세쿼이아|크뢰 다르장의 피나무|아메르슈비르의 뒤틀린 너도밤나무
그리스바흐의 네 줄기 밤나무|셴 미예|미틀라크의 산 너도밤나무
라 롤의 미송|린탈의 목장 너도밤나무|이센하임의 플라타너스|아르트만스빌레르의 낙우송|몰켄라인의 단풍나무
마녀의 탑 포플러|탄의 여섯 줄기 참나무|베세를링의 느릅나무|베세를링의 스트로브잣나무|오드랑의 전나무|로흐베르크의 너도밤나무
릭스하임 기사단 영지의 플라타너스|뤼테르바흐의 플라타너스|파스타트의 큰 참나무|성왕 루이의 참나무|디트빌레르 예배당의 피나무
이르츠바흐의 참나무|생튈리크의 참나무|타그스도르프의 버드나무
존더스도르프의 나폴레옹 참나무|모리몽의 참나무|에부르베트의 너도밤나무|뒤르메나크의 큰 낙엽송|뮈스파크의 배나무|슈테텐의 타펠바움""",
}


def titles():
    out = {}
    for lang, raw in RAW.items():
        names = [n.strip() for line in raw.split("\n") for n in line.split("|")]
        assert len(names) == len(IDS), (lang, len(names), len(IDS))
        out[lang] = dict(zip(IDS, names))
    return out
