// Mapas antigos do historical-basemaps (123.000 a.C. a 800 d.C.), mostrados como estão na fonte, um por parada da régua.
// Ano negativo = a.C. (−500 = 500 a.C.; não há ano 0). Cada mapa vale do seu ano até o ano anterior ao mapa seguinte;
// o último vai até OPEN_FROM − 1 (dali em diante vale o mapa revisado ano a ano, hist-old.mjs e hist-early.mjs).
// Nomes: tradução dos nomes da fonte (NAME). Sem nome na fonte = território sem nome (o app mostra "Região sem nome").
// Correções conferidas (nomes fora de época, erros de digitação da fonte) ficam em FIX_OLD, com a fonte em comentário.

export const ANCIENT = [
  [-123000, "bc123000"], [-10000, "bc10000"], [-8000, "bc8000"], [-5000, "bc5000"], [-4000, "bc4000"], [-3000, "bc3000"],
  [-2000, "bc2000"], [-1500, "bc1500"], [-1000, "bc1000"], [-700, "bc700"], [-500, "bc500"], [-400, "bc400"], [-323, "bc323"],
  [-300, "bc300"], [-200, "bc200"], [-100, "bc100"], [-1, "bc1"], [100, "100"], [200, "200"], [300, "300"], [400, "400"],
  [500, "500"], [600, "600"], [700, "700"], [800, "800"],
];
export const ANCIENT_FILE = Object.fromEntries(ANCIENT.map(([y, f]) => [y, f]));
/** file name of a map year: world_<file>.geojson */
export const hbFile = (y) => ANCIENT_FILE[y] || String(y);

