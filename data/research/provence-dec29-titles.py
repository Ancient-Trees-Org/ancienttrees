# The titles of the 2026-12-29 Provence run, one line per tree, in the order of IDS.
IDS = """gap_001 gap_002 gap_003 gap_004 gap_005 gap_006 gap_007 glt_001 glt_002 glt_003 glt_004 glt_005 glt_006 glt_007 glt_008
bcx_001 bcx_002 vey_001 vey_002 vey_003 vey_004 orp_001 orp_002 orp_003 orp_004 sfm_001 sfm_002 sfm_003 lgv_001
slu_001 slu_002 slu_003 slu_004 slu_005 slu_006 slu_007 dgn_001 dgn_002 dgn_003 gxb_001 gxb_002
bnx_001 bnx_002 bnx_004 bnx_005 bnx_006 ptx_001 ptx_002 ptx_003 ptx_004 fdv_001 fdv_002 avg_001 avg_002
cpx_001 cpx_002 cpx_003 cpx_004 bln_001 atb_001 atb_002 vnc_001 mtx_001 mtx_002 sdp_001 sdp_002""".split()

RAW = {
"en": """The Ash of the Col Bayard|The Spanish Fir of Charance|The Ash of La Bâtie-Vieille|The Limes of Saint-Maurice at Valserres|The Fir of Twelve Lives at Céüze|The Beech of La Crotte|The Fir of the Cabane des Pierres
L'Éléphante, the Juniper of Saint-Crépin|The Larch of Bramousse|The Swiss Pine of the Lac Miroir|The Great Larch of Ceillac|The Larch of the Val d'Escreins|The Dancing Pine of Vars|The Larch of La Got|The Candlestick Pine of Aiguilles
The Sycamores of Briançon|The Wolf Larch of Chambran|The Sequoias of Aspres-sur-Buëch|The Maple of Clausonne|The Beech of the Col de la Souchière|The Beech of Vaunières|The Plane of Orpierre|The Lime of the Pas du Tilleul|The Cypresses of Trescléoux|The Lime of Éourres
The Sully Lime of Saint-Maurice-en-Valgodemard|The Great Chestnut of Saint-Firmin|The Upper Chestnut of Saint-Firmin|The Liberty Poplar of Les Hières
The Walnut of Notre-Dame de Lure|The Limes of Notre-Dame de Lure|The Beech on the Crest of Lure|The Beech of the Bergerie du Gros Chêne|The Maple of Saint-Michel de Bétranet|The Service Tree of Revest-du-Bion|The Wild Pear of Reillanne
The Railway Sequoia of Barrême|The Sequoias of Labouret|The Willows of Notre-Dame d'Entraigues|The Cedar of the Old Baths at Gréoux|The Cypresses of Sainte-Tulle
The Cedars of Bonnieux|The Four-Trunked Cedar of Bonnieux|The Hackberries of Goult|The Liberty Chestnut of Goult|The Pear of the Régalon Gorge
The Oak of Grambois|The Cedar of Villelaure|The Holm Oak of Cabrières-d'Aigues|The Plane of Cadenet|The Petrarch Museum Planes|The Village Plane of Fontaine-de-Vaucluse
The Roundabout Cedar of Montfavet|The White Poplar of the Barthelasse|The Plane of Serres|The Plane of Pernes-les-Fontaines|The Cypress of the Chemin de la Tarlette|The Almond of Saint-Christol
The Oak of Barry|The Hackberry of the Place du Revely|The Hackberry of the Antibes Market|The Ash of Vence|The Olive of Roquebrune-Cap-Martin|The Elm of Gorbio|The Giant Plane of Lamanon|Le Quillé, the Leaning Pine of Miramas-le-Vieux""",
"nl": """De es van de Col Bayard|De Spaanse zilverspar van Charance|De es van La Bâtie-Vieille|De linden van Saint-Maurice in Valserres|De zilverspar met de twaalf levens van Céüze|De beuk van La Crotte|De zilverspar van de Cabane des Pierres
L'Éléphante, de jeneverbes van Saint-Crépin|De lariks van Bramousse|De alpenden van het Lac Miroir|De grote lariks van Ceillac|De lariks van de Val d'Escreins|De dansende alpenden van Vars|De lariks van La Got|De kandelaarden van Aiguilles
De esdoorns van Briançon|De wolvenlariks van Chambran|De mammoetbomen van Aspres-sur-Buëch|De esdoorn van Clausonne|De beuk van de Col de la Souchière|De beuk van Vaunières|De plataan van Orpierre|De linde van de Pas du Tilleul|De cipressen van Trescléoux|De linde van Éourres
De Sully-linde van Saint-Maurice-en-Valgodemard|De grote kastanje van Saint-Firmin|De bovenste kastanje van Saint-Firmin|De vrijheidspopulier van Les Hières
De walnoot van Notre-Dame de Lure|De linden van Notre-Dame de Lure|De beuk op de kam van Lure|De beuk van de Bergerie du Gros Chêne|De esdoorn van Saint-Michel de Bétranet|De peerlijsterbes van Revest-du-Bion|De wilde peer van Reillanne
De spoorwegsequoia van Barrême|De mammoetbomen van Labouret|De wilgen van Notre-Dame d'Entraigues|De ceder van het oude badhuis van Gréoux|De cipressen van Sainte-Tulle
De ceders van Bonnieux|De ceder met vier stammen van Bonnieux|De netelbomen van Goult|De vrijheidskastanje van Goult|De peer van de Régalon-kloof
De eik van Grambois|De ceder van Villelaure|De steeneik van Cabrières-d'Aigues|De plataan van Cadenet|De platanen van het Petrarcamuseum|De dorpsplataan van Fontaine-de-Vaucluse
De rotondeceder van Montfavet|De witte abeel van de Barthelasse|De plataan van Serres|De plataan van Pernes-les-Fontaines|De cipres van de Chemin de la Tarlette|De amandelboom van Saint-Christol
De eik van Barry|De netelboom van de Place du Revely|De netelboom van de markt van Antibes|De es van Vence|De olijfboom van Roquebrune-Cap-Martin|De iep van Gorbio|De reuzenplataan van Lamanon|Le Quillé, de scheve den van Miramas-le-Vieux""",
"de": """Die Esche am Col Bayard|Die Spanische Tanne von Charance|Die Esche von La Bâtie-Vieille|Die Linden von Saint-Maurice in Valserres|Die Tanne der zwölf Leben am Céüze|Die Buche von La Crotte|Die Tanne an der Cabane des Pierres
L'Éléphante, der Wacholder von Saint-Crépin|Die Lärche von Bramousse|Die Zirbelkiefer am Lac Miroir|Die große Lärche von Ceillac|Die Lärche im Val d'Escreins|Die tanzende Zirbelkiefer von Vars|Die Lärche von La Got|Die Kandelaberzirbe von Aiguilles
Die Bergahorne von Briançon|Die Wolfslärche von Chambran|Die Mammutbäume von Aspres-sur-Buëch|Der Ahorn von Clausonne|Die Buche am Col de la Souchière|Die Buche von Vaunières|Die Platane von Orpierre|Die Linde am Pas du Tilleul|Die Zypressen von Trescléoux|Die Linde von Éourres
Die Sully-Linde von Saint-Maurice-en-Valgodemard|Die große Kastanie von Saint-Firmin|Die obere Kastanie von Saint-Firmin|Die Freiheitspappel von Les Hières
Der Walnussbaum von Notre-Dame de Lure|Die Linden von Notre-Dame de Lure|Die Buche auf dem Kamm von Lure|Die Buche an der Bergerie du Gros Chêne|Der Ahorn von Saint-Michel de Bétranet|Der Speierling von Revest-du-Bion|Die Wildbirne von Reillanne
Der Eisenbahn-Mammutbaum von Barrême|Die Mammutbäume von Labouret|Die Weiden von Notre-Dame d'Entraigues|Die Zeder am alten Thermalbad von Gréoux|Die Zypressen von Sainte-Tulle
Die Zedern von Bonnieux|Die vierstämmige Zeder von Bonnieux|Die Zürgelbäume von Goult|Die Freiheitskastanie von Goult|Die Birne an der Régalon-Schlucht
Die Eiche von Grambois|Die Zeder von Villelaure|Die Steineiche von Cabrières-d'Aigues|Die Platane von Cadenet|Die Platanen am Petrarca-Museum|Die Dorfplatane von Fontaine-de-Vaucluse
Die Zeder im Kreisverkehr von Montfavet|Die Silberpappel auf der Barthelasse|Die Platane von Serres|Die Platane von Pernes-les-Fontaines|Die Zypresse am Chemin de la Tarlette|Der Mandelbaum von Saint-Christol
Die Eiche von Barry|Der Zürgelbaum auf der Place du Revely|Der Zürgelbaum am Markt von Antibes|Die Esche von Vence|Der Olivenbaum von Roquebrune-Cap-Martin|Die Ulme von Gorbio|Die Riesenplatane von Lamanon|Le Quillé, die schiefe Kiefer von Miramas-le-Vieux""",
"fr": """Le frêne du col Bayard|Le sapin d'Espagne de Charance|Le frêne de La Bâtie-Vieille|Les tilleuls de Saint-Maurice à Valserres|Le sapin aux douze vies de Céüze|Le hêtre de la Crotte|Le sapin de la cabane des Pierres
L'Éléphante, le genévrier de Saint-Crépin|Le mélèze de Bramousse|Le pin cembro du lac Miroir|Le grand mélèze de Ceillac|Le mélèze du val d'Escreins|Le pin danseur de Vars|Le mélèze de La Got|Le pin chandelier d'Aiguilles
Les érables sycomores de Briançon|Le mélèze aux loups de Chambran|Les séquoias d'Aspres-sur-Buëch|L'érable de Clausonne|Le hêtre du col de la Souchière|Le hêtre de Vaunières|Le platane d'Orpierre|Le tilleul du Pas du Tilleul|Les cyprès de Trescléoux|Le tilleul d'Éourres
Le tilleul de Sully de Saint-Maurice-en-Valgodemard|Le grand châtaignier de Saint-Firmin|Le châtaignier d'en haut de Saint-Firmin|Le peuplier de la Liberté des Hières
Le noyer de Notre-Dame de Lure|Les tilleuls de Notre-Dame de Lure|Le hêtre de la crête de Lure|Le hêtre de la bergerie du Gros Chêne|L'érable de Saint-Michel de Bétranet|Le cormier de Revest-du-Bion|Le poirier sauvage de Reillanne
Le séquoia de la gare de Barrême|Les séquoias du Labouret|Les saules de Notre-Dame d'Entraigues|Le cèdre des anciens thermes de Gréoux|Les cyprès de Sainte-Tulle
Les cèdres de Bonnieux|Le cèdre à quatre troncs de Bonnieux|Les micocouliers de Goult|Le marronnier de la Liberté de Goult|Le poirier des gorges de Régalon
Le chêne de Grambois|Le cèdre de Villelaure|Le chêne vert de Cabrières-d'Aigues|Le platane de Cadenet|Les platanes du musée Pétrarque|Le platane de la place de Fontaine-de-Vaucluse
Le cèdre du rond-point de Montfavet|Le peuplier blanc de la Barthelasse|Le platane de Serres|Le platane de Pernes-les-Fontaines|Le cyprès du chemin de la Tarlette|L'amandier de Saint-Christol
Le chêne de Barry|Le micocoulier de la place du Revely|Le micocoulier du marché d'Antibes|Le frêne de Vence|L'olivier de Roquebrune-Cap-Martin|L'orme de Gorbio|Le platane géant de Lamanon|Le Quillé, le pin penché de Miramas-le-Vieux""",
"es": """El fresno del Col Bayard|El pinsapo de Charance|El fresno de La Bâtie-Vieille|Los tilos de Saint-Maurice en Valserres|El abeto de las doce vidas de Céüze|El haya de La Crotte|El abeto de la Cabane des Pierres
L'Éléphante, la sabina de Saint-Crépin|El alerce de Bramousse|El pino cembro del Lac Miroir|El gran alerce de Ceillac|El alerce del Val d'Escreins|El pino bailarín de Vars|El alerce de La Got|El pino candelabro de Aiguilles
Los arces de Briançon|El alerce de los lobos de Chambran|Las secuoyas de Aspres-sur-Buëch|El arce de Clausonne|El haya del Col de la Souchière|El haya de Vaunières|El plátano de Orpierre|El tilo del Pas du Tilleul|Los cipreses de Trescléoux|El tilo de Éourres
El tilo de Sully de Saint-Maurice-en-Valgodemard|El gran castaño de Saint-Firmin|El castaño de arriba de Saint-Firmin|El álamo de la Libertad de Les Hières
El nogal de Notre-Dame de Lure|Los tilos de Notre-Dame de Lure|El haya de la cresta de Lure|El haya de la Bergerie du Gros Chêne|El arce de Saint-Michel de Bétranet|El serbal de Revest-du-Bion|El peral silvestre de Reillanne
La secuoya de la estación de Barrême|Las secuoyas de Labouret|Los sauces de Notre-Dame d'Entraigues|El cedro de las antiguas termas de Gréoux|Los cipreses de Sainte-Tulle
Los cedros de Bonnieux|El cedro de cuatro troncos de Bonnieux|Los almeces de Goult|El castaño de la Libertad de Goult|El peral de las gargantas de Régalon
El roble de Grambois|El cedro de Villelaure|La encina de Cabrières-d'Aigues|El plátano de Cadenet|Los plátanos del museo Petrarca|El plátano de la plaza de Fontaine-de-Vaucluse
El cedro de la rotonda de Montfavet|El álamo blanco de la Barthelasse|El plátano de Serres|El plátano de Pernes-les-Fontaines|El ciprés del Chemin de la Tarlette|El almendro de Saint-Christol
El roble de Barry|El almez de la Place du Revely|El almez del mercado de Antibes|El fresno de Vence|El olivo de Roquebrune-Cap-Martin|El olmo de Gorbio|El plátano gigante de Lamanon|Le Quillé, el pino inclinado de Miramas-le-Vieux""",
"it": """Il frassino del Col Bayard|L'abete di Spagna di Charance|Il frassino di La Bâtie-Vieille|I tigli di Saint-Maurice a Valserres|L'abete dalle dodici vite di Céüze|Il faggio di La Crotte|L'abete della Cabane des Pierres
L'Éléphante, il ginepro di Saint-Crépin|Il larice di Bramousse|Il cembro del Lac Miroir|Il grande larice di Ceillac|Il larice della Val d'Escreins|Il cembro danzante di Vars|Il larice di La Got|Il cembro candelabro di Aiguilles
Gli aceri di Briançon|Il larice dei lupi di Chambran|Le sequoie di Aspres-sur-Buëch|L'acero di Clausonne|Il faggio del Col de la Souchière|Il faggio di Vaunières|Il platano di Orpierre|Il tiglio del Pas du Tilleul|I cipressi di Trescléoux|Il tiglio di Éourres
Il tiglio di Sully di Saint-Maurice-en-Valgodemard|Il grande castagno di Saint-Firmin|Il castagno di sopra di Saint-Firmin|Il pioppo della Libertà di Les Hières
Il noce di Notre-Dame de Lure|I tigli di Notre-Dame de Lure|Il faggio sulla cresta di Lure|Il faggio della Bergerie du Gros Chêne|L'acero di Saint-Michel de Bétranet|Il sorbo di Revest-du-Bion|Il pero selvatico di Reillanne
La sequoia della stazione di Barrême|Le sequoie di Labouret|I salici di Notre-Dame d'Entraigues|Il cedro delle vecchie terme di Gréoux|I cipressi di Sainte-Tulle
I cedri di Bonnieux|Il cedro a quattro tronchi di Bonnieux|I bagolari di Goult|L'ippocastano della Libertà di Goult|Il pero delle gole di Régalon
La quercia di Grambois|Il cedro di Villelaure|Il leccio di Cabrières-d'Aigues|Il platano di Cadenet|I platani del museo Petrarca|Il platano della piazza di Fontaine-de-Vaucluse
Il cedro della rotonda di Montfavet|Il pioppo bianco della Barthelasse|Il platano di Serres|Il platano di Pernes-les-Fontaines|Il cipresso del Chemin de la Tarlette|Il mandorlo di Saint-Christol
La quercia di Barry|Il bagolaro di Place du Revely|Il bagolaro del mercato di Antibes|Il frassino di Vence|L'olivo di Roquebrune-Cap-Martin|L'olmo di Gorbio|Il platano gigante di Lamanon|Le Quillé, il pino inclinato di Miramas-le-Vieux""",
"pt": """O freixo do Col Bayard|O abeto-espanhol de Charance|O freixo de La Bâtie-Vieille|As tílias de Saint-Maurice em Valserres|O abeto das doze vidas de Céüze|A faia de La Crotte|O abeto da Cabane des Pierres
L'Éléphante, o zimbro de Saint-Crépin|O lariço de Bramousse|O pinheiro-cembro do Lac Miroir|O grande lariço de Ceillac|O lariço do Val d'Escreins|O pinheiro bailarino de Vars|O lariço de La Got|O pinheiro-candelabro de Aiguilles
Os bordos de Briançon|O lariço dos lobos de Chambran|As sequoias de Aspres-sur-Buëch|O bordo de Clausonne|A faia do Col de la Souchière|A faia de Vaunières|O plátano de Orpierre|A tília do Pas du Tilleul|Os ciprestes de Trescléoux|A tília de Éourres
A tília de Sully de Saint-Maurice-en-Valgodemard|O grande castanheiro de Saint-Firmin|O castanheiro de cima de Saint-Firmin|O choupo da Liberdade de Les Hières
A nogueira de Notre-Dame de Lure|As tílias de Notre-Dame de Lure|A faia da crista de Lure|A faia da Bergerie du Gros Chêne|O bordo de Saint-Michel de Bétranet|A sorveira de Revest-du-Bion|A pereira-brava de Reillanne
A sequoia da estação de Barrême|As sequoias de Labouret|Os salgueiros de Notre-Dame d'Entraigues|O cedro das antigas termas de Gréoux|Os ciprestes de Sainte-Tulle
Os cedros de Bonnieux|O cedro de quatro troncos de Bonnieux|Os lódãos de Goult|O castanheiro-da-índia da Liberdade de Goult|A pereira da garganta de Régalon
O carvalho de Grambois|O cedro de Villelaure|A azinheira de Cabrières-d'Aigues|O plátano de Cadenet|Os plátanos do museu Petrarca|O plátano da praça de Fontaine-de-Vaucluse
O cedro da rotunda de Montfavet|O choupo-branco da Barthelasse|O plátano de Serres|O plátano de Pernes-les-Fontaines|O cipreste do Chemin de la Tarlette|A amendoeira de Saint-Christol
O carvalho de Barry|O lódão da Place du Revely|O lódão do mercado de Antibes|O freixo de Vence|A oliveira de Roquebrune-Cap-Martin|O ulmeiro de Gorbio|O plátano gigante de Lamanon|Le Quillé, o pinheiro inclinado de Miramas-le-Vieux""",
"ja": """バイヤール峠のトネリコ|シャランスのスペインモミ|ラ・バティ＝ヴィエイユのトネリコ|ヴァルセール、サン＝モーリスのシナノキ|セユーズの十二の命のモミ|ラ・クロットのブナ|カバーヌ・デ・ピエールのモミ
レレファント、サン＝クレパンのビャクシン|ブラムースのカラマツ|ミロワール湖のスイスマツ|セイヤックの大カラマツ|エスクラン谷のカラマツ|ヴァールの踊るスイスマツ|ラ・ゴのカラマツ|エギーユの燭台のマツ
ブリアンソンのカエデ|シャンブランの狼のカラマツ|アスプル＝シュル＝ビュエシュのセコイア|クローゾンヌのカエデ|スシエール峠のブナ|ヴォニエールのブナ|オルピエールのプラタナス|パ・デュ・ティユルのシナノキ|トレスクレウーのイトスギ|エウールのシナノキ
サン＝モーリス＝アン＝ヴァルゴドマールのシュリーのシナノキ|サン＝フィルマンの大クリ|サン＝フィルマンの上のクリ|レ・ジエールの自由のポプラ
ノートル＝ダム・ド・リュールのクルミ|ノートル＝ダム・ド・リュールのシナノキ|リュール山の尾根のブナ|ベルジュリー・デュ・グロ・シェーヌのブナ|サン＝ミシェル・ド・ベトラネのカエデ|ルヴェスト＝デュ＝ビオンのナナカマド|レイヤンヌの野生ナシ
バレーム駅のセコイア|ラブレのセコイア|ノートル＝ダム・ダントレーグのヤナギ|グレウー旧温泉のスギ|サント＝テュルのイトスギ
ボニューのスギ|ボニューの四本幹のスギ|グーのエノキ|グーの自由のマロニエ|レガロン渓谷のナシ
グランボワのオーク|ヴィルロールのスギ|カブリエール＝デーグのトキワガシ|カドネのプラタナス|ペトラルカ博物館のプラタナス|フォンテーヌ＝ド＝ヴォクリューズの広場のプラタナス
モンファヴェのロータリーのスギ|バルトラス島のウラジロハコヤナギ|セールのプラタナス|ペルヌ＝レ＝フォンテーヌのプラタナス|タルレット通りのイトスギ|サン＝クリストルのアーモンド
バリーのオーク|ルヴリー広場のエノキ|アンティーブの市場のエノキ|ヴァンスのトネリコ|ロクブリュヌ＝カップ＝マルタンのオリーブ|ゴルビオのニレ|ラマノンの巨大プラタナス|ル・キエ、ミラマ＝ル＝ヴューの傾いたマツ""",
"ko": """바야르 고개의 물푸레나무|샤랑스의 스페인전나무|라 바티비에유의 물푸레나무|발세르 생모리스의 피나무들|세위즈의 열두 목숨 전나무|라 크로트의 너도밤나무|카반 데 피에르의 전나무
레레팡트, 생크레팽의 향나무|브라무스의 낙엽송|미루아르 호수의 스위스잣나무|세이야크의 큰 낙엽송|에스크랭 계곡의 낙엽송|바르의 춤추는 잣나무|라 고의 낙엽송|에기유의 촛대 잣나무
브리앙송의 단풍나무들|샹브랑의 늑대 낙엽송|아스프르쉬르뷔에슈의 세쿼이아들|클로존의 단풍나무|수시에르 고개의 너도밤나무|보니에르의 너도밤나무|오르피에르의 플라타너스|파 뒤 티욀의 피나무|트레스클레우의 사이프러스들|에우르의 피나무
생모리스앙발고드마르의 쉴리 피나무|생피르맹의 큰 밤나무|생피르맹의 위쪽 밤나무|레 지에르의 자유의 포플러
노트르담 드 뤼르의 호두나무|노트르담 드 뤼르의 피나무들|뤼르산 능선의 너도밤나무|베르주리 뒤 그로 셴의 너도밤나무|생미셸 드 베트라네의 단풍나무|르베스트뒤비옹의 마가목|레얀의 야생 배나무
바렘역의 세쿼이아|라부레의 세쿼이아들|노트르담 당트레그의 버드나무들|그레우 옛 온천의 삼나무|생트튈의 사이프러스들
보니외의 삼나무들|보니외의 네 줄기 삼나무|구의 팽나무들|구의 자유의 마로니에|레갈롱 협곡의 배나무
그랑부아의 참나무|빌로르의 삼나무|카브리에르데그의 털가시나무|카드네의 플라타너스|페트라르카 박물관의 플라타너스들|퐁텐드보클뤼즈 광장의 플라타너스
몽파베 로터리의 삼나무|바르틀라스섬의 은백양|세르의 플라타너스|페른레퐁텐의 플라타너스|타를레트 길의 사이프러스|생크리스톨의 아몬드나무
바리의 참나무|르블리 광장의 팽나무|앙티브 시장의 팽나무|방스의 물푸레나무|로크브륀카프마르탱의 올리브나무|고르비오의 느릅나무|라마농의 거대한 플라타너스|르 키예, 미라마르비외의 기운 소나무""",
}
# A cedar (Cedrus) is ヒマラヤスギ属 / 개잎갈나무 in Japanese and Korean, never スギ (Cryptomeria).
FIX = {"ja": [("のスギ", "のシダー"), ("四本幹のスギ", "四本幹のシダー")], "ko": [("삼나무", "시더")]}


def titles():
    out = {}
    for lang, raw in RAW.items():
        for a, b in FIX.get(lang, []):
            raw = raw.replace(a, b)
        names = [n for line in raw.split("\n") for n in line.split("|")]
        assert len(names) == len(IDS), (lang, len(names), len(IDS))
        out[lang] = dict(zip(IDS, names))
    return out
