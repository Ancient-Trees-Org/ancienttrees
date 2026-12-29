# id: en | nl | de | fr | es | it | pt | ja | ko
L = ["en", "nl", "de", "fr", "es", "it", "pt", "ja", "ko"]
N = """
nou_001|The Harbour Banyan, Rue Jules Ferry|De havenbanyan, Rue Jules Ferry|Der Hafen-Banyan, Rue Jules Ferry|Le banian du port, rue Jules-Ferry|El baniano del puerto, Rue Jules Ferry|Il baniano del porto, Rue Jules Ferry|A figueira-de-bengala do porto, Rue Jules Ferry|港のバニヤン（ジュール・フェリー通り）|항구의 반얀나무, 쥘 페리 거리
nou_002|The Baobab of the Quartier Latin|De baobab van het Quartier Latin|Der Baobab im Quartier Latin|Le baobab du Quartier latin|El baobab del Quartier Latin|Il baobab del Quartier Latin|O embondeiro do Quartier Latin|カルチエ・ラタンのバオバブ|카르티에 라탱의 바오바브나무
nou_003|The Roadside Baobab of Trianon|De baobab langs de weg in Trianon|Der Baobab am Straßenrand in Trianon|Le baobab du Trianon|El baobab de la carretera de Trianon|Il baobab sulla strada del Trianon|O embondeiro da estrada de Trianon|トリアノンの道端のバオバブ|트리아농 길가의 바오바브나무
nou_004|The Strangled Palm of Nouville|De gewurgde palm van Nouville|Die umschlungene Palme von Nouville|Le palmier étranglé de Nouville|La palmera estrangulada de Nouville|La palma strangolata di Nouville|A palmeira estrangulada de Nouville|ヌーヴィルの絞められたヤシ|누빌의 휘감긴 야자나무
nou_005|The Joined Banyans of Nouville|De vergroeide banyans van Nouville|Die verwachsenen Banyans von Nouville|Les banians réunis de Nouville|Los banianos unidos de Nouville|I baniani uniti di Nouville|As figueiras-de-bengala unidas de Nouville|ヌーヴィルのひとつになったバニヤン|누빌의 하나가 된 반얀나무
nou_006|The Great Banyan of Nouville|De grote banyan van Nouville|Der große Banyan von Nouville|Le grand banian de Nouville|El gran baniano de Nouville|Il grande baniano di Nouville|A grande figueira-de-bengala de Nouville|ヌーヴィルの大バニヤン|누빌의 큰 반얀나무
nou_007|The Rubber Fig of the Pacific Community|De rubberboom van de Pacific Community|Der Gummibaum der Pazifischen Gemeinschaft|Le caoutchouc de la Communauté du Pacifique|El ficus elástica de la Comunidad del Pacífico|Il ficus elastica della Comunità del Pacifico|A falsa-seringueira da Comunidade do Pacífico|太平洋共同体のインドゴムノキ|태평양공동체의 인도고무나무
nou_008|The Biarritz Banyan, Anse Vata|De banyan van de Biarritz, Anse Vata|Der Biarritz-Banyan, Anse Vata|Le banian du Biarritz, Anse-Vata|El baniano del Biarritz, Anse Vata|Il baniano del Biarritz, Anse Vata|A figueira-de-bengala do Biarritz, Anse Vata|アンスヴァタ、ビアリッツ跡のバニヤン|앙스 바타, 비아리츠 터의 반얀나무
nou_009|The Banyan of Ouen Toro|De banyan van Ouen Toro|Der Banyan am Ouen Toro|Le banian de l'Ouen Toro|El baniano de Ouen Toro|Il baniano di Ouen Toro|A figueira-de-bengala de Ouen Toro|ウエン・トロのバニヤン|우엔 토로의 반얀나무
nou_010|The Banyan of the Tjibaou Centre|De banyan van het Tjibaou-centrum|Der Banyan des Tjibaou-Zentrums|Le banian du centre Tjibaou|El baniano del Centro Tjibaou|Il baniano del Centro Tjibaou|A figueira-de-bengala do Centro Tjibaou|チバウ文化センターのバニヤン|치바우 문화센터의 반얀나무
nou_011|The Moved Pines of the Tjibaou Centre|De verplante dennen van het Tjibaou-centrum|Die verpflanzten Araukarien des Tjibaou-Zentrums|Les pins colonnaires transplantés du centre Tjibaou|Las araucarias trasplantadas del Centro Tjibaou|Le araucarie trapiantate del Centro Tjibaou|As araucárias transplantadas do Centro Tjibaou|チバウ文化センターの移植されたナンヨウスギ|치바우 문화센터의 옮겨 심은 아라우카리아
nou_012|The Twisted Niaouli of the Conservatoire|De gedraaide niaouli van het conservatorium|Der gedrehte Niaouli am Konservatorium|Le niaouli torsadé du conservatoire|El niaulí retorcido del conservatorio|Il niaouli contorto del conservatorio|O niaouli torcido do conservatório|音楽院のねじれたニアウリ|음악원의 뒤틀린 니아울리
nou_013|The Yellow Poinciana of Vallée du Tir|De gele flamboyant van Vallée du Tir|Der gelbe Flammenbaum von Vallée du Tir|Le flamboyant jaune de la Vallée-du-Tir|El flamboyán amarillo de Vallée du Tir|Il flamboyant giallo di Vallée du Tir|O flamboyant amarelo de Vallée du Tir|ヴァレ・デュ・ティールの黄色い鳳凰木|발레 뒤 티르의 노란 봉황목
nou_014|The Two Poincianas of Rue Édouard Unger|De twee flamboyants van de Rue Édouard Unger|Die zwei Flammenbäume der Rue Édouard Unger|Les deux flamboyants de la rue Édouard-Unger|Los dos flamboyanes de Rue Édouard Unger|I due flamboyant di Rue Édouard Unger|Os dois flamboyants da Rue Édouard Unger|エドゥアール・ウンガー通りの二本の鳳凰木|에두아르 웅제 거리의 봉황목 두 그루
nou_015|The Tree Without a Name, Vallée du Tir|De boom zonder naam, Vallée du Tir|Der Baum ohne Namen, Vallée du Tir|L'arbre sans nom, Vallée-du-Tir|El árbol sin nombre, Vallée du Tir|L'albero senza nome, Vallée du Tir|A árvore sem nome, Vallée du Tir|名のない木（ヴァレ・デュ・ティール）|이름 없는 나무, 발레 뒤 티르
nou_016|The Rubber Fig of Montagne Coupée|De rubberboom van Montagne Coupée|Der Gummibaum von Montagne Coupée|Le caoutchouc de la Montagne-Coupée|El ficus elástica de Montagne Coupée|Il ficus elastica di Montagne Coupée|A falsa-seringueira de Montagne Coupée|モンターニュ・クペのインドゴムノキ|몽타뉴 쿠페의 인도고무나무
nou_017|The Poinciana in the Fence, Vallée des Colons|De flamboyant in het hek, Vallée des Colons|Der Flammenbaum im Zaun, Vallée des Colons|Le flamboyant de la clôture, Vallée-des-Colons|El flamboyán de la valla, Vallée des Colons|Il flamboyant nella recinzione, Vallée des Colons|O flamboyant na vedação, Vallée des Colons|柵の中の鳳凰木（ヴァレ・デ・コロン）|울타리 사이의 봉황목, 발레 데 콜롱
nou_018|The Screwpine on the Point, Ouen Toro|De schroefpalm op de punt, Ouen Toro|Der Schraubenbaum an der Spitze, Ouen Toro|Le pandanus de la pointe, Ouen Toro|El pandano de la punta, Ouen Toro|Il pandano sulla punta, Ouen Toro|O pandano da ponta, Ouen Toro|岬のタコノキ（ウエン・トロ）|곶의 판다누스, 우엔 토로
nou_019|The Twin Royal Palms of Vallée des Colons|De twee koningspalmen van Vallée des Colons|Die zwei Königspalmen von Vallée des Colons|Les deux palmiers royaux de la Vallée-des-Colons|Las dos palmeras reales de Vallée des Colons|Le due palme reali di Vallée des Colons|As duas palmeiras-reais de Vallée des Colons|ヴァレ・デ・コロンの双子のダイオウヤシ|발레 데 콜롱의 쌍둥이 대왕야자
nou_020|The Sandalwood of Rue Marc Bourgade|Het sandelhout van de Rue Marc Bourgade|Der Sandelholzbaum der Rue Marc Bourgade|Le santal de la rue Marc-Bourgade|El sándalo de Rue Marc Bourgade|Il sandalo di Rue Marc Bourgade|O sândalo da Rue Marc Bourgade|マルク・ブルガード通りのビャクダン|마르크 부르가드 거리의 백단향
nou_021|The Flame Tree of the Buddhist Temple|De gele vlamboom van de boeddhistische tempel|Der Gelbe Flammenbaum am buddhistischen Tempel|Le faux flamboyant du temple bouddhiste|El flamboyán amarillo del templo budista|L'albero della fiamma gialla del tempio buddista|A canafístula-amarela do templo budista|仏教寺院のコウエンボク|불교 사원의 노란불꽃나무
nou_022|The Frangipani of the High Commission|De frangipani van het Hoge Commissariaat|Der Frangipani am Hochkommissariat|Le frangipanier du haut-commissariat|El frangipani del Alto Comisionado|Il frangipani dell'Alto Commissariato|O frangipani do Alto Comissariado|高等弁務官府のプルメリア|고등판무관실의 플루메리아
yat_001|The Grand Kaori of Rivière Bleue|De Grand Kaori van Rivière Bleue|Der Grand Kaori von Rivière Bleue|Le Grand Kaori de la Rivière Bleue|El Grand Kaori de Rivière Bleue|Il Grand Kaori di Rivière Bleue|O Grand Kaori de Rivière Bleue|リヴィエール・ブルーのグラン・カオリ|리비에르 블루의 그랑 카오리
pry_001|The Prison Banyan of Prony|De gevangenisbanyan van Prony|Der Gefängnis-Banyan von Prony|Le banian du bagne de Prony|El baniano del penal de Prony|Il baniano della prigione di Prony|A figueira-de-bengala da prisão de Prony|プロニーの監獄のバニヤン|프로니 감옥의 반얀나무
fno_001|The Cathedral Banyan of Farino|De kathedraalbanyan van Farino|Der Kathedralen-Banyan von Farino|Le banian cathédrale de Farino|El baniano catedral de Farino|Il baniano cattedrale di Farino|A figueira-catedral de Farino|ファリノの大聖堂バニヤン|파리노의 대성당 반얀나무
"""


def titles():
    out = {k: {} for k in L}
    for line in N.strip().splitlines():
        tid, *v = line.split("|")
        assert len(v) == len(L), tid
        for k, x in zip(L, v):
            out[k][tid] = x
    return out