// nomes da fonte -> português
export const TR_OLD = {
  // pré-história e povos
  "Homo erectus": "Homo erectus", "Homo heidelbergensis": "Homo heidelbergensis", "Neanderthal": "Neandertais",
  "Aboriginal Tasmanians": "Aborígenes da Tasmânia", "Aboriginal tribes": "Povos aborígenes", "Australian aboriginal hunter-gatherers": "Caçadores-coletores aborígenes",
  "Tasmanian hunter-gatherers": "Caçadores-coletores da Tasmânia", "Hunters-gatherers": "Caçadores-coletores",
  "Alluvial Lowland Mesolithic Hunter-Foragers": "Caçadores-coletores mesolíticos das planícies aluviais",
  "Coastal and Woodland Mesolithic Hunter-Foragers": "Caçadores-coletores mesolíticos do litoral e das florestas",
  "Highland Mesolithic Hunter-Foragers": "Caçadores-coletores mesolíticos das terras altas", "Steppe Mesolithic Hunter-Foragers": "Caçadores-coletores mesolíticos da estepe",
  "Levantine Corridor (Neolithic Farmers)": "Corredor Levantino (agricultores neolíticos)", "Neolithic Farmers": "Agricultores neolíticos",
  "Amazon hunter-gatherers": "Caçadores-coletores da Amazônia", "Andean hunter-gatherers": "Caçadores-coletores dos Andes",
  "Archaic Amerindian hunter-gatherers": "Caçadores-coletores ameríndios arcaicos", "Arctic marine mammal hunters": "Caçadores de mamíferos marinhos do Ártico",
  "Caribbean hunter-gatherers": "Caçadores-coletores do Caribe", "Desert hunter-gatherers": "Caçadores-coletores do deserto",
  "Eastern North American hunter-gatherers": "Caçadores-coletores do leste da América do Norte", "Finno-Ugric taiga hunter-gatherers": "Caçadores-coletores fino-úgricos da taiga",
  "Paleo-Siberian hunter-gatherers": "Caçadores-coletores paleossiberianos", "Savanna hunter-gatherers": "Caçadores-coletores da savana",
  "Subarctic forest hunter-gatherers": "Caçadores-coletores da floresta subártica", "Plain bison hunters": "Caçadores de bisão das Planícies",
  "Plateau fichers and hunter gatherers": "Pescadores e caçadores-coletores do Planalto", "Shellfish gatherers": "Coletores de mariscos",
  "North American Pacific foraging, hunting and fishing peoples": "Coletores, caçadores e pescadores do Pacífico norte-americano",
  "Patagonian shellfish and marine mammal hunters": "Povos da Patagônia (mariscos e mamíferos marinhos)", "Pampas cultures": "Povos dos Pampas",
  "Mesoamerican hunter-gatherers and maïze farmers": "Caçadores-coletores e agricultores de milho da Mesoamérica",
  "Maize farmers": "Agricultores de milho", "Manioc farmers": "Agricultores de mandioca", "West African cereal farmers": "Agricultores de cereais da África Ocidental",
  "Ethiopian highland farmers": "Agricultores das terras altas da Etiópia", "Ethiopian Highland Peoples": "Povos das terras altas da Etiópia",
  "Papuan neolithic farmers": "Agricultores neolíticos papuas", "Papuan": "Papuas", "Papuans": "Papuas",
  "Saharan pastoral nomads": "Nômades pastores do Saara", "Saharan Nomadic Tribes": "Tribos nômades do Saara", "Arabian pastoral nomads": "Nômades pastores da Arábia",
  "Iranian pastoralists": "Pastores iranianos", "Proto-Altaic pastoralists": "Pastores proto-altaicos",
  "Austro-Asiatic rice cultures": "Culturas austro-asiáticas do arroz", "Austronesians": "Austronésios", "Bantu": "Bantos", "Bantu peoples": "Povos bantos",
  "Khoisan": "Coissãs", "Dravidians": "Drávidas", "Semites": "Semitas", "Tibeto-Burmanese": "Tibeto-birmaneses", "Koreans": "Coreanos", "Paleo-Koreans": "Paleocoreanos",
  "Thai": "Tais", "Thai Kingdoms": "Reinos tais", "Proto-Thai cultures": "Culturas prototais", "Proto-Tibetan cultures": "Culturas prototibetanas", "Tibetans": "Tibetanos",
  "Burmese": "Birmaneses", "Malay": "Malaios", "Malays": "Malaios", "Malagasy": "Malgaxes", "Mon-Khmer": "Mon-khmer", "Sinic": "Civilização chinesa",
  "Ainu": "Ainos", "Jōmon": "Cultura Jōmon", "Late Jomon culture": "Cultura Jōmon tardia", "Yayoi": "Cultura Yayoi", "Okhotsk culture": "Cultura de Okhotsk",
  "Tungus": "Tungues", "Saami": "Sámi", "Sámi": "Sámi", "Samoyèdes": "Samoiedos", "Finns": "Finlandeses", "Karelians": "Carélios", "Veps": "Vepsos", "Ests": "Estonianos",
  "Permians": "Pérmios", "Mari": "Maris", "Mordvinians": "Mordovianos", "Bashkirs": "Basquires",
  "Paleo-Inuit": "Paleoesquimós", "Dorset": "Cultura Dorset", "Thule": "Cultura Thule", "Beothuk": "Beothuks", "Innu": "Innus", "Athabaskan": "Atabascanos",
  "Arawaks": "Aruaques", "Ciboney": "Ciboneis", "Tupis": "Tupis", "Guanches": "Guanches",
  // culturas arqueológicas
  "Afanasevo": "Cultura de Afanasievo", "Andronovo": "Cultura de Andronovo", "Amuq D": "Amuq D", "Beaker": "Cultura do Vaso Campaniforme",
  "Bell-shaped burials culture": "Cultura dos túmulos em forma de sino", "Brushed Pottery culture": "Cultura da cerâmica escovada", "Cardial Ware culture": "Cultura da cerâmica cardial",
  "Catacomb culture": "Cultura das Catacumbas", "Chernoles culture": "Cultura de Tchernoles", "Chinchoros": "Cultura Chinchorro", "Chinchorro culture": "Cultura Chinchorro",
  "Chorrera": "Cultura Chorrera", "Chavin": "Cultura Chavín", "Cycladic": "Civilização cicládica", "Dakapeng culture": "Cultura de Dapenkeng", "Dapenkeng culture": "Cultura de Dapenkeng",
  "Dimini": "Cultura de Dimini", "Early combware": "Cultura da cerâmica de pente", "Eastern Masurian culture": "Cultura da Masúria Oriental", "Western Masurian culture": "Cultura da Masúria Ocidental",
  "El Paraiso": "El Paraíso", "Funnel-Beaker": "Cultura dos Vasos de Funil", "Gandhara grave culture": "Cultura dos túmulos de Gandara", "Ghassul": "Cultura ghassuliana",
  "Hallstatt culture": "Cultura de Hallstatt", "Indus valley civilization": "Civilização do Vale do Indo", "Iron Age chieftainships": "Chefaturas da Idade do Ferro",
  "Iron Age megalith cultures": "Culturas megalíticas da Idade do Ferro", "Karasuk culture": "Cultura de Karasuk", "Kelteminar": "Cultura de Kelteminar", "Kelteminar culture": "Cultura de Kelteminar",
  "La Almagra culture": "Cultura da Almagra", "La Tène culture": "Cultura de La Tène", "Lusatian culture": "Cultura lusaciana", "Milograd culture": "Cultura de Milograd",
  "Minoan": "Civilização minoica", "N. European Bronze Age cultures": "Culturas da Idade do Bronze do norte da Europa", "Naquada I": "Nacada I", "Namazga": "Cultura de Namazga",
  "Narva": "Cultura de Narva", "Nemay": "Nemay", "Norte Chico": "Civilização de Norte Chico", "Oxus": "Civilização do Oxo (BMAC)", "Plain-Pottery culture": "Cultura da cerâmica lisa",
  "Pomeranian culture ": "Cultura pomerânia", "Proto-Scythian culture": "Cultura protocita", "Sambian-Nothangian culture": "Cultura sâmbio-natangiana", "Sintashta": "Cultura de Sintashta",
  "Stentinello culture": "Cultura de Stentinello", "Ubaid": "Cultura de Ubaid", "Urnfield cultures": "Culturas dos Campos de Urnas", "Valdivia": "Cultura Valdivia",
  "Volga-Kamm": "Cultura do Volga-Kama", "Wankarani": "Cultura Wankarani", "Yamnaya culture": "Cultura Yamnaya", "Únětice": "Cultura de Únětice", "Hövsgöl Nuur": "Lago Khövsgöl",
  "Lake Segozerskoye": "Lago Segozero", "Lake Vygozero": "Lago Vygozero", "Poverty point culture": "Cultura de Poverty Point", "Adena Culture": "Cultura Adena",
  "Hopewell Culture": "Cultura Hopewell", "Copena": "Cultura Copena", "Couture Complex": "Complexo Couture", "Fourche Maline Culture": "Cultura Fourche Maline",
  "Glades Culture": "Cultura Glades", "Goodall Focus": "Foco Goodall", "Laurel complex": "Complexo Laurel", "Marksville Culture": "Cultura Marksville", "Mill Creek Culture": "Cultura Mill Creek",
  "Miller": "Cultura Miller", "Point Peninsula": "Complexo Point Peninsula", "Porter": "Cultura Porter", "Saugeen Complex": "Complexo Saugeen", "Swift Creek Culture": "Cultura Swift Creek",
  "Caloosahatchee culture": "Cultura Caloosahatchee", "Anasazi": "Anasazi (Pueblos ancestrais)", "Mogollon": "Cultura Mogollon",
  // Oriente Próximo, Egito, Mediterrâneo
  "Egypt": "Egito", "Elam": "Elam", "Ur": "Ur", "city-states": "Cidades-Estado", "Hurrian Kingdoms": "Reinos hurritas", "Anatolian tribes": "Tribos da Anatólia", "Canaan": "Canaã",
  "Hittites": "Hititas", "Assyria": "Assíria", "Babylonia": "Babilônia", "Arameans": "Arameus", "state societies and Aramaean kingdoms": "Reinos arameus e outras sociedades",
  "Kingdom of David and Solomon": "Reino de Israel (Davi e Salomão)", "Phrygians": "Frígios", "Urartu": "Urartu", "Cimerians": "Cimérios", "Thrace": "Trácia",
  "Greek city-states": "Cidades-Estado gregas", "Greek colonies": "Colônias gregas", "Crete": "Creta", "Cyprus": "Chipre", "Illyrians": "Ilírios", "Celtiberians": "Celtiberos",
  "Berbers": "Berberes", "Kerma": "Kerma", "Kush": "Cuxe", "Kushites": "Cuxitas", "Meroe": "Méroe", "Blemmyes": "Blêmios", "Saba": "Sabá", "Qataban": "Catabã", "Maan": "Maim",
  "Hadramaut": "Hadramaute", "Himyarite Kingdom": "Reino Himiarita", "Hejaz": "Hejaz", "Mascat": "Mascate", "Mazun": "Mazun (Omã)", "Arabs": "Árabes", "Nabatean Kingdom": "Reino Nabateu",
  "Achaemenid Empire": "Império Aquemênida", "Empire of Alexander": "Império de Alexandre", "Kingdom of Antigonus": "Reino de Antígono", "Kingdom of Kassander": "Reino de Cassandro",
  "Kingdom of Lysimachus": "Reino de Lisímaco", "Seleucid Kingdom": "Império Selêucida", "Ptolemaic Kingdom": "Reino Ptolemaico", "Macedon and Hellenic League": "Macedônia e Liga Helênica",
  "Pergamon": "Pérgamo", "Bithynia": "Bitínia", "Cappadocia": "Capadócia", "Colchis": "Cólquida", "Atropatene": "Atropatene", "Armenia": "Armênia", "Bosporan Kingdom": "Reino do Bósforo",
  "Bosporian Kingdom": "Reino do Bósforo", "Odrysian Kingdom": "Reino Odrísio", "Dardania": "Dardânia", "Judea": "Judeia", "Parthia": "Pártia", "Parthian Empire": "Império Parta",
  "Persia": "Pérsia", "Sasanian Empire": "Império Sassânida", "Sasanian dependencies": "Dependências sassânidas", "Suren Kingdom": "Reino Indo-Parta (Suren)",
  "Carthage": "Cartago", "Carthaginian Empire": "Império Cartaginês", "Numidia": "Numídia", "Mauretania": "Mauritânia", "Mauri": "Mauros", "Kingdom of Gala": "Reino de Gala (Massílios)",
  "Kingdom of Syphax": "Reino de Sífax (Massesílios)", "Etrurians": "Etruscos", "Sabines": "Sabinos", "Sabini": "Sabinos", "Samnites": "Samnitas", "Italy": "Itália",
  "Rome": "Roma", "Roman Republic": "República Romana", "Roman Empire": "Império Romano", "Rome (Constantinus)": "Império Romano (Constâncio Cloro)",
  "Rome (Diocletianus)": "Império Romano (Diocleciano)", "Rome (Galerius)": "Império Romano (Galério)", "Rome (Maximian)": "Império Romano (Maximiano)",
  "Western Roman Empire": "Império Romano do Ocidente", "Eastern Roman Empire": "Império Romano do Oriente", "Byzantine Empire": "Império Bizantino",
  "Dacia": "Dácia", "Dacians": "Dácios", "Celts": "Celtas", "Boii": "Boios", "Boihaenum": "Boiêmia (Boihaemum)", "Germanic tribes": "Tribos germânicas", "Curonians": "Curônios",
  // povos da Antiguidade tardia e Alta Idade Média (Europa e estepe)
  "Scythians": "Citas", "Sarmates": "Sármatas", "Saces": "Sacas", "Saka Kingdom": "Reino Saka", "Alans": "Alanos", "Caucasian Alans": "Alanos do Cáucaso", "Akatziri": "Acatziros",
  "Hunnic Empire": "Império Huno", "Huns": "Hunos", "Gepids": "Gépidas", "Skirii": "Ciros", "Heruli": "Hérulos", "Ostrogoths": "Ostrogodos", "Visigoths": "Visigodos",
  "Visigothic Kingdom": "Reino Visigodo", "Vandals": "Vândalos", "Suebi": "Suevos", "Burgundians": "Burgúndios", "Alamans": "Alamanos", "Franks": "Francos", "Frankish Kingdom": "Reino Franco",
  "Neustria": "Nêustria", "Carolingian Empire": "Império Carolíngio", "Turingians": "Turíngios", "Saxons": "Saxões", "Frisians": "Frísios", "Anglo-Saxons": "Anglo-saxões",
  "Lombard principalities": "Principados lombardos", "Lombard duchies": "Ducados lombardos", "Papal States": "Estados Papais", "Basques": "Bascos", "Vasconia": "Vascônia",
  "Armorica": "Armórica", "Britany": "Bretanha", "Broërec": "Bro Waroch", "Dumnonia": "Dumnônia", "Dumonii": "Dumnônios", "Cantia": "Kent", "Kent": "Kent", "Essex": "Essex",
  "Wessex": "Wessex", "Mercia": "Mércia", "Northumbria": "Nortúmbria", "Welsh": "Galeses", "Picts": "Pictos", "Scots": "Escotos", "Irlanda": "Irlanda", "Celtic kingdoms": "Reinos celtas",
  "Danes": "Dinamarqueses", "Swedes": "Suecos", "Swedes and Goths": "Suecos e gautas", "Geats": "Gautas", "Guta": "Gutnienses (Gotlândia)", "Norsemen": "Nórdicos", "Northmen": "Nórdicos",
  "Asturias": "Reino das Astúrias", "Emirate of Córdoba": "Emirado de Córdoba", "Balts": "Bálticos", "Baltic tribes": "Tribos bálticas", "Slavs": "Eslavos", "Slavonic tribes": "Tribos eslavas",
  "Proto-Slavs": "Protoeslavos", "Czechs": "Tchecos", "Moravians": "Morávios", "Polanes": "Polanos", "Kryvichs": "Krivitches", "Severians": "Severianos", "Avars": "Ávaros",
  "Bulgars": "Búlgaros", "Danube Bulgars": "Búlgaros do Danúbio", "Volga Bulgars": "Búlgaros do Volga", "Khazars": "Cazares", "Magyars": "Magiares", "Sabirs": "Sabires",
  "Rus' Khaganate": "Grão-Canato da Rus'", "Goths": "Godos", "East Getaes": "Getas orientais", "West Getaes": "Getas ocidentais", "Caucasian Albania": "Albânia do Cáucaso",
  "Georgian Kingdom": "Reino da Geórgia", "Kwarezm": "Corásmia", "Göktürks": "Canato Göktürk", "Western Gokturk Khaganate": "Canato Turco Ocidental", "Karluks": "Carlucos",
  "Uyghurs": "Uigures", "Turcik tribes": "Tribos túrquicas", "Xiongnu": "Xiongnu", "Southern Xiongnu": "Xiongnu do Sul", "Ruanruan": "Rouran", "Kurykans": "Kurykans",
  "Yuezhi": "Yuezhi", "Bactria": "Báctria", "Kushan Empire": "Império Cuchana", "Kushan Principalities": "Principados cuchanas", "Kingdom of Kapisa": "Reino de Kapisa",
  "Kingdom of Zunbil": "Reino dos Zunbil", "Donghu tribes": "Tribos Donghu",
  // islã
  "Umayyad Caliphate": "Califado Omíada", "Abbasid Caliphate": "Califado Abássida", "Aghlabid Emirate": "Emirado Aglábida", "Idrisid Caliphate": "Califado Idríssida",
  "Aures": "Aurès", "Barghawata": "Berguata", "Warsenis": "Ouarsenis",
  // Índia
  "Vedic Aryans": "Árias védicos", "Hindu kingdoms": "Reinos hindus", "Hindu kingdoms and republics": "Reinos e repúblicas hindus", "Hindu states": "Estados hindus",
  "minor Hindu and Buddhist states": "Pequenos Estados hindus e budistas", "Avanti": "Avanti", "Gandhāra": "Gandara", "Kasi": "Kashi", "Kosala": "Kosala", "Kuru": "Kuru",
  "Magadha": "Mágada", "Malla": "Malla", "Pancala": "Panchala", "Surasena": "Surasena", "Vatsa": "Vatsa", "Mauryan Empire": "Império Máuria", "Kalinga": "Kalinga",
  "Satavahanihara": "Império Satavahana", "Gupta Empire": "Império Gupta", "Vakataka": "Vakataka", "Vishnu-Kundins": "Vishnukundina", "Kadambas": "Kadamba", "Western Gangas": "Ganga Ocidental",
  "Chalukyas": "Chalukya", "Pallavas": "Pallava", "Pallava state": "Pallava", "Pandyas": "Pandya", "Pandya state": "Pandya", "Cheras": "Chera", "Chola": "Chola", "Cholas": "Chola",
  "Kanauj": "Canauj", "Kamarupa": "Kamarupa", "Shaskanka": "Gauda (Shashanka)", "Palas": "Império Pala", "Maitraka Kingdom": "Maitraka", "Vallabhi": "Maitraka (Valabhi)",
  "Gurjara Pratihara": "Gurjara-Pratihara", "Rashtrakuta state": "Rashtrakuta", "Chauhans": "Chauhan", "Rajput Clans and Small States": "Clãs e pequenos Estados rajputes",
  "Kingdom of Kashmir": "Reino da Caxemira", "Kingdom of Sind": "Reino do Sind", "Simhala": "Anuradhapura (Sri Lanka)", "Sinhalese kingdoms": "Reinos cingaleses",
  "Zhangzhung Kingdom": "Reino de Zhangzhung", "Tufan Empire": "Império Tibetano", "Tibetan Empire": "Império Tibetano",
  // China, Coreia, Japão, Sudeste Asiático
  "Xia": "Xia", "Zhoa": "Zhou", "Wu": "Wu", "Zhou states": "Estados de Zhou", "Qin": "Qin", "Yue": "Yue", "Min-Yue": "Minyue", "Nan-Yue": "Nanyue", "Han": "Dinastia Han",
  "Han Empire": "Dinastia Han", "Jin": "Dinastia Jin", "Jin Empire": "Dinastia Jin", "Han Zhao": "Han Zhao", "Northern Liang": "Liang do Norte", "Sixteen Kingdoms": "Dezesseis Reinos",
  "Toba Wei": "Wei do Norte (Tuoba)", "Sui Empire": "Dinastia Sui", "Tang Empire": "Dinastia Tang", "Yueban": "Yueban", "Hainan": "Hainan", "Nan-Zhao": "Nanzhao", "Nan Chao": "Nanzhao",
  "Gojoseon": "Gojoseon", "Koguryo": "Goguryeo", "Paekche": "Baekje", "Silla": "Silla", "Silia": "Silla", "Gaya": "Gaya", "Parhae": "Balhae", "Yamato": "Yamato", "Japan": "Japão",
  "Funan": "Funan", "Chen-La": "Chenla", "Champa": "Champa", "Dvaravati": "Dvaravati", "Lavo": "Lavo", "Mon state": "Reino mon", "Pyu state": "Cidades-Estado pyu", "Arakan": "Arracão",
  "Mataram": "Mataram", "Srivijaya Empire": "Império Srivijaya", "minor states": "Pequenos Estados", "minor states under Indian influence": "Pequenos Estados de influência indiana",
  "Tuʻi Tonga Empire": "Império Tu'i Tonga",
  // África
  "Axum": "Reino de Axum", "Damot": "Damot", "Nobatia": "Nobácia", "Makkura": "Macúria", "Alwa": "Alódia", "Bega": "Beja", "Empire of Ghana": "Império de Gana", "Ghana": "Império de Gana",
  "Kanem": "Kanem", "Vazimba": "Vazimba",
  // Américas
  "Olmec": "Olmecas", "Zapotec": "Zapotecas", "Monte Albán": "Monte Albán", "Teotihuacan": "Teotihuacan", "Maya chiefdoms and states": "Chefaturas e Estados maias",
  "Maya states": "Estados maias", "Maya city-states": "Cidades-Estado maias", "Veracruz civilization": "Civilização de Veracruz", "Mixtecs": "Mixtecas", "Toltec Empire": "Império Tolteca",
  "Mesoamerican city-states and chiefdoms": "Cidades-Estado e chefaturas mesoamericanas", "Paracas": "Cultura Paracas", "Nazca": "Cultura Nazca", "Moche": "Cultura Moche",
  "Huari Empire": "Império Huari", "Tiahuanaco Empire": "Tiwanaku",
};

// correções por mapa (mesmo formato dos eventos de hist-old.mjs: r renomeia, m funde, o dá o dono), com a fonte.
// Fontes: W = Wikipedia em inglês (artigo citado); C = Cliopatria (Seshat Global History Databank), polígonos por ano;
// a revisão completa, com as citações, está em /mnt/project-files/docs/revisao-mapas-antigos.md
/** a name out of its time: the area joins the unnamed land of the map */
const gone = (...keys) => keys.map((k) => ({ r: { [k]: null }, m: [null, "blank", ["_null_old", k]] }));
/** [key] becomes part of [into] (keeps the name of [into]) */
const into = (key, target) => ({ m: [null, "blank", [target, key]] });
const rn = (key, name) => ({ r: { [key]: name } });
const JOMON = (y) => [{ m: ["Cultura Jōmon", "blank", ["Jōmon", "Late Jomon culture", "Ainu"]] }]; // W Jōmon period: c. 14.000–300 a.C., Hokkaido incluído; W Ainu people: cultura aino só do séc. XIII
export const FIX_OLD = {
  [-10000]: [...gone("Austronesians", "Okhotsk culture")], // W Okhotsk culture: desde o séc. V d.C. // W Austronesian peoples: saída de Taiwan c. 3000–1500 a.C.
  [-8000]: [...gone("Austronesians", "Okhotsk culture", "Bantu")], // W Bantu expansion: c. 4000 a.C.–500 d.C.
  [-5000]: [
    ...gone("Austronesians", "Namazga", "Naquada I", "Norte Chico", "Dimini", "Dapenkeng culture", "Hurrian Kingdoms"),
    // W: Namazga I 4800 a.C.; Naqada I c. 3900 a.C.; Norte Chico 3500–1800 a.C.; Dimini c. 4800 a.C.; Dapenkeng 3500–2500 a.C.; hurritas no 3º milênio a.C.
    ...gone("Bantu", "Elam", "Valdivia", "Ghassul"), // W: expansão banta desde c. 4000 a.C.; Elam 3200–539 a.C.; Valdívia 3800/3500–1500 a.C.; Ghassul c. 4400–3800 a.C.
    ...gone("Funnel-Beaker", "Early combware"), // W: Funnelbeaker c. 4100–2800 a.C.; cerâmica penteada c. 4200–2000 a.C.
    ...gone("Kelteminar"), // polígono sobre a Nova Zelândia (a cultura de Kelteminar é da Ásia Central, já desenhada no mesmo mapa)
    ...JOMON(),
  ],
  [-4000]: [
    ...gone("Austronesians", "Indus valley civilization", "Cycladic", "Hurrian Kingdoms", "Norte Chico", "Elam", "Kerma", "Minoan"),
    // W: Elam desde c. 3200 a.C.; Kerma desde c. 2500 a.C.; minoica c. 3100–1100 a.C.
    // W: Indus 3300–1300 a.C.; cicládica 3100–1000 a.C.; Norte Chico desde 3500 a.C.
    rn("Egypt", "Cultura de Nacada (Egito pré-dinástico)"), // W Naqada culture: "Chalcolithic Predynastic Egypt (c. 4000–3000 BC)"; unificação c. 3100 a.C.
    ...JOMON(),
  ],
  [-3000]: [...gone("Austronesians"), ...JOMON()], // W: em 3000 a.C. os austronésios só estavam em Taiwan
  [-2000]: [...gone("Afanasevo", "Dakapeng culture", "Thai", "Ur"), // W Ur: cidade-Estado até c. 2004 a.C.
    ...JOMON()], // W: Afanasievo até 2500 a.C.; Dapenkeng até 2500 a.C.; povos tais não no centro da China
  [-1500]: [
    rn("Zhoa", "Dinastia Shang"), // W Shang dynasty c. 1600–1046 a.C.; Zhou só desde 1046 a.C.; C: Shang
    ...gone("Illyrians", "Cimerians", "Chorrera", "Kingdom of David and Solomon", "Urartu", "Arameans", "Wu", "Kush", "Burmese", "Celtiberians", "Guanches", "Saba"),
    // W: bamares migraram do Tibete entre 600 e 800 d.C.; celtiberos desde o séc. VI a.C.; guanches chegaram no 1º milênio a.C.; Sabá c. 1000–800 a.C. a 275 d.C.
    // W: monarquia unida c. 1047–930 a.C.; Urartu 860–590 a.C.; arameus desde o fim do séc. XII a.C.; Wu ganhou força no séc. VI a.C. (fundação lendária no séc. XII a.C.); Kerma absorvida pelo Egito c. 1500 a.C., reino de Kush independente só depois de c. 1070 a.C. // W: ilírios desde o séc. VI a.C.; cimérios c. 714 a.C.; Chorrera 1300–300 a.C.
    ...JOMON(),
  ],
  [-1000]: [rn("Hittites", "Estados neo-hititas"), ...gone("Burmese", "El Paraiso"), // W El Paraíso: 3790–3065 cal AP (até c. 1100 a.C.)
    // W Hittites: império c. 1650–1190 a.C.; estados neo-hititas até o séc. VIII a.C.
    rn("Zhoa", "Dinastia Zhou"), ...gone("Illyrians", "Cimerians", "Chinchoros"), ...JOMON()], // W: Chinchorro até 1500 a.C.
  [-700]: [
    rn("Zhoa", "Estados de Zhou"), ...gone("Chinchoros"), ...JOMON(),
    ...gone("Kingdom of David and Solomon", "Hittites", "Burmese", "El Paraiso"), // W: monarquia unida até c. 930 a.C.; hititas até c. 1190 a.C. (neo-hititas até o séc. VIII a.C.)
    rn("La Tène culture", "Cultura de Hallstatt"), // W: La Tène desde c. 450 a.C.; Hallstatt 1200–450 a.C.
    rn("Egypt", "Egito (dinastia cuxita)"), // C: Reino de Cuxe; 25ª dinastia (cuxita) no Egito
  ],
  [-500]: [...gone("Chinchoros", "El Paraiso"), ...JOMON()],
  [-400]: [...gone("Xiongnu"), ...JOMON(), rn("Hallstatt culture", "Cultura de La Tène")], // W: Hallstatt até 450 a.C., sucedida por La Tène // W Xiongnu: "from the 3rd century BC"
  [-323]: [...gone("Teotihuacan", "Ainu", "Yue")], // W Yue (state): conquistado por Chu em 333 a.C. // W Teotihuacan: fundada c. 100 a.C.
  [-300]: [...gone("Teotihuacan", "Nabatean Kingdom", "Ainu", "Yue")], // W Nabataean Kingdom: "from the mid-3rd century BC"
  [-200]: [...gone("Teotihuacan", "Arakan", "Ainu")], // W Arakan: "first states can be traced to the 4th century"
  [-100]: [
    ...gone("Arakan", "Swift Creek Culture", "Ainu", "Mauryan Empire", "Kushan Empire"), // W Maurya até 185 a.C.; Kushan c. 30–375 d.C. // W Swift Creek c. 100–800 d.C.
    into("Nan-Yue", "Han Empire"), into("Min-Yue", "Han Empire"), // W Nanyue até 111 a.C.; C: Han em 100 a.C.
    into("Hövsgöl Nuur", "Xiongnu"), // C: Xiongnu
  ],
  [-1]: [
    ...gone("Moche", "Arakan", "Ainu"), // W Moche c. 100–800 d.C.
    rn("Suren Kingdom", "Indo-citas"), // W Indo-Parthian kingdom desde 19 d.C.; C: Indo-Scythians
    rn("Judea", "Judeia (etnarquia de Arquelau)"), // W Judaea: província romana só desde 6 d.C.; Herodes morreu em 4 a.C.
  ],
  100: [...gone("Arakan", "Ainu")],
  200: [...gone("Ainu")],
  300: [rn("Parthian Empire", "Império Sassânida"), into("Han Zhao", "Jin"), ...gone("Ainu", "Satavahanihara")], // C: Sasanian Empire; W Sixteen Kingdoms: desde 304 (Han Zhao)
  400: [rn("Persia", "Império Sassânida"), into("Suren Kingdom", "Persia"), ...gone("Ainu", "Meroe", "Satavahanihara")], // W Satavahana até c. 224 // W Kingdom of Kush: fim c. 350 d.C. // W Indo-Parthian até 226; C: Sasanian Empire
  500: [
    rn("Jin Empire", "Qi do Sul"), // W Jin (266–420) até 420, Liang desde 502; C: Southern Qi
    rn("Western Roman Empire", "Reinos britânicos"), ...gone("Ainu", "Poverty point culture", "Tuʻi Tonga Empire", "Lavo"), // W Lavo Kingdom: 648; // W Poverty Point 1700–1100 a.C.; Tuʻi Tonga c. 950; // o polígono é a Grã-Bretanha; C: Brythons; o Império do Ocidente acabou em 476
  ],
  600: [...gone("Thai Kingdoms", "Ainu", "Ostrogoths", "Tuʻi Tonga Empire", "Mataram")], // W Mataram desde 732 // W Ostrogothic Kingdom: 493–553 // W Ngoenyang desde 638
  700: [
    rn("Sui Empire", "Dinastia Tang"), // W Sui 581–618, Tang 618–907; C: Tang
    ...gone("Nan-Zhao"), // W Nanzhao desde 738
    into("Sasanian Empire", "Umayyad Caliphate"), into("Sasanian dependencies", "Umayyad Caliphate"), // C: Umayyad Caliphate
    into("Huns", "Khazars"), // C: Khazaria
    into("Cheras", "Pandyas"), into("Cholas", "Pandyas"), // W Chera até o séc. V; C: Pandya
    into("Paekche", "Silla"), // C: Unified Silla
    rn("Eastern Roman Empire", "Império Bizantino"),
    ...gone("Koguryo"), // W Goguryeo: derrotado por Silla e Tang em 668
    rn("Ainu", "Cultura Satsumon"), // W Satsumon culture: 700–1200, norte de Honshu e sul de Hokkaido; nome aino só no séc. XIII
  ],
  800: [rn("Ainu", "Cultura Satsumon"), ...gone("Vallabhi", "Volga Bulgars")], // W Maitraka (Valabhi) até 776; Bulgária do Volga desde o fim do séc. IX
};
// rodada 5 (1/12): mais nomes fora de época, por mapa
const CUR = () => gone("Curonians"); // W Curonians: "5th–16th centuries" d.C.
const POM = () => gone("Pomeranian culture", "Pomeranian culture "); // W Pomeranian culture: séc. VII a III a.C. (sucedida c. 200–150 a.C.)
const MORE = {
  [-500]: [...CUR()], [-400]: [...CUR()], [-323]: [...CUR()], [-300]: [...CUR()], [-200]: [...CUR()],
  [-100]: [...CUR(), ...POM()], [-1]: [...CUR(), ...POM()],
  100: [...CUR(), ...POM(), ...gone("Milograd culture")], // W Milograd: séc. VII a.C. ao séc. I d.C.
  500: [...gone("Marksville Culture")], // W Marksville: 100 a.C.–400 d.C.
  800: [...gone("Beothuk")], // W Beothuk: cultura formada c. 1500 d.C.
};
for (const [y, l] of Object.entries(MORE)) FIX_OLD[y].push(...l);
// fronteiras corrigidas pela Cliopatria onde o historical-basemaps erra (formas: gen-ancient-borders.py; ver tools/README)
// W: Partia toma a Mesopotâmia em 141 a.C. e os selêucidas ficam só na Síria; Osroena reino cliente (132 a.C.–214 d.C.); fronteira romana no
// Eufrates até Trajano/Severo; Paz de Nísibis (299); Wei do Norte com Xuzhou desde 466; Aquitânia e Provença visigodas até 507/508; Sicília
// ostrogoda desde 491; Dara/Tur Abdin romanos; Espoleto lombardo desde c. 576; Ligúria bizantina até 643; Bética visigoda desde 584 (Spania só
// no litoral); Armênia romana pelo tratado de 591 e omíada na década de 690; Panônia franca depois de 796; Nanzhao e Pala fora do Tibete.
const BORDERS = {
  [-100]: [into("ANT partia-bc100", "Parthia")],
  [-1]: [into("ANT partia-bc1", "Parthian Empire"), rn("ANT osroena-bc1", "Reino de Osroena")],
  [100]: [into("ANT partia-100", "Parthian Empire"), rn("ANT osroena-100", "Reino de Osroena")],
  [200]: [into("ANT partia-200", "Parthian Empire"), rn("ANT osroena-200", "Reino de Osroena")],
  [300]: [into("ANT roma-mesopotamia-300", "Rome (Diocletianus)")],
  [500]: [into("ANT wei-500", "Toba Wei"), into("ANT visigodos-aquitania-500", "Visigoths"), into("ANT visigodos-provenca-500", "Visigoths"), into("ANT ostrogodos-sicilia-500", "Ostrogoths"), into("ANT bizancio-mesopotamia-500", "Eastern Roman Empire")],
  [600]: [into("ANT lombardos-600", "Lombard principalities"), into("ANT bizancio-liguria-600", "Eastern Roman Empire"), into("ANT visigodos-betica-600", "Visigothic Kingdom"), into("ANT bizancio-armenia-600", "Eastern Roman Empire")],
  [700]: [into("ANT lombardos-700", "Lombard principalities"), into("ANT omiadas-armenia-700", "Umayyad Caliphate")],
  [800]: [into("ANT francos-panonia-800", "Carolingian Empire"), into("ANT nanzhao-800", "Nan Chao"), into("ANT pala-800", "Palas")],
};
for (const [y, l] of Object.entries(BORDERS)) FIX_OLD[y].push(...l);
// "pertence a" por mapa: chave da fonte -> dono, só onde a subordinação política está confirmada
export const OWN_OLD = {
  [-1]: { "Judea": "Império Romano" }, // cliente de Roma
  200: { "ANT osroena-200": "Império Romano" }, // W Osroene: cliente romano, província em 214
};
