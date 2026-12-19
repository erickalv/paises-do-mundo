// Anos antes de 840 no mapa de 1900 revisado ano a ano (situação em 31/dez de cada ano). Vêm depois de todos os outros
// eventos de EVENTS[1900] (hist-old.mjs e hist-fixes.mjs), então vencem no mesmo ano. A régua só mostra os anos de
// OPEN_FROM (hist-modern.mjs) em diante; antes vale o mapa antigo do historical-basemaps.
// Cada rodada (uma década, de trás para frente) cruza a lista do ano com a Cliopatria, o OpenHistoricalMap e os mapas
// de 700/800/900 do historical-basemaps; os anos de cada mudança vêm da en.wikipedia (título do artigo no comentário).
const perYear = (y0, y1, e) => Array.from({ length: y1 - y0 + 1 }, (_, i) => ({ y: y0 + i, y1: y0 + i, ...e }));
/** dá nome (sem bandeira) e dono ("pertence a") a uma unidade, cuja raiz é a chave */
const named = (y0, y1, key, name, owner = null) => perYear(y0, y1, { r: { [key]: name }, f: { [key]: "blank" }, o: { [key]: owner } });
/** junta chaves ao grupo de root, mantendo o nome do grupo */
const join = (y0, y1, root, ...keys) => perYear(y0, y1, { m: [null, null, [root, ...keys]] });
/** junta as chaves numa unidade com nome novo */
const merge = (y0, y1, name, keys, owner = null) => perYear(y0, y1, { m: [name, "blank", keys], o: { [keys[0]]: owner } });

// nomes das camadas geradas (hist-gaps.mjs, hist-sa/na/au.mjs) trocados nos anos antes de 840: [nome, ano0, ano1, nome novo]
export const EARLY_RENAME = [
  // Expansão banta só desde c. 1500–1000 a.C. a partir dos Camarões (Bantu expansion); antes caçadores-coletores
  ["Povos bantos", -3100, -1001, "Caçadores-coletores e outros povos da África central e austral"],
  ["Povos bantos e reinos locais", -3100, -1001, "Caçadores-coletores e outros povos da África central e austral"],
  // Kanem: o nome Kanem-Bornu é do séc. XIV em diante (Kanem Empire, c. 700–1387)
  ["Império de Kanem-Bornu", 700, 839, "Império de Kanem"],
  ["Império de Kanem-Bornu", -3100, 699, "Lago Chade (povos locais)"], // Kanem c. 700 (Kanem Empire),
  // Canato Caracânida só desde 840 (Kara-Khanid Khanate); antes, no Pamir, povos locais
  ["Canato Caracânida", -3100, 839, "Pamir (povos locais)"],
  // Chimor (Chimú) só c. 900–1470 (Chimor); antes, na costa do Peru, Moche (c. 100–700), Lima e, depois, os wari (Wari Empire)
  ["Chimú", -3100, -801, "Costa do Peru (povos locais)"], // Paracas c. 800 a.C.
  ["Chimú", -800, -100, "Costa do Peru (Paracas e outros povos)"], // Nazca c. 100 a.C.
  ["Chimú", -99, 99, "Costa do Peru (Nazca e outros povos)"], // Moche e Lima só c. 100
  ["Chimú", 100, 699, "Costa do Peru (Moche, Lima e outros povos)"],
  ["Chimú", 700, 839, "Costa do Peru (povos locais e Império Wari)"],
  // Wari c. 500–1000 (Wari Empire)
  ["Wari", -3100, 499, "Andes centrais (povos indígenas)"],
  // Núbia: Kush (Meroé) até c. 350, conquistado por Axum (Kingdom of Kush); Macúria e Alódia só como reinos cristãos do séc. VI
  // em diante (Makuria, Alodia); Takrur c. 800 (Takrur)
  ["Reino da Macúria", -3100, -1501, "Reino de Kerma (Kush)"], // Kerma destruída por Tutmés I, c. 1500 (Kerma culture)
  ["Reino da Macúria", -1500, -1070, "Núbia (Kush, sob o Egito)"], // vice-reino egípcio até o fim do Novo Império
  ["Reino da Macúria", -1069, -786, "Núbia (chefias locais de Kush)"],
  ["Reino da Macúria", -785, -591, "Reino de Kush (Napata)"], // Alara, c. 785; capital em Meroé só desde o séc. VI a.C.
  ["Reino da Macúria", -590, 349, "Reino de Kush (Meroé)"],
  ["Reino da Macúria", 350, 499, "Núbia (reinos pós-meroíticos)"],
  ["Reino de Alódia", -3100, -786, "Núbia (chefias locais de Kush)"],
  ["Reino de Alódia", -785, -591, "Reino de Kush (Napata)"],
  ["Reino de Alódia", -590, 349, "Reino de Kush (Meroé)"],
  ["Reino de Alódia", 350, 499, "Núbia (reinos pós-meroíticos)"],
  ["Reino de Tekrur", -3100, 799, "Vale do Senegal (povos locais)"],
  // Gana só c. 300 (Ghana Empire)
  ["Império do Gana", -3100, 299, "Agricultores de cereais da África Ocidental"],
  // camadas geradas com nomes que desciam até o piso: sultanatos (islã no arquipélago só desde o séc. XIII), reinos hindus e budistas
  // de Bornéu (Kutai, c. 400), ainus (cultura Ainu do séc. XIII), cidades suaílis (costa suaíli desde c. 800)
  ["Sultanatos malaios", -3100, 839, "Povos papuas"],
  ["Tribos mongóis", -3100, 499, "Povos da Sibéria oriental"], // tribos mongóis (shiweis) só no séc. VI
  ["Pequenos reinos hindus e budistas", -3100, 399, "Bornéu (povos locais)"],
  ["Ainus", -3100, 839, "Sacalina (povos locais)"],
  ["Cidades-Estado suaílis", -3100, -1, "Costa oriental africana (povos locais)"], // portos de comércio (Azânia) só no Périplo, séc. I
  ["Cidades-Estado suaílis", 0, 699, "Costa oriental africana (povos locais e portos de comércio)"],
];

export const EARLY = [
  // ---------------- rodada 830–839
  // Califado Abássida: capital em Samarra de 836 a 892 (Samarra); antes Bagdá (fundada em 762)
  ...named(762, 835, "IQ Baghdad", "Califado Abássida (capital em Bagdá)"),
  // Cabul: xás turcos até ~822, depois xás hindus (Turk Shahis; Hindu Shahis); Zabulistão (Gázni) com os zumbis até 870 (Turk Shahis)
  ...named(665, 821, "Kabul", "Cabul e Zabulistão (xás turcos e zumbis)"),
  ...named(822, 869, "Kabul", "Cabul e Zabulistão (xás hindus e zumbis)"),
  // Grande Morávia: Mojmir I toma Nitra e expulsa Pribina por volta de 833 (Great Moravia); antes, principado dos morávios
  ...named(-3100, 832, "CZ Moravia", "Morávia (morávios)"),
  // a Frância Oriental só existe desde o Tratado de Verdun (843)
  ...named(833, 842, "Hungary", "Bacia dos Cárpatos (Bulgária, Império Carolíngio e Grande Morávia)"),
  // Sicília: desembarque aglábida em Mazara em jun/827, Palermo em set/831 (Muslim conquest of Sicily)
  ...named(827, 830, "Two Sicilies", "Sul da Itália (bizantinos e lombardos) e Sicília (invasão aglábida desde 827)"),
  ...named(571, 826, "Two Sicilies", "Sul da Itália (bizantinos e lombardos) e Sicília bizantina"),
  // Creta: tomada pelos exilados andalusinos em 824 ou 827/828 (Emirate of Crete)
  ...named(824, 827, "Crete", "Creta (disputada entre bizantinos e exilados andalusinos)"),
  ...join(-66, 823, "Ottoman Empire", "Crete"),
  // ---------------- rodada 800–829 (e nomes que desciam de 840 em diante)
  // Pérsia e Coraçone: governadores abássidas; Tahir governador do Coraçone em 821 (Tahirid dynasty)
  ...named(750, 820, "Persia", "Pérsia (Califado Abássida)"),
  ...named(821, 839, "Persia", "Pérsia (Califado Abássida; Coraçone com os Taíridas)"),
  // Transoxiana: os filhos de Asad ibn Saman governadores em 819 (Samanid Empire)
  ...merge(750, 818, "Transoxiana (Califado Abássida)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  // Corásmia: afríguidas sob os califas desde a conquista de Qutayba (712); vassalos dos samânidas só no início do séc. X (Afrighids)
  ...named(712, 899, "Khiva", "Corásmia (xás afríguidas, sob os califas)"),
  ...named(305, 711, "Khiva", "Corásmia (xás afríguidas)"),
  // Norte da Índia: os xás turcos (Cabul e Gandara) caem por volta de 822 (Turk Shahis)
  ...named(750, 821, "India", "Norte da Índia (xás turcos em Gandara; Pratiharas, Chahamanas e outros reinos)"),
  // Califado Abássida: guerra civil 811–813; al-Ma'mun em Merv até ago/819; anticalifa Ibrahim em Bagdá 817–819 (Al-Ma'mun)
  ...named(811, 812, "IQ Baghdad", "Califado Abássida (guerra civil entre al-Amin e al-Ma'mun)"),
  ...named(813, 816, "IQ Baghdad", "Califado Abássida (califa al-Ma'mun em Merv)"),
  ...named(817, 818, "IQ Baghdad", "Califado Abássida (anticalifa Ibrahim em Bagdá; al-Ma'mun em Merv)"),
  // Pamplona: protegida pelos francos em 806, Luís em Pamplona em 812, de volta à esfera de Córdoba depois de 816;
  // Íñigo Arista em 824 (Kingdom of Pamplona)
  ...named(816, 823, "ES Navarra", "Pamplona (bascos, na esfera do Emirado de Córdoba)"),
  ...named(806, 815, "ES Navarra", "Pamplona (bascos, sob proteção franca)"),
  ...named(799, 805, "ES Navarra", "Pamplona (bascos; disputada entre francos e Córdoba)"),
  // Aragão: Aureolo (807–809), Aznar Galíndez vassalo dos francos até 820; García, o Mau, com tropas de Pamplona (County of Aragon)
  ...named(820, 823, "ES Aragon", "Condado de Aragão (García, o Mau, aliado de Pamplona)"),
  ...named(807, 819, "ES Aragon", "Condado de Aragão (vassalo dos francos)"),
  // Malwa: os Rashtrakutas expulsam os Pratiharas entre 808 e 812 (Paramara dynasty)
  ...named(808, 811, "IN Malwa", "Malwa (disputada entre Pratiharas e Rashtrakutas)"),
  ...named(730, 807, "IN Malwa", "Malwa (Gurjara-Pratiharas)"), // Nagabhata I, c. 730 (Gurjara-Pratihara dynasty)
  ...named(500, 729, "IN Malwa", "Malwa (reinos locais)"),
  // Sul da Índia: Rashtrakutas desde 753; os Cholas voltam só com Vijayalaya (Thanjavur, 848)
  ...named(753, 847, "Mysore", "Sul da Índia (Rashtrakutas, Pallavas e Pandyas)"),
  // Bacia dos Cárpatos: chefes ávaros rendidos aos francos em 796; Bulgária toma o leste (Transilvânia) em 804 (Avar Khaganate)
  ...named(796, 803, "Hungary", "Bacia dos Cárpatos (ávaros submetidos aos francos)"),
  // Holstein (Nordalbíngia): Bornhöved (798) e terras dadas aos obotritas; Esesfeld (809) e Heiligen (811) (Nordalbingia)
  ...named(809, 842, "Duchy of Holstein", "Holstein (Nordalbíngia, Império Carolíngio)"),
  ...named(798, 808, "Duchy of Holstein", "Holstein (obotritas, aliados dos francos)"),
  ...named(-3100, 797, "Duchy of Holstein", "Holstein (saxões nordalbíngios)"),
  // Sardenha: separação de fato de Bizâncio a partir de 827 (Byzantine Sardinia); antes, arcontado bizantino
  ...named(534, 826, "Italy", "Sardenha (arcontado bizantino)"),
  // Camboja: Jayavarman II proclamado em 802 (Khmer Empire); antes, os reinos de Chenla
  ...named(627, 801, "Cambodia", "Camboja (reinos de Chenla)"),
  // Havaí: chegada dos polinésios entre 940 e 1200 (Settlement of Hawaii); antes, desabitado
  ...named(-3100, 939, "Kingdom of Hawaii", "Ilhas Havaianas (desabitadas)"),
  // Sind: governadores abássidas até os Habbaridas (854)
  ...named(750, 839, "Sind", "Sind (governadores abássidas)"),

  // ---------------- rodadas 700–799
  // Francos: Pepino de Herstal morre em dez/714; guerra civil até 718; Teodorico IV morre em 737 e o trono fica vago até
  // Quilderico III (743); Pepino, o Breve, rei em nov/751, morre em set/768; Carlomano morre em dez/771; Pavia cai em jun/774
  // (Charles Martel, Pepin the Short, Carloman I, Siege of Pavia). Anexações: Frísia média em 734 (Battle of the Boarne);
  // Alamânia em 746 (Blood court at Cannstatt); Septimânia em 759 (Siege of Narbonne); Aquitânia em 768 (morte de Waifer;
  // Duchy of Aquitaine); lombardos em 774 (Córsega também: History of Corsica); saxões batizados em 785 (Saxon Wars);
  // Baviera, Ístria e Carantânia em 788 (Tassilo III); Baixa Áustria tomada aos ávaros em 791–796 (Avar–Frankish wars).
  ...(() => {
    const BASE = ["France", "Artois", "Calais", "Normandy", "Paris", "FR Anjou", "FR Comtat", "FR Provence", "Grasse", "Alsace-Lorraine",
      "Lorraine", "Franche-Comte", "Savoy and Nice", "Nice", "Geneva", "Switzerland", "Valais", "Belgium", "French Flanders", "Luxembourg",
      "Palatinate", "Rhine Left", "Grand Duchy of Hesse", "Electorate of Hesse", "Duchy of Nassau", "Waldeck", "Thuringian states"];
    const ADD = [
      [734, ["Netherlands", "Dutch East"]],
      [746, ["Kingdom of Württemberg", "Grand Duchy of Baden"]],
      [759, ["FR Septimania", "Roussillon"]],
      [768, ["FR Aquitaine", "Guyenne", "FR Poitou"]],
      [774, ["Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Liguria", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca",
        "Duchy of Modena", "Corsica", "Umbria"]],
      [785, ["Kingdom of Hanover", "Duchy of Brunswick", "Bremen-Verden", "Free City of Bremen", "Free City of Hamburg",
        "Grand Duchy of Oldenburg", "Lippe", "Schaumburg-Lippe", "NRW"]],
      [788, ["Kingdom of Bavaria", "Tyrol", "Salzburg", "Austria Hungary", "Illyria"]],
    ];
    const NAME = [[700, 714, "Reino dos Francos (merovíngios; prefeito Pepino de Herstal)"], [715, 717, "Reino dos Francos (guerra civil)"],
      [718, 736, "Reino dos Francos (merovíngios; prefeito Carlos Martel)"], [737, 740, "Reino dos Francos (Carlos Martel; trono vago)"],
      [741, 742, "Reino dos Francos (prefeitos Carlomano e Pepino; trono vago)"], [743, 750, "Reino dos Francos (Quilderico III; prefeito Pepino, o Breve)"],
      [751, 767, "Reino dos Francos (Pepino, o Breve)"], [768, 770, "Reino dos Francos (Carlos Magno e Carlomano)"],
      [771, 773, "Reino dos Francos (Carlos Magno)"], [774, 799, "Reino dos Francos e dos Lombardos (Carlos Magno)"]];
    const out = [];
    for (let y = 700; y <= 799; y++) {
      const keys = [...BASE, ...ADD.filter(([a]) => a <= y).flatMap(([, k]) => k)];
      out.push(...merge(y, y, NAME.find(([a, b]) => a <= y && y <= b)[2], keys));
    }
    return out;
  })(),
  ...merge(-3100, 733, "Frísia (frísios; terras francas ao sul)", ["Netherlands", "Dutch East"]),
  ...merge(506, 745, "Ducado da Alamânia", ["Kingdom of Württemberg", "Grand Duchy of Baden"]),
  ...merge(-3100, 784, "Saxônia (saxões)", ["Kingdom of Hanover", "Duchy of Brunswick", "Bremen-Verden", "Free City of Bremen",
    "Free City of Hamburg", "Grand Duchy of Oldenburg", "Lippe", "Schaumburg-Lippe", "Altmark"]),
  ...named(-3100, 784, "NRW", "Baixo Reno (francos) e Vestfália (saxões)"),
  ...merge(555, 787, "Ducado da Baviera (Agilolfingos)", ["Kingdom of Bavaria", "Tyrol", "Salzburg"]),
  // Carantânia sob a Baviera desde c. 743 (Carantania); Ístria bizantina até 788 (March of Istria)
  ...named(590, 742, "Austria Hungary", "Carantânia (eslavos; Alta Áustria bávara)"),
  ...named(743, 787, "Austria Hungary", "Carantânia (eslavos, sob a Baviera; Alta Áustria bávara)"),
  ...named(568, 787, "Illyria", "Carníola (eslavos) e Ístria (Império Bizantino)"),
  ...named(568, 795, "Hungary", "Canato Ávaro"),
  ...join(-3100, 795, "Hungary", "AT Niederosterreich"),
  ...named(568, 795, "HR Croatia", "Croácia Panônica (eslavos, sob os ávaros)"),
  ...named(-3100, 798, "FR Bretagne", "Bretanha (reinos bretões)"), // submissão em 799 (Brittany (administrative region): history)
  // Aquitânia: Odo, Hunaldo e Waifer; guerra com Pepino de 760 a 768 (Duchy of Aquitaine, Waifer)
  ...merge(660, 759, "Ducado da Aquitânia", ["FR Aquitaine", "Guyenne", "FR Poitou"]),
  ...merge(760, 767, "Ducado da Aquitânia (em guerra com Pepino, o Breve)", ["FR Aquitaine", "Guyenne", "FR Poitou"]),
  // Septimânia: Narbonne cai em 719–720; Nîmes, Maguelone e Béziers passam a Pepino em 752; Narbonne em 759 (Septimania)
  ...merge(752, 758, "Septimânia (disputada; Narbonne muçulmana)", ["FR Septimania", "Roussillon"]),
  // Itália: Reino dos Lombardos até 774; Ravena tomada em 751; Doação de Pepino em 756 (Exarchate of Ravenna, Donation of Pepin);
  // Córsega lombarda c. 725 (History of Corsica)
  ...(() => {
    const out = [];
    for (let y = 700; y <= 773; y++) {
      const keys = ["Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Liguria", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena"];
      if (y >= 725) keys.push("Corsica");
      if (y >= 751 && y <= 755) keys.push("Romagna", "Marche and Umbria");
      out.push(...merge(y, y, "Reino dos Lombardos", keys));
    }
    return out;
  })(),
  ...named(534, 724, "Corsica", "Córsega (Império Bizantino)"),
  ...named(571, 773, "Umbria", "Ducado de Espoleto (lombardo)"),
  ...merge(584, 750, "Exarcado de Ravena (Império Bizantino)", ["Romagna", "Marche and Umbria"]),
  ...named(584, 755, "Papal States", "Ducado de Roma (papado; Império Bizantino)"),
  // Hispânia: Guadalete (jul/711), Mérida (712), Tudmir e Saragoça (713), Galícia e Pamplona (714), Barcelona (719),
  // Narbonne (720); Ardo, último rei visigodo (713–721); Pelágio nas Astúrias (718; Covadonga em 722); assentamento
  // muçulmano recua para o sul do Douro c. 740; Yusuf al-Fihri (747–756); Abd al-Rahman I emir em 756; Girona franca em 785
  // (Umayyad conquest of Hispania, Kingdom of Asturias, Emirate of Córdoba, Marca Hispanica)
  ...(() => {
    const out = [];
    const SOUTH = ["ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo"];
    const ALL = ["Spain", "Portugal", "PT Lisbon", "PT South", ...SOUTH, "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza",
      "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria", "Catalonia", "FR Septimania", "Roussillon"];
    const muslim = (y) => {
      if (y < 711) return [];
      let k = [...SOUTH];
      if (y >= 712) k.push("ES Extremadura", "PT South");
      if (y >= 713) k.push("ES Zaragoza", "ES Lleida", "ES Tortosa", "Valencia", "ES Douro Sul", "ES Soria");
      if (y >= 713) k.push("ES Aragon");
      if (y >= 714) k.push("PT Lisbon");
      if (y >= 714 && y <= 717) k.push("Spain");
      if (y >= 714 && y <= 739) k.push("Portugal");
      if (y >= 719 && y <= 784) k.push("Catalonia");
      if (y >= 720 && y <= 751) k.push("FR Septimania", "Roussillon");
      if (y >= 714) k.push("ES Murcia");
      return k;
    };
    for (let y = 700; y <= 799; y++) {
      const m = muslim(y);
      if (m.length) out.push(...merge(y, y, y <= 713 ? "Al-Andalus (conquista omíada)" : y <= 749 ? "Al-Andalus (Califado Omíada)"
        : y <= 755 ? "Al-Andalus (governador Yusuf al-Fihri)" : "Emirado de Córdoba", m));
      if (y <= 720) {
        const v = ALL.filter((k) => !m.includes(k) && !(y >= 713 && ["ES Murcia", "ES Navarra"].includes(k)) && !(y >= 711 && y >= 718 && k === "Spain"));
        const nm = y <= 710 ? "Reino Visigodo" : y <= 712 ? "Reino Visigodo (em colapso)" : y <= 718 ? "Reino Visigodo (Ardo; Tarraconense e Septimânia)"
          : "Septimânia (Ardo, último rei visigodo)";
        if (v.length) out.push(...merge(y, y, nm, y >= 713 ? v.filter((k) => ["Catalonia", "FR Septimania", "Roussillon"].includes(k)) : v));
      }
    }
    return out;
  })(),
  ...named(713, 713, "ES Murcia", "Tudmir (Teodomiro, sob os omíadas)"), // depois, a Córdoba liga Múrcia ao resto de al-Andalus
  ...named(713, 713, "ES Navarra", "Pamplona (bascos)"),
  ...named(714, 798, "ES Navarra", "Pamplona (bascos, sob os omíadas)"),
  ...named(713, 713, "Spain", "Galícia, Astúrias e Cantábria (fim do Reino Visigodo)"),
  ...merge(713, 713, "Centro e norte de Portugal (fim do Reino Visigodo)", ["Portugal", "PT Lisbon"]),
  ...named(718, 799, "Spain", "Reino das Astúrias"),
  ...join(800, 806, "ES Andalusia", "ES Aragon"), // Aragão com Córdoba até o condado vassalo dos francos (807)
  ...named(785, 800, "Catalonia", "Catalunha (disputada: Girona franca, Barcelona muçulmana)"),
  // Bulgária: expansão para a Macedônia só com Presiano (836–852) (Presian I of Bulgaria)
  ...merge(681, 836, "Império Búlgaro", ["Bulgaria"]),
  ...merge(600, 836, "Macedônia (esclavínias)", ["Kosovo and Macedonia", "MK North", "Serbia 1878 gains"]),
  // Califado Omíada até 750: Merv (fev/748), Kufa (set/749), al-Saffah (nov/749), Zab (jan/750), Damasco (abr/750)
  // (Abbasid Revolution); Marwan II governa de Harã desde 744 (Marwan II)
  ...named(661, 749, "Egypt", "Egito (Califado Omíada)"),
  ...named(661, 743, "Egyptian Syria", "Califado Omíada (capital em Damasco)"),
  ...named(744, 749, "Egyptian Syria", "Califado Omíada (Marwan II, em Harã)"),
  ...named(691, 748, "IQ Baghdad", "Iraque (Califado Omíada)"),
  ...named(749, 761, "IQ Baghdad", "Califado Abássida (sede em Kufa e Anbar)"),
  ...named(661, 746, "Persia", "Pérsia (Califado Omíada)"),
  ...named(747, 748, "Persia", "Pérsia (revolução abássida)"),
  ...named(749, 749, "Persia", "Pérsia (Califado Abássida)"),
  ...merge(661, 749, "Principado da Armênia (Califado Omíada)", ["Kars Oblast", "Erivan"]),
  ...named(661, 749, "North Yemen", "Iêmen (governadores omíadas)"),
  // Transoxiana: Qutayba toma Bukhara (709) e Samarcanda (712); turgueses nos anos 720–730; Nasr ibn Sayyar (738–748)
  // (Muslim conquest of Transoxiana)
  ...merge(560, 711, "Sogdiana (cidades-estado sogdianas)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(712, 719, "Transoxiana (Califado Omíada)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(720, 739, "Transoxiana (disputada entre omíadas e turgueses)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(740, 747, "Transoxiana (Califado Omíada)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(748, 749, "Transoxiana (revolução abássida)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  // Sind: Debal (711), morte de Dahir (712) (Muhammad ibn al-Qasim)
  ...named(632, 710, "Sind", "Sind (dinastia Chach)"),
  ...named(711, 711, "Sind", "Sind (conquista omíada)"),
  ...named(712, 749, "Sind", "Sind (governadores omíadas)"),
  // Magrebe: fihridas (745–757), carijitas em Cairuão (757–761), volta abássida em 761 (Ifriqiya); revolta berbere de 740;
  // berguatas (744), midráridas de Sijilmasa (757), rustâmidas (777), idríssidas (788)
  ...named(698, 744, "Tunisia", "Ifríquia (Califado Omíada)"),
  ...named(745, 756, "Tunisia", "Ifríquia (fihridas)"),
  ...named(757, 760, "Tunisia", "Ifríquia (carijitas)"),
  ...named(761, 799, "Tunisia", "Ifríquia (Califado Abássida)"),
  ...named(700, 739, "Algeria", "Magrebe central (tribos berberes, sob os omíadas)"),
  ...named(740, 776, "Algeria", "Magrebe central (tribos berberes)"),
  ...named(-3100, 707, "Morocco", "Marrocos (tribos berberes)"),
  ...named(708, 739, "Morocco", "Marrocos (Califado Omíada)"),
  ...named(740, 756, "Morocco", "Marrocos (berguatas e tribos berberes)"),
  ...named(757, 787, "Morocco", "Marrocos (berguatas, midráridas e tribos berberes)"),
  // Ásia central e Mongólia: Canato Uigur em 744 (Second Turkic Khaganate); carlucos em Suyab em 766; Anxi isolado desde 764
  // (Protectorate General to Pacify the West); Hexi tomado pelo Tibete desde 764 (Tibetan Empire)
  ...named(682, 743, "Mongolia", "Segundo Canato Turco"),
  ...named(692, 765, "Xinjiang", "Turquestão Oriental (Protetorado de Anxi, dinastia Tang; turgueses no Semirechye)"),
  ...named(766, 789, "Xinjiang", "Turquestão Oriental (Anxi, isolado da China; carlucos no Semirechye)"),
  ...named(618, 763, "CN Shaanxi", "Gansu e Ningxia (dinastia Tang)"),
  // China: Zhou de Wu Zetian até fev/705; An Lushan toma Luoyang (dez/755) e Chang'an (jul/756), retomadas em 757; fim em 763
  // (Wu Zetian, An Lushan rebellion)
  ...(() => {
    const T = ["CN Henan", "CN Guanzhong", "CN Shanxi", "CN Sichuan", "CN Hunan", "CN Zhejiang", "CN Fujian", "CN Guangdong", "CN Guangxi", "CN Hubei", "CN Jiangnan", "CN Jiangxi"];
    const out = [];
    for (let y = 700; y <= 762; y++) {
      const yan = y < 755 ? [] : y === 756 ? ["CN Henan", "CN Guanzhong"] : ["CN Henan"];
      out.push(...merge(y, y, y <= 704 ? "Dinastia Zhou (Wu Zetian)" : "Dinastia Tang", T.filter((k) => !yan.includes(k))));
      if (yan.length) out.push(...merge(y, y, "Yan (rebelião de An Lushan e Shi Siming)", [...yan, "Manchu Empire"]));
    }
    return out;
  })(),
  ...named(668, 760, "CN Liaodong", "Liaodong (Protetorado de Andong, dinastia Tang)"),
  ...named(-3100, 736, "Three Feudatories", "Yunnan (seis zhaos)"), // Nanzhao unifica os seis zhaos em 737–738 (Nanzhao)
  ...named(694, 709, "Imperial Japan", "Japão (corte de Fujiwara)"), // Nara 710, Nagaoka 784, Heian 794
  ...named(710, 783, "Imperial Japan", "Japão (corte de Nara)"),
  ...named(784, 793, "Imperial Japan", "Japão (corte de Nagaoka)"),
  // Índia: Rashtrakutas derrubam os Chalukyas de Badami em 753 (Rashtrakuta dynasty); Gopala, c. 750 (Pala Empire)
  ...named(665, 749, "India", "Norte da Índia (xás turcos em Gandara; Kanauj e outros reinos)"),
  ...named(543, 752, "Maratha", "Decão (Chalukyas de Badami)"),
  ...named(590, 752, "Mysore", "Sul da Índia (Chalukyas, Pallavas e Pandyas)"),
  ...named(626, 749, "Bengal Subah", "Bengala (reinos locais)"),
  // Sudeste Asiático: Medang desde 732 (inscrição de Canggal); Srivijaya, séc. VII–XI (Srivijaya)
  ...named(-3100, 731, "ID Java", "Java (Kalingga e Sunda)"),
  ...named(671, 839, "ID Sumatra", "Srivijaya"),
  // Mesoamérica depois de Teotihuacan (Epiclassic): Xochicalco, Cacaxtla, Cholula, El Tajín, Monte Albán
  ...named(-3100, 839, "Mexico", "Cidades-estado mesoamericanas e outros povos"),
  // Bulgária: Zagore cedida a Tervel (c. 705–716); expansão para a Macedônia só com Presiano (ver acima)
  // Sião central: cultura Dvaravati (séc. VI–XI) e Lavo (desde c. 648); Suphanburi só depois (Dvaravati, Lavo Kingdom)
  ...named(-3100, 999, "Rattanakosin Kingdom", "Sião central (Dvaravati e Lavo)"),
  // Planalto Shan: os shans chegam depois do séc. X (Shan States)
  ...named(-3100, 839, "Shan States", "Planalto Shan (povos locais)"),
  // estepe: quipchaques só em meados do séc. IX (Kimek–Kipchak confederation); antes, turgueses, oguzes e outros
  ...named(-3100, 839, "Kazakh Middle", "Estepe cazaque e Sibéria ocidental (povos turcos)"),
  // Jazira e Arrã: províncias dos califas (Al-Jazira (caliphal province), Arran (Caucasus)); xirvanxás iazídidas só em 861
  ...named(661, 749, "TR Diyarbakir", "Alta Mesopotâmia (Califado Omíada)"),
  ...named(750, 839, "TR Diyarbakir", "Alta Mesopotâmia (Califado Abássida)"),
  ...named(700, 749, "Azerbaijani khanates", "Arrã e Shirvan (Califado Omíada)"),
  ...named(750, 798, "Azerbaijani khanates", "Arrã e Shirvan (Califado Abássida)"),

  // ---------------- rodadas 600–699
  // Bizâncio e Pérsia: guerra de 602–628 (Antioquia e Damasco 613, Jerusalém 614, Alexandria 619; devolução em 629–630);
  // conquistas árabes: Síria 634–637 (Jarmuque 636), Iraque 636–637 (Qadisiya, Ctesifonte), Egito 640–642, Pérsia 642–651
  // (Nahavand; Yazdegerd III morto em 651), Tripolitânia 643, Armênia 653; Rashidun em Medina até 656 e Ali em Kufa (656–661);
  // Omíadas em Damasco desde 661; segunda fitna 680–692 (Ibn al-Zubayr em Meca; Iraque retomado em 691)
  // (Byzantine–Sasanian War of 602–628, Muslim conquest of the Levant, of Egypt, of Persia, Rashidun Caliphate, Second Fitna)
  ...merge(500, 612, "Império Bizantino", ["Ottoman Empire", "Egyptian Syria", "Egypt", "Libya", "TR Diyarbakir"]),
  ...merge(613, 618, "Império Bizantino", ["Ottoman Empire", "Egypt", "Libya"]),
  ...merge(629, 633, "Império Bizantino", ["Ottoman Empire", "Egyptian Syria", "Egypt", "Libya", "TR Diyarbakir"]),
  ...merge(634, 638, "Império Bizantino", ["Ottoman Empire", "Egypt", "Libya", "TR Diyarbakir"]),
  ...merge(639, 639, "Império Bizantino", ["Ottoman Empire", "Egypt", "Libya"]),
  ...merge(640, 642, "Império Bizantino", ["Ottoman Empire", "Libya"]),
  ...merge(226, 608, "Império Sassânida", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(609, 612, "Império Sassânida", ["Persia", "IQ Baghdad", "West Persia", "TR Diyarbakir"]),
  ...merge(613, 618, "Império Sassânida", ["Persia", "IQ Baghdad", "West Persia", "TR Diyarbakir", "Egyptian Syria"]),
  ...merge(619, 627, "Império Sassânida", ["Persia", "IQ Baghdad", "West Persia", "TR Diyarbakir", "Egyptian Syria", "Egypt"]),
  ...merge(628, 628, "Império Sassânida (guerra civil)", ["Persia", "IQ Baghdad", "West Persia", "TR Diyarbakir", "Egyptian Syria", "Egypt"]),
  ...merge(629, 632, "Império Sassânida (guerra civil)", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(633, 635, "Império Sassânida", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(636, 641, "Império Sassânida", ["Persia", "West Persia"]),
  ...named(642, 650, "Persia", "Pérsia (conquista árabe; Yazdegerd III)"),
  ...named(651, 660, "Persia", "Pérsia (Califado Ortodoxo)"),
  ...named(642, 699, "West Persia", "Azerbaijão iraniano"),
  ...named(634, 636, "Egyptian Syria", "Síria (conquista árabe)"),
  ...named(637, 660, "Egyptian Syria", "Síria (Califado Ortodoxo; Muawiya governador desde 639)"),
  ...named(639, 660, "TR Diyarbakir", "Alta Mesopotâmia (Califado Ortodoxo)"),
  ...named(640, 641, "Egypt", "Egito (conquista árabe)"),
  ...named(642, 660, "Egypt", "Egito (Califado Ortodoxo)"),
  ...named(643, 699, "Libya", "Tripolitânia"),
  ...named(636, 636, "IQ Baghdad", "Iraque (conquista árabe)"),
  ...named(637, 655, "IQ Baghdad", "Iraque (Califado Ortodoxo)"),
  ...named(656, 660, "IQ Baghdad", "Califado Ortodoxo (Ali, em Kufa)"),
  ...named(661, 683, "IQ Baghdad", "Iraque (Califado Omíada)"),
  ...named(684, 690, "IQ Baghdad", "Iraque (segunda fitna)"),
  ...named(-3100, 621, "Hejaz", "Hejaz (tribos árabes; Meca)"),
  ...named(622, 629, "Hejaz", "Hejaz (Maomé em Medina; Meca coraixita)"),
  ...named(630, 631, "Hejaz", "Arábia (Estado de Maomé em Medina)"),
  ...named(632, 655, "Hejaz", "Califado Ortodoxo (capital em Medina)"),
  ...named(656, 660, "Hejaz", "Hejaz (Califado Ortodoxo)"),
  ...named(683, 692, "Hejaz", "Hejaz (Ibn al-Zubayr, anticalifa)"),
  ...named(570, 627, "North Yemen", "Iêmen (província sassânida)"),
  ...named(628, 631, "North Yemen", "Iêmen (governador persa convertido ao Islã)"),
  ...named(632, 660, "North Yemen", "Iêmen (Califado Ortodoxo)"),
  ...merge(387, 639, "Armênia (partilhada entre Bizâncio e a Pérsia)", ["Kars Oblast", "Erivan"]),
  ...merge(640, 652, "Armênia (disputada entre Bizâncio e os árabes)", ["Kars Oblast", "Erivan"]),
  ...merge(653, 660, "Principado da Armênia (Califado Ortodoxo)", ["Kars Oblast", "Erivan"]),
  ...named(252, 642, "Azerbaijani khanates", "Albânia caucasiana (Império Sassânida)"),
  ...named(643, 699, "Azerbaijani khanates", "Albânia caucasiana (príncipes mirânidas, sob os árabes)"),
  ...merge(-3100, 699, "Reinos georgianos (Lázica, Abecásia e Ibéria)", ["Kartli-Kakheti", "Imereti", "Mingrelia", "Guria", "Abkhazia", "Adjara"]),
  ...named(625, 704, "Balkh", "Tocaristão (iabgus turcos)"), // Balkh tomada por Qutayba em 705 (Balkh)
  ...named(600, 664, "Kabul", "Cabul e Zabulistão (reinos locais)"), // xás turcos desde 665 (Turk Shahis)
  // Magrebe: Exarcado da África; Cairuão fundada em 670; Kusaila (683–688); Cartago árabe em 695, bizantina em 697, árabe em 698
  // (Exarchate of Africa, Muslim conquest of the Maghreb)
  ...named(591, 669, "Tunisia", "Exarcado da África (Império Bizantino)"),
  ...named(670, 682, "Tunisia", "Ifríquia (disputada: árabes em Cairuão, bizantinos em Cartago)"),
  ...named(683, 687, "Tunisia", "Ifríquia (Kusaila e bizantinos)"),
  ...named(688, 697, "Tunisia", "Ifríquia (disputada entre omíadas, bizantinos e berberes)"),
  ...named(484, 699, "Algeria", "Magrebe central (reinos berberes)"),
  // Hispânia: Spania bizantina reduzida a Málaga e Cartagena c. 600; Sisebut (614–615); toda visigoda em 624 (Spania)
  ...(() => {
    const ALL = ["Spain", "Portugal", "PT Lisbon", "PT South", "ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo",
      "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza", "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria",
      "Catalonia", "FR Septimania", "Roussillon"];
    const out = [];
    for (let y = 600; y <= 699; y++) {
      const byz = y <= 623 ? ["ES Murcia", "ES Malaga"] : [];
      out.push(...merge(y, y, "Reino Visigodo", ALL.filter((k) => !byz.includes(k))));
      if (byz.length) out.push(...merge(y, y, y <= 614 ? "Spania (Império Bizantino)" : "Spania (últimas cidades bizantinas, disputadas)", byz));
    }
    return out;
  })(),
  // Francos: Clotário II reúne os reinos em 613; Dagoberto I (629–639); Pepino de Herstal em Tertry (687); Aquitânia com
  // duques próprios desde Félix (c. 660) (Chlothar II, Dagobert I, Battle of Tertry, Duchy of Aquitaine)
  ...(() => {
    const out = [];
    const BASE = ["France", "Artois", "Calais", "Normandy", "Paris", "FR Anjou", "FR Comtat", "FR Provence", "Grasse", "Alsace-Lorraine",
      "Lorraine", "Franche-Comte", "Savoy and Nice", "Nice", "Geneva", "Switzerland", "Valais", "Belgium", "French Flanders", "Luxembourg",
      "Palatinate", "Rhine Left", "Grand Duchy of Hesse", "Electorate of Hesse", "Duchy of Nassau", "Waldeck", "Thuringian states"];
    const NAME = [[400, 612, "Reinos francos (merovíngios divididos)"], [613, 628, "Reino dos Francos (Clotário II)"],
      [629, 638, "Reino dos Francos (Dagoberto I)"], [639, 686, "Reinos francos (Nêustria, Austrásia e Borgonha)"],
      [687, 699, "Reino dos Francos (merovíngios; prefeito Pepino de Herstal)"]];
    for (let y = 600; y <= 699; y++)
      out.push(...merge(y, y, NAME.find(([a, b]) => a <= y && y <= b)[2], y < 660 ? [...BASE, "FR Aquitaine", "Guyenne", "FR Poitou"] : BASE));
    return out;
  })(),
  // Itália: Ligúria bizantina até Rotário (643) (Rothari); Veneza: doge desde 697 (Republic of Venice)
  ...(() => {
    const out = [];
    for (let y = 600; y <= 699; y++) {
      const keys = ["Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena"];
      if (y >= 643) keys.push("Liguria");
      out.push(...merge(y, y, "Reino dos Lombardos", keys));
    }
    return out;
  })(),
  ...named(584, 642, "Liguria", "Ligúria (Império Bizantino)"),
  ...named(584, 696, "Venice", "Venécia marítima (Império Bizantino)"),
  // Bálcãs e estepe: búlgaros de Asparukh no Danúbio em 680–681; Antiga Grande Bulgária (Kubrat, 632–c. 668); cázaros depois
  // (First Bulgarian Empire, Old Great Bulgaria, Khazars)
  ...merge(600, 680, "Mésia (tribos eslavas)", ["Bulgaria"]),
  ...named(568, 680, "Wallachia", "Valáquia (eslavos e ávaros)"),
  ...named(600, 789, "Dalmatia", "Dalmácia (cidades bizantinas e croatas)"),
  ...merge(581, 631, "Estepe pôntica (Canato Turco Ocidental)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(632, 667, "Antiga Grande Bulgária e cázaros", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...named(400, 699, "Right-bank Ukraine", "Kiev (polianos)"),
  ...named(-3100, 699, "Chernihiv", "Severianos"),
  ...named(-3100, 699, "RU Kazan", "Médio Volga (povos fino-úgricos)"),
  // Ásia central e oriental: Canato Turco Oriental até 630; Xueyantuo (628–646); domínio Tang (647–681); Segundo Canato Turco
  // em 682; Gaochang anexado em 640 e Anxi; Tibete toma as quatro guarnições (670–692); Tuyuhun conquistado pelo Tibete em 663
  // (Eastern Turkic Khaganate, Xueyantuo, Protectorate General to Pacify the West, Tuyuhun)
  ...named(581, 629, "Mongolia", "Canato Turco Oriental"),
  ...named(630, 646, "Mongolia", "Xueyantuo"),
  ...named(647, 681, "Mongolia", "Mongólia (Protetorado de Anbei, dinastia Tang)"),
  ...named(581, 639, "Xinjiang", "Turquestão Oriental (cidades-oásis sob o Canato Turco Ocidental)"),
  ...named(640, 669, "Xinjiang", "Turquestão Oriental (Protetorado de Anxi, dinastia Tang)"),
  ...named(670, 691, "Xinjiang", "Turquestão Oriental (disputado entre o Tibete e a dinastia Tang)"),
  ...named(-3100, 617, "Tibet", "Tibete (Yarlung e outros reinos)"),
  ...named(284, 662, "CN Kokonor", "Tuyuhun"),
  ...named(581, 617, "CN Shaanxi", "Gansu e Ningxia (dinastia Sui)"),
  // China: Sui até 618 (revoltas desde 613); Tang em 618, unificação até 628; Wu Zetian (Zhou) desde 690 (Sui dynasty)
  ...(() => {
    const T = ["CN Henan", "CN Guanzhong", "CN Shanxi", "CN Sichuan", "CN Hunan", "CN Zhejiang", "CN Fujian", "CN Guangdong", "CN Guangxi", "CN Hubei", "CN Jiangnan", "CN Jiangxi"];
    const N = [[400, 612, "Dinastia Sui"], [613, 617, "Dinastia Sui (revoltas)"], [618, 627, "Dinastia Tang (guerras de unificação)"],
      [628, 689, "Dinastia Tang"], [690, 699, "Dinastia Zhou (Wu Zetian)"]];
    const out = [];
    for (let y = 600; y <= 699; y++) out.push(...merge(y, y, N.find(([a, b]) => a <= y && y <= b)[2], [...T, "Manchu Empire"]));
    return out;
  })(),
  // Coreia: Baekje cai em 660, Goguryeo em 668; guerra Silla–Tang até 676; Balhae em 698 (Three Kingdoms of Korea)
  ...named(300, 659, "Korea", "Três Reinos da Coreia (Goguryeo, Baekje e Silla)"),
  ...named(-3100, 299, "Korea", "Coreia (Goguryeo, Samhan e comandarias chinesas)"), // Lelang cai em 313 (Lelang Commandery)
  ...named(660, 667, "Korea", "Coreia (Silla, Goguryeo e ocupação Tang de Baekje)"),
  ...named(668, 675, "Korea", "Coreia (Silla e dinastia Tang)"),
  ...named(300, 667, "CN Manchuria", "Goguryeo e povos mohe"),
  ...named(-3100, 299, "CN Manchuria", "Manchúria (Buyeo, Goguryeo e outros povos)"),
  ...named(668, 697, "CN Manchuria", "Manchúria (Protetorado de Andong, dinastia Tang, e mohes)"),
  ...named(404, 667, "CN Liaodong", "Liaodong (Goguryeo)"),
  // Japão: Naniwa (645–654), Ōtsu (667–672), Fujiwara (694) (Asuka period)
  ...named(592, 644, "Imperial Japan", "Japão (corte de Asuka)"),
  ...named(645, 654, "Imperial Japan", "Japão (corte de Naniwa)"),
  ...named(655, 666, "Imperial Japan", "Japão (corte de Asuka)"),
  ...named(667, 671, "Imperial Japan", "Japão (corte de Ōtsu)"),
  ...named(672, 693, "Imperial Japan", "Japão (corte de Asuka)"),
  ...named(602, 678, "French Indochina", "Vietnã (Jiaozhou, dinastias Sui e Tang)"), // Protetorado de Annam em 679
  // Índia: Harsha (606–647); Pallavas em Badami (642–654); Shashanka de Gauda (até c. 625); Chach em Alor (c. 632)
  ...named(550, 605, "India", "Norte da Índia (reinos sucessores dos Guptas)"),
  ...named(606, 647, "India", "Norte da Índia (Império de Harsha e outros reinos)"),
  ...named(648, 664, "India", "Norte da Índia (reinos locais)"),
  ...named(642, 654, "Maratha", "Decão (Chalukyas de Badami; ocupação pallava)"),
  ...named(590, 625, "Bengal Subah", "Bengala (Reino de Gauda)"),
  ...named(489, 631, "Sind", "Sind (dinastia Rai)"),
  ...named(-3100, 670, "ID Sumatra", "Sumatra (reinos locais)"), // Srivijaya c. 671
  ...named(-3100, 626, "Cambodia", "Camboja (Funan e Chenla)"),
  ...named(-3100, 648, "Cyprus", "Chipre (Império Bizantino)"), // ataques árabes desde 649; condomínio em 688 (Arab–Byzantine condominium in Cyprus)
  ...named(-3100, 697, "Siamese Laos", "Laos (povos locais)"), // Muang Sua c. 698 (Lan Xang: history)
  ...named(-3100, 662, "Lan Na", "Norte da Tailândia (povos locais)"), // Hariphunchai c. 663 (Hariphunchai)

  // ---------------- rodadas 500–599
  // Ocidente: Vouillé (507) dá a Aquitânia a Clóvis; Provença ostrogoda (508–536), cedida aos francos por Vitiges; Burgúndios
  // conquistados pelos francos em 534; Turíngia em 531; regência de Teodorico sobre os visigodos (511–526); Suevos anexados por
  // Leovigildo em 585; Spania bizantina desde 552 (Visigothic Kingdom, Kingdom of the Burgundians, Clovis I, Thuringii, Spania,
  // Kingdom of the Suebi)
  ...(() => {
    const out = [];
    const BASE = ["France", "Artois", "Calais", "Normandy", "Paris", "FR Anjou", "Alsace-Lorraine", "Lorraine", "Belgium", "French Flanders",
      "Luxembourg", "Palatinate", "Rhine Left", "Grand Duchy of Hesse", "Electorate of Hesse", "Duchy of Nassau", "Waldeck"];
    const BUR = ["FR Burgundy", "FR Comtat", "Franche-Comte", "Savoy and Nice", "Nice", "Geneva", "Switzerland", "Valais"]; // Nice: junta com Saboia nos mapas antigos
    const PROV = ["FR Provence", "Grasse"], AQ = ["FR Aquitaine", "Guyenne", "FR Poitou"];
    const VIS = ["Spain", "PT Lisbon", "PT South", "ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo",
      "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza", "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria",
      "Catalonia", "FR Septimania", "Roussillon"];
    const FN = [[500, 510, "Reino dos Francos (Clóvis I)"], [511, 557, "Reinos francos (filhos de Clóvis I)"],
      [558, 560, "Reino dos Francos (Clotário I)"], [561, 599, "Reinos francos (merovíngios divididos)"]];
    const VN = [[500, 507, "Reino Visigodo (capital em Tolosa)"], [508, 510, "Reino Visigodo"], [511, 526, "Reino Visigodo (sob Teodorico, o Grande)"],
      [527, 599, "Reino Visigodo"]];
    for (let y = 500; y <= 599; y++) {
      const fr = [...BASE];
      if (y >= 508) fr.push(...AQ);
      if (y >= 532) fr.push("Thuringian states");
      if (y >= 534) fr.push(...BUR);
      if (y >= 536) fr.push(...PROV);
      out.push(...merge(y, y, FN.find(([a, b]) => a <= y && y <= b)[2], fr));
      const byz = y >= 552 ? ["ES Murcia", "ES Malaga"] : [];
      const vis = VIS.filter((k) => !byz.includes(k));
      if (y <= 507) vis.push(...AQ, ...PROV);
      if (y >= 585) vis.push("Portugal");
      out.push(...merge(y, y, VN.find(([a, b]) => a <= y && y <= b)[2], vis));
      if (byz.length) out.push(...merge(y, y, "Spania (Império Bizantino)", byz));
      if (y <= 584) out.push(...merge(y, y, "Reino Suevo", ["ES Galicia", "Portugal"]));
      if (y <= 533) out.push(...merge(y, y, "Reino dos Burgúndios", BUR));
    }
    return out;
  })(),
  ...merge(400, 531, "Reino da Turíngia", ["Thuringian states", "Kingdom of Saxony", "Anhalt"]),
  ...merge(260, 505, "Alamânia (alamanos)", ["Kingdom of Württemberg", "Grand Duchy of Baden"]),
  ...merge(500, 554, "Récia e Nórica (ostrogodos, francos e bávaros)", ["Kingdom of Bavaria", "Tyrol", "Salzburg"]), // Agilolfingos desde Garibaldo I (555)
  // Itália: Reino Ostrogodo (Teodorico, 493–526); Guerra Gótica (535–554): Sicília e Dalmácia em 535, Roma em 536; fim em 553–554;
  // lombardos de Alboíno em 568 (Friul), Milão e Pávia (569–572); governo dos duques (574–584); Espoleto e Benevento c. 571;
  // Exarcado de Ravena desde 584 (Ostrogothic Kingdom, Gothic War (535–554), Kingdom of the Lombards, Exarchate of Ravenna)
  ...(() => {
    const out = [];
    const LOMB = ["Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena"];
    const REST = ["Liguria", "Venice", "Romagna", "Marche and Umbria", "Papal States", "Umbria", "Two Sicilies", "Sicily"];
    const BYZ_O = { "Liguria": "Império Bizantino" };
    for (let y = 500; y <= 599; y++) {
      if (y <= 534) {
        const k = [...LOMB, ...REST, "Illyria", "HR Croatia", "Austria Hungary"];
        k.push("Dalmatia", "Bosnia-Herzegovina");
        if (y >= 508) k.push("FR Provence", "Grasse");
        out.push(...merge(y, y, "Reino Ostrogodo", k));
      } else if (y === 535) {
        out.push(...merge(y, y, "Reino Ostrogodo (Guerra Gótica)", [...LOMB, ...REST.filter((k) => !["Two Sicilies", "Sicily"].includes(k)), "FR Provence", "Grasse", "Illyria", "HR Croatia", "Austria Hungary"]));
        out.push(...merge(y, y, "Sul da Itália (Reino Ostrogodo) e Sicília (bizantina desde 535)", ["Two Sicilies", "Sicily"]));
      } else if (y <= 553) {
        out.push(...merge(y, y, "Itália (Guerra Gótica entre bizantinos e ostrogodos)", [...LOMB, ...REST]));
      } else if (y <= 567) {
        out.push(...merge(y, y, "Itália (Império Bizantino)", [...LOMB, ...REST], "Império Bizantino"));
      } else {
        const lo = y === 568 ? ["Venetia", "Gorizia"] : LOMB;
        out.push(...merge(y, y, y >= 574 && y <= 584 ? "Reino dos Lombardos (governo dos duques)" : "Reino dos Lombardos", lo));
        if (y === 568) out.push(...merge(y, y, "Itália (Império Bizantino)", [...LOMB.filter((k) => !lo.includes(k)), ...REST], "Império Bizantino"));
        else if (y <= 583) out.push(...merge(y, y, "Itália (Império Bizantino)", REST.filter((k) => !(y >= 571 && ["Umbria", "Two Sicilies", "Sicily"].includes(k))), "Império Bizantino"));
      }
    }
    return out;
  })(),
  // Vândalos: África, Sardenha, Córsega e Baleares até a conquista de Belisário (533–534) (Vandal Kingdom, Vandalic War)
  ...merge(500, 532, "Reino dos Vândalos", ["Tunisia", "Italy", "Corsica", "Majorca", "Minorca"]),
  ...merge(533, 533, "Reino dos Vândalos (conquista bizantina)", ["Tunisia", "Italy", "Corsica", "Majorca", "Minorca"]),
  ...named(534, 590, "Tunisia", "África (prefeitura pretoriana; Império Bizantino)", "Império Bizantino"), // exarcado c. 591
  // Bálcãs: fronteira do Danúbio bizantina até 602 (Maurice's Balkan campaigns); Dalmácia ostrogoda até 535
  ...merge(500, 599, "Império Bizantino", ["Ottoman Empire", "Bulgaria", "Eastern Rumelia", "Northern Dobruja", "Kosovo and Macedonia", "MK North",
    "Serbia 1878 gains", "Serbia", "Montenegro", "Ottoman Sandzak", "Niksic", "Montenegro 1878 gains", "Ulcinj", "Albania"]),
  ...join(535, 599, "Ottoman Empire", "Dalmatia", "Bosnia-Herzegovina"),
  ...named(600, 839, "Albania", "Albânia (Dirráquio bizantino e eslavos)"),
  ...named(600, 839, "Bosnia-Herzegovina", "Bósnia (eslavos)"),
  // Panônia e Dácia: gépidas (até 567) e lombardos (até 568); ávaros desde 568 (Gepids, Pannonian Avars)
  ...named(500, 567, "Hungary", "Panônia e Dácia (gépidas, hérulos e lombardos)"),
  ...join(536, 567, "Hungary", "HR Croatia"),
  ...named(536, 589, "Austria Hungary", "Nórica (lombardos, bávaros e ávaros)"),
  ...named(536, 567, "Illyria", "Carníola (lombardos) e Ístria (Império Bizantino)"),
  ...named(500, 567, "Wallachia", "Valáquia (esclavenos)"),
  ...merge(500, 575, "Estepe pôntica (cutrigures e utigures)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(576, 580, "Estepe pôntica (Primeiro Canato Turco)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  // Ásia central: Canato Rourano até 552; Primeiro Canato Turco (552), dividido em 581; heftalitas destruídos por turcos e
  // sassânidas c. 560 (Rouran Khaganate, First Turkic Khaganate, Hephthalite Empire, Alchon Huns)
  ...named(330, 551, "Mongolia", "Canato Rourano"),
  ...named(-3100, 329, "Mongolia", "Mongólia (xianbeis)"), // Rouran desde c. 330 (Rouran Khaganate)
  ...named(552, 580, "Mongolia", "Primeiro Canato Turco"),
  ...named(500, 559, "Xinjiang", "Turquestão Oriental (cidades-oásis sob heftalitas e rouranos)"),
  ...named(560, 580, "Xinjiang", "Turquestão Oriental (cidades-oásis sob o Primeiro Canato Turco)"),
  ...merge(500, 559, "Império Heftalita", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...named(560, 624, "Balkh", "Tocaristão (principados heftalitas sob os turcos)"),
  ...named(500, 599, "Kabul", "Cabul e Zabulistão (hunos alchon e nezak)"),
  ...named(500, 599, "Kashmir", "Caxemira (hunos alchon e reis locais)"),
  // Índia: Guptas em declínio, hunos alchon (Toramana, Mihirakula); Chalukyas de Badami desde Pulakeshin I (543); Pandyas c. 590
  ...named(500, 549, "India", "Norte da Índia (Guptas tardios e hunos alchon)"),
  ...named(225, 542, "Maratha", "Decão (Vakatakas e Kadambas)"),
  ...named(-3100, 589, "Mysore", "Sul da Índia (Pallavas, Kadambas e Kalabhras)"),
  ...named(500, 589, "Bengal Subah", "Bengala (Guptas tardios e reinos locais)"),
  // Arábia e África: Himiar até a invasão axumita (525); Abraha; Iêmen sassânida c. 570 (Himyarite Kingdom, Abraha)
  ...named(-3100, 524, "North Yemen", "Reino de Himiar"),
  ...named(525, 530, "North Yemen", "Iêmen (Reino de Axum)"),
  ...named(531, 569, "North Yemen", "Iêmen (Abraha e sucessores, de origem axumita)"),
  ...named(-3100, 839, "Ethiopia", "Reino de Axum"), // Kingdom of Aksum (c. 100–c. 940)
  // China: Wei do Norte dividida em 534–535; Qi do Norte (550), Zhou do Norte (557) que toma Qi (577); no sul Qi (até 502),
  // Liang (502–557; Hou Jing 548–552; Sichuan para Wei Ocidental em 553), Chen (557–589); Liang Ocidental (555–587); Sui em 581,
  // unifica em 589 (Northern and Southern dynasties)
  ...(() => {
    const out = [];
    const E = ["CN Henan", "Manchu Empire", "CN Shanxi"], W = ["CN Guanzhong", "CN Shaanxi"];
    const S = ["CN Jiangnan", "CN Zhejiang", "CN Fujian", "CN Jiangxi", "CN Hunan", "CN Guangdong", "CN Guangxi", "Hong Kong", "Macau"];
    const SN = [[500, 501, "Dinastia Qi do Sul"], [502, 547, "Dinastia Liang"], [548, 551, "Dinastia Liang (rebelião de Hou Jing)"],
      [552, 556, "Dinastia Liang"], [557, 588, "Dinastia Chen"]];
    for (let y = 500; y <= 599; y++) {
      const sc = y <= 552 ? ["CN Sichuan"] : [], hb = y <= 554 ? ["CN Hubei"] : [];
      if (y >= 589) { out.push(...merge(y, y, "Dinastia Sui", [...E, ...W, ...S, "CN Sichuan", "CN Hubei"])); continue; }
      out.push(...merge(y, y, SN.find(([a, b]) => a <= y && y <= b)[2], [...S, ...sc, ...hb]));
      if (y >= 555 && y <= 586) out.push(...merge(y, y, "Liang Ocidental (vassalo do norte)", ["CN Hubei"]));
      if (y <= 533) out.push(...merge(y, y, "Dinastia Wei do Norte", [...E, ...W]));
      else if (y <= 576) {
        out.push(...merge(y, y, y === 534 ? "Dinastia Wei Oriental" : y <= 549 ? "Dinastia Wei Oriental" : "Dinastia Qi do Norte", E));
        out.push(...merge(y, y, y === 534 ? "Dinastia Wei do Norte (Xiaowu em Chang'an)" : y <= 556 ? "Dinastia Wei Ocidental" : "Dinastia Zhou do Norte",
          [...W, ...(y >= 553 ? ["CN Sichuan"] : [])]));
      } else out.push(...merge(y, y, y <= 580 ? "Dinastia Zhou do Norte" : "Dinastia Sui", [...E, ...W, "CN Sichuan", ...(y >= 587 ? ["CN Hubei"] : [])]));
    }
    return out;
  })(),
  ...named(500, 543, "French Indochina", "Vietnã (Jiaozhou, dinastias do Sul)"),
  ...named(544, 601, "French Indochina", "Vạn Xuân (dinastia Lý anterior)"), // Lý Bí (544); conquista Sui em 602 (Early Lý dynasty)
  ...named(250, 591, "Imperial Japan", "Japão (Yamato)"), // Suiko em Asuka desde 592 (Asuka period)

  // ---------------- rodadas 400–499
  // Império Romano do Ocidente até 476: Britânia abandonada em 410; vândalos, alanos e suevos na Hispânia (409); visigodos na
  // Aquitânia (foedus de 418), Septimânia (462), Tarraconense (c. 472–475) e Provença (476); burgúndios na Sapáudia (443) e em
  // Lyon (c. 457); vândalos em Cartago (439) e nas ilhas (c. 455); Domínio de Soissons (Egídio, 461; Siágrio até 486); Odoacro
  // (476–493); Dalmácia de Marcelino e Júlio Nepos (454–480) (Fall of the Western Roman Empire, Visigothic Kingdom, Kingdom of the
  // Suebi, Vandal Kingdom, Kingdom of the Burgundians, Domain of Soissons, Odoacer, Marcellinus (magister militum))
  ...(() => {
    const out = [];
    const LOMB = ["Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena"];
    const ITA = [...LOMB, "Liguria", "Venice", "Romagna", "Marche and Umbria", "Papal States", "Umbria", "Two Sicilies", "Sicily", "Illyria", "Austria Hungary"];
    const RAE = ["Kingdom of Bavaria", "Tyrol", "Salzburg"], DAL = ["Dalmatia", "Bosnia-Herzegovina"];
    const SOI = ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois"], FRK = ["Belgium", "French Flanders", "Luxembourg"]; // Artois fundido com France
    const HES = ["Grand Duchy of Hesse", "Electorate of Hesse", "Duchy of Nassau", "Waldeck"];
    const ALS = ["Alsace-Lorraine"], LOR = ["Lorraine", "Rhine Left", "Palatinate"]; // Palatinado fundido com a Renânia
    const BUR1 = ["Savoy and Nice", "Nice", "Geneva", "Valais", "Switzerland"], BUR2 = ["FR Burgundy", "FR Comtat", "Franche-Comte"];
    const PROV = ["FR Provence", "Grasse"], AQ = ["FR Aquitaine", "Guyenne", "FR Poitou"], SEPT = ["FR Septimania", "Roussillon"];
    const TARR = ["ES Aragon", "ES Zaragoza", "Catalonia", "ES Lleida", "ES Tortosa", "ES Navarra", "Andorra"];
    const SOUTH = ["ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Extremadura", "PT Lisbon", "PT South", "ES Murcia"];
    const CART = ["Spain", "ES Toledo", "Valencia", "ES Douro Sul", "ES Soria"];
    const ISL = ["Italy", "Corsica", "Majorca", "Minorca"];
    const BRIT = ["United Kingdom of Great Britain and Ireland", "GB Wales"];
    for (let y = 400; y <= 499; y++) {
      const w = [], vis = [];
      if (y <= 475) w.push(...ITA, ...RAE);
      if (y <= 453) w.push(...DAL);
      if (y <= 433) w.push("HR Croatia");
      if (y <= 460) w.push(...SOI); else if (y <= 485) out.push(...merge(y, y, "Domínio de Soissons (Egídio e Siágrio)", SOI));
      if (y <= 430) w.push(...FRK);
      if (y <= 454) w.push(...ALS);
      if (y <= 458) w.push(...LOR);
      if (y <= 442) w.push(...BUR1);
      if (y <= 456) w.push(...BUR2);
      if (y <= 475) w.push(...PROV); else vis.push(...PROV);
      if (y <= 417) w.push(...AQ); else vis.push(...AQ);
      if (y <= 461) w.push(...SEPT); else vis.push(...SEPT);
      if (y <= 474) w.push(...TARR); else vis.push(...TARR);
      if (y <= 455) w.push(...CART); else vis.push(...CART);
      const sth = SOUTH.filter((k) => !(y >= 439 && ["ES Extremadura", "PT Lisbon", "PT South"].includes(k)) && !(y >= 441 && ["ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria"].includes(k)));
      if (y <= 408 || (y >= 429 && y <= 455)) w.push(...sth);
      else if (y <= 428) out.push(...merge(y, y, "Hispânia (vândalos e alanos)", SOUTH));
      if (y >= 456) vis.push(...SOUTH);
      if (y <= 408) w.push("Portugal", "ES Galicia");
      else {
        const sue = ["ES Galicia", "Portugal"];
        if (y >= 439 && y <= 455) sue.push("ES Extremadura", "PT Lisbon", "PT South");
        if (y >= 441 && y <= 455) sue.push("ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria");
        out.push(...merge(y, y, "Reino Suevo", sue));
      }
      if (y <= 438) w.push("Tunisia");
      if (y <= 428) w.push("Algeria");
      if (y <= 454) w.push(...ISL);
      if (y <= 409) w.push(...BRIT);
      if (w.length) out.push(...merge(y, y, "Império Romano do Ocidente", w));
      if (vis.length) out.push(...merge(y, y, "Reino Visigodo (capital em Tolosa)", vis));
      if (y >= 439) out.push(...merge(y, y, "Reino dos Vândalos", y >= 455 ? ["Tunisia", ...ISL] : ["Tunisia"]));
      if (y >= 443) out.push(...merge(y, y, "Reino dos Burgúndios", y >= 457 ? [...BUR1, ...BUR2] : BUR1));
      {
        const f = y >= 431 ? [...HES, ...FRK] : [...HES];
        if (y >= 459) f.push(...LOR);
        if (y >= 486) f.push(...SOI);
        if (y >= 496) f.push(...ALS);
        out.push(...merge(y, y, y >= 481 ? "Reino dos Francos (Clóvis I)" : "Francos sálios e ripuários", f));
      }
      if (y >= 455 && y <= 495) out.push(...merge(y, y, "Alamânia (alamanos)", ["Kingdom of Württemberg", "Grand Duchy of Baden", ...ALS]));
      if (y >= 476 && y <= 492) out.push(...merge(y, y, "Reino de Odoacro (Itália)", y >= 481 ? [...ITA, ...DAL] : ITA));
      if (y >= 493) out.push(...merge(y, y, "Reino Ostrogodo", [...ITA, ...DAL, "HR Croatia"]));
      if (y >= 454 && y <= 480) out.push(...merge(y, y, "Dalmácia (Marcelino e Júlio Nepos)", DAL));
      if (y >= 476) out.push(...merge(y, y, "Récia e Nórica (sob a Itália; povos germânicos ao norte)", RAE));
    }
    return out;
  })(),
  ...named(410, 499, "United Kingdom of Great Britain and Ireland", "Britânia (romano-bretões e anglo-saxões)"), // saxões c. 449 (Anglo-Saxon settlement of Britain)
  ...named(400, 459, "FR Bretagne", "Armórica (bagaudas e bretões)"),
  ...named(429, 483, "Algeria", "Magrebe central (vândalos e reinos berberes)"),
  // Oriente: Império Romano do Oriente (Arcádio, Teodósio II, Leão I, Zenão) (Byzantine Empire); hunos: Uldin, Rugila, Bleda e
  // Átila (434–453); Nedao (454): gépidas, ostrogodos na Panônia (456–473); búlgaros na estepe desde c. 480 (Huns, Gepids)
  ...merge(400, 499, "Império Romano do Oriente", ["Ottoman Empire", "Egyptian Syria", "Egypt", "Libya", "TR Diyarbakir", "Bulgaria", "Eastern Rumelia",
    "Northern Dobruja", "Kosovo and Macedonia", "MK North", "Serbia 1878 gains", "Serbia", "Montenegro", "Ottoman Sandzak", "Niksic", "Montenegro 1878 gains",
    "Ulcinj", "Albania"]),
  ...named(400, 499, "Cyprus", "Chipre (Império Romano do Oriente)"),
  ...(() => {
    const out = [];
    const H = ["Hungary", "Wallachia", "Romania", "RU Astrakhan", "RU Nogai", "Crimea"];
    for (let y = 400; y <= 453; y++)
      out.push(...merge(y, y, y <= 433 ? "Hunos (Uldin e Rugila)" : y <= 444 ? "Império Huno (Bleda e Átila)" : "Império Huno (Átila)", y >= 434 ? [...H, "HR Croatia"] : H));
    return out;
  })(),
  ...named(454, 499, "Hungary", "Panônia e Dácia (gépidas, ostrogodos e outros povos germânicos)"),
  ...join(454, 492, "Hungary", "HR Croatia"),
  ...named(454, 499, "Wallachia", "Valáquia (povos germânicos e da estepe)"),
  ...merge(454, 499, "Estepe pôntica (hunos, acatziros e búlgaros)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  // Ásia central e Índia: quidaritas (c. 359–477) e heftalitas (Bactriana c. 466); Império Gupta (Chandragupta II a Budagupta);
  // Maitrakas em Valabhi c. 475 (Kidarites, Hephthalite Empire, Gupta Empire, Maitraka dynasty)
  ...merge(400, 465, "Reino Quidarita", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(466, 499, "Império Heftalita", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...named(400, 499, "Kabul", "Cabul e Zabulistão (quidaritas e hunos alchon)"),
  ...named(400, 499, "Kashmir", "Caxemira (reis locais)"),
  ...named(400, 499, "Xinjiang", "Turquestão Oriental (cidades-oásis; rouranos ao norte)"),
  ...merge(400, 499, "Império Gupta", ["India", "Bengal Subah", "IN Malwa"]),
  ...join(400, 474, "India", "IN Gujarat"),
  ...named(400, 488, "Sind", "Sind (reinos locais)"), // dinastia Rai c. 489
  // China: Jin Oriental (Chu de Huan Xuan em 403), Liu Song (420), Qi do Sul (479); no norte, Wei do Norte; Qin Posterior em
  // Chang'an até 417, Xia (418–431), Liang do Norte em Gansu até 439; Shu Ocidental (405–413) (Sixteen Kingdoms, Liu Song dynasty)
  ...(() => {
    const out = [];
    const S = ["CN Jiangnan", "CN Zhejiang", "CN Fujian", "CN Jiangxi", "CN Hunan", "CN Guangdong", "CN Guangxi", "Hong Kong", "Macau", "CN Hubei"];
    for (let y = 400; y <= 499; y++) {
      const sc = y >= 405 && y <= 412 ? [] : ["CN Sichuan"];
      out.push(...merge(y, y, y === 403 ? "Chu (Huan Xuan)" : y <= 419 ? "Dinastia Jin Oriental" : y <= 478 ? "Dinastia Liu Song" : "Dinastia Qi do Sul", [...S, ...sc]));
      if (!sc.length) out.push(...merge(y, y, "Shu Ocidental (Qiao Zong)", ["CN Sichuan"]));
      const n = ["Manchu Empire", "CN Henan", "CN Shanxi"];
      if (y >= 426) n.push("CN Guanzhong");
      if (y >= 439) n.push("CN Shaanxi");
      out.push(...merge(y, y, "Dinastia Wei do Norte", n));
      if (y <= 425) out.push(...merge(y, y, y <= 416 ? "Qin Posterior" : y === 417 ? "Dinastia Jin Oriental (campanha de Liu Yu)" : "Xia (Helian Bobo)", ["CN Guanzhong"]));
      if (y <= 438) out.push(...merge(y, y, "Gansu (Liang do Norte e outros reinos)", ["CN Shaanxi"]));
    }
    return out;
  })(),
  ...named(400, 499, "French Indochina", "Vietnã (Jiaozhou, sob dinastias chinesas)"),

  // ---------------- rodadas 300–399
  // Roma: Tetrarquia até 305; guerras civis (306–324: Milvio em 312, Crisópolis em 324); Constantino só (324–337); filhos
  // (337–350); Magnêncio (350–353); Constâncio II (353–361); Juliano (361–363); Joviano (363); Valentiniano I e Valente dividem
  // em 364; Teodósio I só de set/394 a jan/395 (Tetrarchy, Constantine the Great, Valentinian I, Theodosius I)
  ...(() => {
    const out = [];
    const W = ["Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena",
      "Liguria", "Venice", "Romagna", "Marche and Umbria", "Papal States", "Umbria", "Two Sicilies", "Sicily", "Illyria", "Austria Hungary",
      "Kingdom of Bavaria", "Tyrol", "Salzburg", "Dalmatia", "Bosnia-Herzegovina", "HR Croatia",
      "France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg", "Alsace-Lorraine", "Lorraine",
      "Rhine Left", "Palatinate", "Savoy and Nice", "Nice", "Geneva", "Valais", "Switzerland", "FR Burgundy", "FR Comtat", "Franche-Comte",
      "FR Provence", "Grasse", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Septimania", "Roussillon", "FR Bretagne",
      "Spain", "ES Galicia", "Portugal", "PT Lisbon", "PT South", "ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo",
      "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza", "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria",
      "Catalonia", "Andorra", "Tunisia", "Algeria", "Italy", "Corsica", "Majorca", "Minorca", "United Kingdom of Great Britain and Ireland", "GB Wales"];
    const E = ["Ottoman Empire", "Egyptian Syria", "Egypt", "Libya", "TR Diyarbakir", "Bulgaria", "Eastern Rumelia", "Northern Dobruja",
      "Kosovo and Macedonia", "MK North", "Serbia 1878 gains", "Serbia", "Montenegro", "Ottoman Sandzak", "Niksic", "Montenegro 1878 gains", "Ulcinj",
      "Albania", "Cyprus"];
    const ONE = [[300, 305, "Império Romano (Tetrarquia)"], [306, 312, "Império Romano (guerras civis da Tetrarquia)"],
      [313, 323, "Império Romano (Constantino no Ocidente, Licínio no Oriente)"], [324, 336, "Império Romano (Constantino, o Grande)"],
      [337, 349, "Império Romano (filhos de Constantino)"], [350, 352, "Império Romano (Constâncio II; Magnêncio no Ocidente)"],
      [353, 360, "Império Romano (Constâncio II)"], [361, 362, "Império Romano (Juliano)"], [363, 363, "Império Romano (Joviano)"],
      [394, 394, "Império Romano (Teodósio I)"]];
    for (let y = 300; y <= 399; y++) {
      const one = ONE.find(([a, b]) => a <= y && y <= b);
      if (one) out.push(...merge(y, y, one[2], [...W, ...E]));
      else {
        out.push(...merge(y, y, "Império Romano do Ocidente", W));
        out.push(...merge(y, y, "Império Romano do Oriente", E));
      }
    }
    return out;
  })(),
  ...merge(250, 399, "Francos (fora do limes)", ["Grand Duchy of Hesse", "Electorate of Hesse", "Duchy of Nassau", "Waldeck"]),
  ...merge(-3100, 399, "Turíngia (hermúnduros e outros povos germânicos)", ["Thuringian states", "Kingdom of Saxony", "Anhalt"]),
  ...merge(287, 386, "Reino da Armênia (arsácidas)", ["Kars Oblast", "Erivan"]), // partilha de 387 (Arsacid dynasty of Armenia)
  // Godos (tervíngios na Dácia, greutungos de Ermanarico) até os hunos (c. 370–376); alanos e sármatas na estepe (Goths, Huns)
  ...merge(238, 375, "Godos (tervíngios e greutungos)", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...merge(-3100, 369, "Estepe pôntica (alanos e sármatas)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(370, 375, "Hunos", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(376, 399, "Hunos", ["RU Astrakhan", "RU Nogai", "Crimea", "Wallachia", "Romania", "Right-bank Ukraine"]),
  ...named(300, 399, "Hungary", "Bacia dos Cárpatos (Panônia romana, sármatas e godos)"),
  // Ásia central e Índia: cuchano-sassânidas, quidaritas (c. 360); Guptas: Chandragupta I (c. 320), Samudragupta (c. 335–375);
  // sátrapas ocidentais em Malwa e Gujarate até Chandragupta II (c. 395–415) (Kushano-Sasanian Kingdom, Western Satraps)
  ...merge(230, 359, "Tocaristão e Sogdiana (cuchano-sassânidas)", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(360, 399, "Reino Quidarita", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...named(230, 359, "Kabul", "Cabul e Zabulistão (cuchano-sassânidas e cuchanes)"),
  ...named(360, 399, "Kabul", "Cabul e Zabulistão (quidaritas)"),
  ...named(-3100, 399, "Kashmir", "Caxemira (reis locais)"),
  ...named(150, 399, "Xinjiang", "Turquestão Oriental (cidades-oásis)"),
  ...named(-3100, 149, "Xinjiang", "Turquestão Oriental (Protetorado das Regiões Ocidentais, dinastia Han)"),
  ...named(300, 334, "India", "Norte da Índia (Guptas, cuchanes e outros reinos)"),
  ...named(-3100, 334, "Bengal Subah", "Bengala (reinos locais)"),
  ...merge(335, 399, "Império Gupta", ["India", "Bengal Subah"]),
  ...merge(-3100, 394, "Sátrapas Ocidentais", ["IN Malwa", "IN Gujarat"]),
  ...join(395, 399, "India", "IN Malwa"),
  ...named(395, 399, "IN Gujarat", "Sátrapas Ocidentais"),
  ...named(-3100, 399, "Sind", "Sind (reinos locais)"),
  // China: Guerra dos Oito Príncipes (291–306) e revolta dos Cinco Bárbaros; Luoyang (311) e Chang'an (316) caem; Jin Oriental
  // em Jiankang (317); no norte Han Zhao, Zhao Posterior (319–351), Yan Anterior, Qin Anterior (unifica o norte em 376; Fei em 383),
  // Yan Posterior e Qin Posterior; Wei do Norte toma Hebei em 397; Cheng Han em Sichuan (304–347) (Sixteen Kingdoms)
  ...(() => {
    const out = [];
    const S = ["CN Jiangnan", "CN Zhejiang", "CN Fujian", "CN Jiangxi", "CN Hunan", "CN Guangdong", "CN Guangxi", "Hong Kong", "Macau", "CN Hubei"];
    const NE = ["Manchu Empire", "CN Henan", "CN Shanxi"];
    const pick = (t, y) => t.find(([a, b]) => a <= y && y <= b)[2];
    const ENAME = [[300, 303, "Dinastia Jin Ocidental"], [304, 310, "China setentrional (Guerra dos Oito Príncipes e revolta dos Cinco Bárbaros)"],
      [311, 318, "Han Zhao"], [319, 349, "Zhao Posterior"], [350, 351, "China setentrional (Ran Wei e guerras)"], [352, 369, "Yan Anterior"],
      [370, 383, "Qin Anterior"], [384, 396, "Yan Posterior"], [397, 399, "Dinastia Wei do Norte"]];
    const WNAME = [[300, 316, "Dinastia Jin Ocidental"], [317, 328, "Han Zhao"], [329, 350, "Zhao Posterior"], [351, 384, "Qin Anterior"], [385, 399, "Qin Posterior"]];
    const GNAME = [[300, 313, "Dinastia Jin Ocidental"], [314, 375, "Liang Anterior"], [376, 385, "Qin Anterior"], [386, 399, "Gansu (Liang Posterior e outros reinos)"]];
    const SCNAME = [[300, 303, "Dinastia Jin Ocidental"], [304, 346, "Cheng Han"], [347, 372, "Dinastia Jin Oriental"], [373, 384, "Qin Anterior"], [385, 399, "Dinastia Jin Oriental"]];
    for (let y = 300; y <= 399; y++) {
      const g = { };
      const add = (n, k) => { (g[n] = g[n] || []).push(...k); };
      add(y <= 303 ? "Dinastia Jin Ocidental" : pick(ENAME, y), NE);
      add(pick(WNAME, y), ["CN Guanzhong"]);
      add(pick(GNAME, y), ["CN Shaanxi"]);
      add(pick(SCNAME, y), ["CN Sichuan"]);
      add(y <= 316 ? "Dinastia Jin Ocidental" : "Dinastia Jin Oriental", S);
      for (const [n, k] of Object.entries(g)) out.push(...merge(y, y, n, k));
    }
    return out;
  })(),
  ...named(238, 403, "CN Liaodong", "Liaodong (xianbeis Murong e Qin Anterior)"), // Goguryeo toma Liaodong em 404
  ...named(-3100, 399, "French Indochina", "Vietnã (Jiaozhou, sob dinastias chinesas)"),
  // Eslavos só se espalham pela Europa central e oriental nos séc. V–VI (Early Slavs); antes, povos germânicos, bálticos e fínicos;
  // dinamarqueses só no séc. VI (Danes); jutos e anglos na Jutlândia até a migração para a Britânia
  ...merge(-3100, 499, "Alto Volga (merianos e outros povos fínicos)", ["central Asian khanates", "Russian Empire", "Russian Caucasus", "RU Tver"]),
  ...merge(-3100, 499, "Lituânia e Bielorrússia (tribos bálticas)", ["Lithuania GD", "East Belarus"]),
  ...merge(-3100, 499, "Novgorod (povos fínicos)", ["RU Ingria", "RU Novgorod", "RU Pskov"]),
  ...merge(-3100, 499, "Polônia (povos germânicos e eslavos primitivos)", ["Congress Poland", "Posen", "DE Netze"]),
  ...merge(-3100, 499, "Severia (povos bálticos e outros)", ["Chernihiv", "RU Severia"]),
  ...merge(-3100, 499, "Terras germânicas entre o Elba e o Oder", ["Germany"]),
  ...merge(-3100, 499, "Volínia e Galícia oriental (povos germânicos e eslavos primitivos)", ["West Volhynia", "Tarnopol", "UA Galicia"]),
  ...merge(-3100, 499, "Pequena Polônia (povos germânicos e outros)", ["Kraków", "Galicia 1772", "West Galicia"]),
  ...merge(-3100, 499, "Dinamarca (anglos, jutos e outros povos germânicos)", ["Denmark", "Scania", "Halland"]),
  ...merge(-3100, 499, "Boêmia (marcomanos e outros povos germânicos)", ["Bohemia"]),
  ...merge(-3100, 499, "Smolensk (povos bálticos)", ["Smolensk"]),
  ...merge(-3100, 499, "Minsk (povos bálticos)", ["Minsk region"]),
  ...merge(-3100, 499, "Riazã e Murom (povos fínicos)", ["RU Ryazan"]),
  ...merge(-3100, 499, "Silésia (povos germânicos)", ["Silesia"]),
  ...merge(-3100, 499, "Morávia (quados e outros povos germânicos)", ["CZ Moravia"]),
  ...merge(-3100, 499, "Pomerélia (povos germânicos)", ["Royal Prussia", "PL Danzig", "PL Pomerelia"]),
  ...merge(-3100, 499, "Mecklemburgo (povos germânicos)", ["Mecklenburg-Schwerin", "Mecklenburg-Strelitz"]),
  ...merge(-3100, 499, "Pomerânia (rúgios e outros povos germânicos)", ["SwPom South", "SwPom"]),
  ...merge(-3100, 499, "Schleswig (anglos)", ["Duchy of Schleswig"]),
  ...merge(-3100, 499, "Wagria (povos germânicos)", ["Free City of Lübeck"]),
  ...merge(454, 499, "Ucrânia ocidental (povos germânicos e eslavos primitivos)", ["Right-bank Ukraine", "Podolia", "Hetmanate L", "Hetmanate R"]),

  // ---------------- rodadas 200–299
  // Roma: Severos (193–235), crise do séc. III (235–284); Império Gálico (260–274, sem a Hispânia desde 269); Palmira (Zenóbia,
  // Egito e Síria, 270–272); Agri Decumates perdidos c. 260; Dácia abandonada por Aureliano (271); Diocleciano (284)
  // (Crisis of the Third Century, Gallic Empire, Palmyrene Empire, Agri Decumates, Roman Dacia)
  ...(() => {
    const out = [];
    const GAUL = ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg", "Alsace-Lorraine", "Lorraine",
      "Rhine Left", "Palatinate", "Savoy and Nice", "Nice", "Geneva", "Valais", "Switzerland", "FR Burgundy", "FR Comtat", "Franche-Comte",
      "FR Provence", "Grasse", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Septimania", "Roussillon", "FR Bretagne"];
    const BRIT = ["United Kingdom of Great Britain and Ireland", "GB Wales"];
    const HISP = ["Spain", "ES Galicia", "Portugal", "PT Lisbon", "PT South", "ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo",
      "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza", "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria", "Catalonia", "Andorra"];
    const REST = ["Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena",
      "Liguria", "Venice", "Romagna", "Marche and Umbria", "Papal States", "Umbria", "Two Sicilies", "Sicily", "Illyria", "Austria Hungary",
      "Kingdom of Bavaria", "Tyrol", "Salzburg", "Dalmatia", "Bosnia-Herzegovina", "HR Croatia", "Tunisia", "Algeria", "Italy", "Corsica", "Majorca", "Minorca",
      "Ottoman Empire", "Libya", "TR Diyarbakir", "Bulgaria", "Eastern Rumelia", "Northern Dobruja", "Kosovo and Macedonia", "MK North", "Serbia 1878 gains",
      "Serbia", "Montenegro", "Ottoman Sandzak", "Niksic", "Montenegro 1878 gains", "Ulcinj", "Albania", "Cyprus"];
    const PAL = ["Egyptian Syria", "Egypt"], AGRI = ["Kingdom of Württemberg", "Grand Duchy of Baden"];
    const N = [[200, 234, "Império Romano (dinastia severiana)"], [235, 283, "Império Romano (crise do século III)"], [284, 299, "Império Romano (Diocleciano)"]];
    for (let y = 200; y <= 299; y++) {
      const r = [...REST];
      if (y <= 269 || y >= 273) r.push(...PAL);
      if (y <= 259) r.push(...AGRI);
      if (y <= 259 || y >= 274) r.push(...GAUL, ...BRIT, ...HISP);
      else if (y >= 269) r.push(...HISP);
      out.push(...merge(y, y, N.find(([a, b]) => a <= y && y <= b)[2], r));
      if (y >= 260 && y <= 273) out.push(...merge(y, y, "Império Gálico", y <= 268 ? [...GAUL, ...BRIT, ...HISP] : [...GAUL, ...BRIT]));
      if (y >= 270 && y <= 272) out.push(...merge(y, y, "Império de Palmira (Zenóbia)", PAL));
    }
    return out;
  })(),
  ...named(106, 270, "Hungary", "Bacia dos Cárpatos (Panônia e Dácia romanas, sármatas)", "Império Romano"),
  ...named(-3100, 105, "Hungary", "Bacia dos Cárpatos (Panônia romana, Reino da Dácia e sármatas)"), // Dácia romana em 106 (Trajan's Dacian Wars)
  ...named(271, 299, "Hungary", "Bacia dos Cárpatos (Panônia romana, sármatas e godos)"),
  ...merge(-3100, 237, "Dácios livres (carpos) e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...merge(-3100, 249, "Hesse (catos e outros povos germânicos)", ["Grand Duchy of Hesse", "Electorate of Hesse", "Duchy of Nassau", "Waldeck"]),
  // Pérsia: Ardashir I derrota Artabano IV (224) e é coroado (226); Sapor I toma a Armênia (252) e a Albânia; Tirídates III
  // restaurado c. 287 (Parthian Empire, Sasanian Empire, Arsacid dynasty of Armenia)
  ...merge(-141, 115, "Império Parta", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(116, 116, "Império Parta", ["Persia", "West Persia"]),
  ...merge(117, 223, "Império Parta", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(224, 225, "Pérsia (Ardashir I contra os partos)", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(-3100, 113, "Reino da Armênia (arsácidas)", ["Kars Oblast", "Erivan"]),
  ...merge(118, 251, "Reino da Armênia (arsácidas)", ["Kars Oblast", "Erivan"]),
  ...merge(252, 286, "Armênia (Império Sassânida)", ["Kars Oblast", "Erivan"]),
  ...named(-3100, 251, "Azerbaijani khanates", "Albânia caucasiana (reis arsácidas)"),
  // Ásia central e Índia: Império Cuchano (Vasudeva I, m. c. 225); cuchano-sassânidas na Bactriana (c. 230); Satavahanas até
  // c. 225; Afríguidas na Corásmia desde 305 (Kushan Empire, Satavahana dynasty, Afrighids)
  ...merge(-199, 229, "Império Cuchano", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand", "Kabul"]),
  ...named(-3100, 299, "India", "Norte da Índia (cuchanes e reinos locais)"),
  ...named(-3100, 224, "Maratha", "Império Satavahana"),
  ...named(-3100, 304, "Khiva", "Corásmia (reis locais)"),
  ...named(-3100, 499, "Kazakh Middle", "Estepe cazaque (cangjus, usuns e outros povos)"),
  ...named(-3100, 283, "CN Kokonor", "Qinghai (qiangues)"),
  ...named(189, 249, "Imperial Japan", "Japão (Yamatai e outros reinos)"),
  ...named(-3100, 188, "Imperial Japan", "Japão (reinos de Wa)"), // Himiko c. 189 (Himiko)
  // China: fim dos Han Orientais (senhores da guerra; Xian abdica em 220); Três Reinos: Wei (220), Shu Han (221), Wu (222); Wei
  // toma Liaodong dos Gongsun (238) e Shu (263); Jin (266) conquista Wu (280) (End of the Han dynasty, Three Kingdoms)
  ...(() => {
    const out = [];
    const S = ["CN Jiangnan", "CN Zhejiang", "CN Fujian", "CN Jiangxi", "CN Hunan", "CN Guangdong", "CN Guangxi", "Hong Kong", "Macau", "CN Hubei"];
    const NO = ["Manchu Empire", "CN Henan", "CN Shanxi", "CN Guanzhong", "CN Shaanxi"];
    for (let y = 200; y <= 299; y++) {
      const g = {};
      const add = (n, k) => { (g[n] = g[n] || []).push(...k); };
      const north = y <= 219 ? "Dinastia Han Oriental (senhores da guerra)" : y <= 265 ? "Cao Wei" : "Dinastia Jin Ocidental";
      add(north, NO);
      if (y >= 238) add(north, ["CN Liaodong"]);
      add(y <= 213 ? "Dinastia Han Oriental (senhores da guerra)" : y <= 220 ? "Shu (Liu Bei)" : y <= 263 ? "Shu Han" : north, ["CN Sichuan"]);
      add(y <= 219 ? "Dinastia Han Oriental (senhores da guerra)" : y <= 221 ? "Wu (Sun Quan)" : y <= 279 ? "Wu Oriental" : "Dinastia Jin Ocidental", S);
      for (const [n, k] of Object.entries(g)) out.push(...merge(y, y, n, k));
    }
    return out;
  })(),
  ...named(189, 237, "CN Liaodong", "Liaodong (clã Gongsun)"),

  // ---------------- rodadas 100–199
  // Roma: Trajano (Dácia em 106; Armênia 114–117 e Mesopotâmia 116–117), Adriano, Antonino Pio, Marco Aurélio, Cômodo; ano dos
  // cinco imperadores (193) e guerras de Severo contra Níger (193–194) e Albino (195–197) (Nerva–Antonine dynasty, Trajan's Parthian
  // campaign, Year of the Five Emperors)
  ...(() => {
    const out = [];
    const ALL = ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg", "Alsace-Lorraine", "Lorraine",
      "Rhine Left", "Palatinate", "Savoy and Nice", "Nice", "Geneva", "Valais", "Switzerland", "FR Burgundy", "FR Comtat", "Franche-Comte",
      "FR Provence", "Grasse", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Septimania", "Roussillon", "FR Bretagne",
      "United Kingdom of Great Britain and Ireland", "GB Wales",
      "Spain", "ES Galicia", "Portugal", "PT Lisbon", "PT South", "ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo",
      "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza", "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria", "Catalonia", "Andorra",
      "Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena",
      "Liguria", "Venice", "Romagna", "Marche and Umbria", "Papal States", "Umbria", "Two Sicilies", "Sicily", "Illyria", "Austria Hungary",
      "Kingdom of Bavaria", "Tyrol", "Salzburg", "Dalmatia", "Bosnia-Herzegovina", "HR Croatia", "Tunisia", "Algeria", "Italy", "Corsica", "Majorca", "Minorca",
      "Ottoman Empire", "Libya", "TR Diyarbakir", "Bulgaria", "Eastern Rumelia", "Northern Dobruja", "Kosovo and Macedonia", "MK North", "Serbia 1878 gains",
      "Serbia", "Montenegro", "Ottoman Sandzak", "Niksic", "Montenegro 1878 gains", "Ulcinj", "Albania", "Cyprus", "Egyptian Syria", "Egypt",
      "Kingdom of Württemberg", "Grand Duchy of Baden"];
    const N = [[100, 192, "Império Romano (dinastia nerva-antonina)"], [193, 194, "Império Romano (guerra civil: Septímio Severo e Pescênio Níger)"],
      [195, 197, "Império Romano (guerra civil: Septímio Severo e Clódio Albino)"], [198, 199, "Império Romano (dinastia severiana)"]];
    for (let y = 100; y <= 199; y++) {
      const k = [...ALL];
      if (y >= 114 && y <= 117) k.push("Kars Oblast", "Erivan");
      if (y === 116) k.push("IQ Baghdad");
      out.push(...merge(y, y, N.find(([a, b]) => a <= y && y <= b)[2], k));
    }
    return out;
  })(),
  ...merge(100, 113, "Reino da Armênia (arsácidas)", ["Kars Oblast", "Erivan"]),
  ...merge(118, 199, "Reino da Armênia (arsácidas)", ["Kars Oblast", "Erivan"]),
  ...merge(100, 115, "Império Parta", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(116, 116, "Império Parta", ["Persia", "West Persia"]),
  ...merge(117, 199, "Império Parta", ["Persia", "IQ Baghdad", "West Persia"]),
  ...merge(100, 105, "Dácia (Decébalo) e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...named(100, 299, "Scotland", "Caledônia (caledônios e outros povos)"),
  ...named(300, 499, "Scotland", "Caledônia (pictos e outros povos)"),
  // China: Han Oriental; Turbantes Amarelos (184) e senhores da guerra depois de Dong Zhuo (189–190) (Eastern Han dynasty)
  ...(() => {
    const out = [];
    const K = ["Manchu Empire", "CN Henan", "CN Shanxi", "CN Guanzhong", "CN Shaanxi", "CN Sichuan", "CN Jiangnan", "CN Zhejiang", "CN Fujian", "CN Jiangxi",
      "CN Hunan", "CN Guangdong", "CN Guangxi", "Hong Kong", "Macau", "CN Hubei"];
    for (let y = 100; y <= 199; y++)
      out.push(...merge(y, y, y <= 183 ? "Dinastia Han Oriental" : y <= 189 ? "Dinastia Han Oriental (Turbantes Amarelos)" : "Dinastia Han Oriental (senhores da guerra)", y <= 188 ? [...K, "CN Liaodong"] : K));
    return out;
  })(),

  // ---------------- rodadas 1–99
  // Roma: Augusto e júlio-claudianos, ano dos quatro imperadores (68–69), flavianos, Nerva e Trajano (List of Roman emperors);
  // Britânia desde 43 (Roman conquest of Britain), Gales conquistado em 78 (Agricola); Agri Decumates ocupados pelos flavianos
  // (Agri Decumates; aqui desde 74)
  ...(() => {
    const out = [];
    const ALL = ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg", "Alsace-Lorraine", "Lorraine",
      "Rhine Left", "Palatinate", "Savoy and Nice", "Nice", "Geneva", "Valais", "Switzerland", "FR Burgundy", "FR Comtat", "Franche-Comte",
      "FR Provence", "Grasse", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Septimania", "Roussillon", "FR Bretagne",
      "Spain", "ES Galicia", "Portugal", "PT Lisbon", "PT South", "ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo",
      "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza", "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria", "Catalonia", "Andorra",
      "Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena",
      "Liguria", "Venice", "Romagna", "Marche and Umbria", "Papal States", "Umbria", "Two Sicilies", "Sicily", "Illyria", "Austria Hungary",
      "Kingdom of Bavaria", "Tyrol", "Salzburg", "Dalmatia", "Bosnia-Herzegovina", "HR Croatia", "Tunisia", "Algeria", "Italy", "Corsica", "Majorca", "Minorca",
      "Ottoman Empire", "Libya", "TR Diyarbakir", "Bulgaria", "Eastern Rumelia", "Northern Dobruja", "Kosovo and Macedonia", "MK North", "Serbia 1878 gains",
      "Serbia", "Montenegro", "Ottoman Sandzak", "Niksic", "Montenegro 1878 gains", "Ulcinj", "Albania", "Cyprus", "Egyptian Syria", "Egypt"];
    const N = [[1, 67, "Império Romano (dinastia júlio-claudiana)"], [68, 69, "Império Romano (guerra civil: ano dos quatro imperadores)"],
      [70, 95, "Império Romano (dinastia flaviana)"], [96, 99, "Império Romano (dinastia nerva-antonina)"]];
    for (let y = 1; y <= 99; y++) {
      const k = [...ALL];
      if (y >= 43) k.push("United Kingdom of Great Britain and Ireland");
      if (y >= 78) k.push("GB Wales");
      if (y >= 74) k.push("Kingdom of Württemberg", "Grand Duchy of Baden");
      out.push(...merge(y, y, N.find(([a, b]) => a <= y && y <= b)[2], k));
    }
    return out;
  })(),
  ...merge(1, 42, "Britânia (reinos e tribos dos bretões)", ["United Kingdom of Great Britain and Ireland", "GB Wales"]),
  ...merge(43, 77, "Gales (tribos dos bretões)", ["GB Wales"]),
  ...merge(-3100, 73, "Sudoeste da Germânia (povos germânicos)", ["Kingdom of Württemberg", "Grand Duchy of Baden"]),
  // Mauritânia: reino cliente (Juba II, Ptolomeu) até 40; província desde 44 (Mauretania)
  ...named(1, 39, "Morocco", "Reino da Mauritânia (cliente de Roma)"),
  // Armênia: disputada entre Roma e os partos até Tirídates I (52–54; Arsacid dynasty of Armenia, Treaty of Rhandeia)
  ...merge(1, 53, "Reino da Armênia (disputado entre Roma e os partos)", ["Kars Oblast", "Erivan"]),
  ...merge(54, 99, "Reino da Armênia (arsácidas)", ["Kars Oblast", "Erivan"]),
  ...merge(1, 99, "Império Parta", ["Persia", "IQ Baghdad", "West Persia"]),
  // Dácia: Decébalo rei em 87 (Decebalus)
  ...merge(1, 86, "Dácia e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...merge(87, 99, "Dácia (Decébalo) e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  // China: Han Ocidental até 8; Xin de Wang Mang (9–23); guerra civil (23–24); Han Oriental de Guangwu (25), Chengjia de Gongsun Shu em
  // Sichuan até 36 (Xin dynasty, Chengjia, Han dynasty)
  ...(() => {
    const out = [];
    const K = ["Manchu Empire", "CN Henan", "CN Shanxi", "CN Guanzhong", "CN Shaanxi", "CN Jiangnan", "CN Zhejiang", "CN Fujian", "CN Jiangxi",
      "CN Hunan", "CN Guangdong", "CN Guangxi", "Hong Kong", "Macau", "CN Hubei", "CN Liaodong"];
    for (let y = 1; y <= 99; y++) {
      const n = y <= 8 ? "Dinastia Han Ocidental" : y <= 22 ? "Dinastia Xin (Wang Mang)" : y <= 24 ? "China (guerra civil após a queda de Wang Mang)"
        : y <= 36 ? "Dinastia Han Oriental (guerras de reunificação)" : "Dinastia Han Oriental";
      out.push(...merge(y, y, n, y >= 25 && y <= 36 ? K : [...K, "CN Sichuan"]));
    }
    return out;
  })(),
  ...named(25, 36, "CN Sichuan", "Chengjia (Gongsun Shu)"),
  // Vietnã: revolta das irmãs Trưng (40–43; Trưng sisters)
  ...named(40, 42, "French Indochina", "Revolta das irmãs Trưng"),
  ...named(1, 39, "French Indochina", "Vietnã (Jiaozhou, sob dinastias chinesas)"),
  ...named(43, 99, "French Indochina", "Vietnã (Jiaozhou, sob dinastias chinesas)"),
  // Bacia do Tarim: protetorado Han até 8, abandonado (8–22), Ban Chao desde 91, abandonado em 107, Ban Yong em 123
  // (Protectorate of the Western Regions)
  ...named(1, 7, "Xinjiang", "Turquestão Oriental (Protetorado das Regiões Ocidentais, dinastia Han)"),
  ...named(8, 90, "Xinjiang", "Turquestão Oriental (cidades-estado do Tarim)"),
  ...named(91, 106, "Xinjiang", "Turquestão Oriental (Protetorado das Regiões Ocidentais, dinastia Han)"),
  ...named(107, 122, "Xinjiang", "Turquestão Oriental (cidades-estado do Tarim)"),
  // Xiongnu: divisão em 48; xianbeis derrotam os xiongnus do norte em 87 e os absorvem nos anos 90 (Xiongnu); quitanos só desde 388
  // (Khitan people: separam-se dos kumo xi em 388)
  ...named(1, 47, "Mongolia", "Império Xiongnu"),
  ...named(48, 92, "Mongolia", "Xiongnus do Norte"),
  ...named(93, 99, "Mongolia", "Mongólia (xianbeis)"),
  ...named(1, 47, "CN Inner Mongolia", "Império Xiongnu (sul)"),
  ...named(48, 99, "CN Inner Mongolia", "Xiongnus do Sul e wuhuans (tributários dos Han)"),
  ...named(100, 387, "CN Inner Mongolia", "Xianbeis e wuhuans"),
  // Cuchanes: Kujula Kadphises une os iuechis c. 30 (Kushan Empire); Sátrapas Ocidentais desde 35 (Western Satraps)
  ...merge(-199, 29, "Báctria e Sogdiana (iuechis e outros povos)", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand", "Kabul"]),
  ...merge(30, 99, "Império Cuchano", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand", "Kabul"]),
  ...named(1, 29, "India", "Norte da Índia (indo-citas, indo-partas e reinos locais)"),
  ...named(30, 99, "India", "Norte da Índia (indo-partas, cuchanes e reinos locais)"),
  ...merge(-3100, 34, "Gujarate e Malwa (indo-citas e malavas)", ["IN Malwa", "IN Gujarat"]),
  ...merge(35, 99, "Sátrapas Ocidentais", ["IN Malwa", "IN Gujarat"]),
  // nomes que desciam até o piso sem existir ainda: Funan (séc. I) antes de Chenla (c. 550; Chenla); Dvaravati séc. VI–VII
  // (Dvaravati: proto-Dvaravati séc. IV–V); Ganga oriental 493 (Eastern Ganga dynasty); Guhilas 566 (Guhila dynasty); Kalingga/Sunda
  // depois de Tarumanagara (358); Pallavas c. 275; francos c. 260; saxões c. 150 (Ptolomeu); seis zhaos séc. VII; período formativo
  // muísca até 500 (Muisca)
  ...named(-3100, 549, "Cambodia", "Camboja (Funan)"),
  ...named(-3100, 599, "Rattanakosin Kingdom", "Sião central (povos mons)"),
  ...named(-3100, 492, "Orissa", "Kalinga (chefes locais)"),
  ...named(-3100, 565, "IN Rajputana", "Rajastão (reinos locais)"),
  ...named(-3100, 699, "Afghanistan", "Gur (chefes locais)"),
  ...named(-3100, 357, "ID Java", "Java (reinos locais)"),
  ...named(358, 668, "ID Java", "Java (Tarumanagara e outros reinos)"),
  ...named(-3100, 274, "Mysore", "Sul da Índia (Cheras, Cholas, Pandias e outros reinos)"),
  ...named(-3100, 599, "Three Feudatories", "Yunnan (povos locais e comandarias chinesas)"),
  ...named(-3100, 499, "Colombia", "Povos indígenas"),
  ...named(-3100, 259, "NRW", "Baixo Reno e Vestfália (povos germânicos)"),
  ...merge(-3100, 149, "Baixa Saxônia (queruscos, caucos e outros povos germânicos)", ["Kingdom of Hanover", "Duchy of Brunswick", "Bremen-Verden", "Free City of Bremen"]),
  ...named(-3100, 149, "Duchy of Holstein", "Holstein (povos germânicos)"),
  ...merge(-3100, 259, "Frísia (frísios e outros povos germânicos)", ["Netherlands", "Dutch East"]),

  // ---------------- rodadas 99 a.C.–1 a.C. (anos −99 a −1; não há ano 0)
  // Roma: República (Guerra Social 91–88, guerras civis de Mário e Sula 87–82, de César 49–45, depois da morte de César 44–43,
  // Segundo Triunvirato 42–33, Otaviano contra Marco Antônio 32–30) e Augusto (27 a.C.). Gália conquistada por César (58–50; aqui
  // desde 51 a.C.), Síria por Pompeu (64), Creta por Metelo (66), Cirenaica província em 74, Numídia (África Nova) em 46, Egito em 30,
  // Chipre romano 58–48 (dado a Cleópatra 47–30), Mésia por Crasso (28), Récia e Nórica em 15, Galécia/Cantábria nas guerras
  // cantábricas (29–19), Ilírico interior por Otaviano (35–33), Panônia em 9 a.C. (Roman Republic, Gallic Wars, Cantabrian Wars, Moesia,
  // Raetia, Crete and Cyrenaica, Numidia)
  ...(() => {
    const out = [];
    const BASE = ["Spain", "Portugal", "PT Lisbon", "PT South", "ES Andalusia", "Gibraltar", "ES Granada", "ES Malaga", "ES Almeria", "ES Toledo",
      "ES Extremadura", "ES Murcia", "Valencia", "ES Zaragoza", "ES Lleida", "ES Tortosa", "ES Navarra", "ES Aragon", "ES Douro Sul", "ES Soria", "Catalonia", "Andorra",
      "Lombardy", "Novara", "Duchy of Parma", "Piedmont", "Venetia", "Trentino", "Gorizia", "Tuscany", "Lucca", "Duchy of Modena",
      "Liguria", "Venice", "Romagna", "Marche and Umbria", "Papal States", "Umbria", "Two Sicilies", "Sicily", "Italy", "Corsica", "Majorca", "Minorca",
      "FR Provence", "Grasse", "FR Comtat", "FR Septimania", "Roussillon", "Savoy and Nice", "Nice", "Geneva",
      "Dalmatia", "Tunisia", "Ottoman Empire", "Kosovo and Macedonia", "MK North", "Montenegro", "Ottoman Sandzak", "Niksic", "Montenegro 1878 gains", "Ulcinj", "Albania"];
    const GAUL = ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg", "Alsace-Lorraine", "Lorraine",
      "Rhine Left", "Palatinate", "Switzerland", "Valais", "FR Burgundy", "Franche-Comte", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Bretagne"];
    const ALPS = ["Kingdom of Bavaria", "Tyrol", "Salzburg", "Austria Hungary", "Illyria"];
    const N = [[-99, -92, "República Romana"], [-91, -88, "República Romana (Guerra Social)"], [-87, -82, "República Romana (guerra civil: Mário e Sula)"],
      [-81, -50, "República Romana"], [-49, -45, "República Romana (guerra civil de César)"], [-44, -43, "República Romana (guerra civil após a morte de César)"],
      [-42, -33, "República Romana (Segundo Triunvirato)"], [-32, -30, "República Romana (guerra civil: Otaviano e Marco Antônio)"],
      [-29, -28, "República Romana (Otaviano)"], [-27, -1, "Império Romano (dinastia júlio-claudiana)"]];
    for (let y = -99; y <= -1; y++) {
      const k = [...BASE];
      if (y >= -74) k.push("Libya");
      if (y >= -66) k.push("Crete");
      if (y >= -64) k.push("Egyptian Syria", "TR Cilicia");
      if (y >= -58 && y <= -48) k.push("Cyprus");
      if (y >= -51) k.push(...GAUL);
      if (y >= -46) k.push("Algeria");
      if (y >= -33) k.push("Bosnia-Herzegovina", "HR Croatia");
      if (y >= -30) k.push("Egypt", "Cyprus");
      if (y >= -28) k.push("Serbia", "Serbia 1878 gains", "Bulgaria", "Eastern Rumelia", "Northern Dobruja");
      if (y >= -19) k.push("ES Galicia");
      if (y >= -15) k.push(...ALPS);
      out.push(...merge(y, y, N.find(([a, b]) => a <= y && y <= b)[2], k));
    }
    return out;
  })(),
  ...merge(-99, -52, "Gália (povos gauleses)", ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg",
    "Alsace-Lorraine", "Lorraine", "Rhine Left", "Palatinate", "Switzerland", "Valais", "FR Burgundy", "Franche-Comte", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Bretagne"]),
  ...merge(-99, -20, "Galécia (galaicos e outros povos)", ["ES Galicia"]),
  ...merge(-99, -16, "Récia e Nórica (récios e Reino Nórico)", ["Kingdom of Bavaria", "Tyrol", "Salzburg", "Austria Hungary", "Illyria"]),
  ...merge(-99, -34, "Ilírico interior (dálmatas, panônios e outros povos)", ["Bosnia-Herzegovina", "HR Croatia"]),
  ...merge(-99, -29, "Mésia e Trácia (mésios, getas e reinos trácios)", ["Serbia", "Serbia 1878 gains", "Bulgaria", "Eastern Rumelia", "Northern Dobruja"]),
  ...merge(-99, -47, "Reino da Numídia", ["Algeria"]),
  ...named(-99, -1, "Morocco", "Reino da Mauritânia"),
  ...named(-99, -75, "Libya", "Cirenaica (cidades gregas) e tribos líbias"),
  ...named(-99, -67, "Crete", "Creta (cidades gregas)"),
  // Egito ptolemaico até 30 a.C.; Chipre ptolemaico até 58 e de novo 47–30 (Ptolemaic Kingdom)
  ...merge(-99, -59, "Reino Ptolemaico", ["Egypt", "Cyprus"]),
  ...merge(-58, -48, "Reino Ptolemaico", ["Egypt"]),
  ...merge(-47, -31, "Reino Ptolemaico", ["Egypt", "Cyprus"]),
  // Síria: selêucidas; Tigranes da Armênia em 83, Antíoco XIII restaurado por Luculo em 69; província romana em 64 (Tigranes the Great)
  ...merge(-99, -84, "Império Selêucida", ["Egyptian Syria", "TR Cilicia"]),
  ...merge(-83, -70, "Reino da Armênia (Tigranes, o Grande)", ["Egyptian Syria", "TR Cilicia", "Kars Oblast", "Erivan"]),
  ...merge(-69, -65, "Império Selêucida", ["Egyptian Syria", "TR Cilicia"]),
  ...merge(-99, -84, "Reino da Armênia (artáxidas)", ["Kars Oblast", "Erivan"]),
  ...merge(-69, -1, "Reino da Armênia (artáxidas)", ["Kars Oblast", "Erivan"]),
  ...merge(-99, -1, "Império Parta", ["Persia", "IQ Baghdad", "West Persia"]),
  // Dácia: Burebista c. 60–44 a.C. (Burebista)
  ...merge(-99, -61, "Dácia (getas e dácios) e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...merge(-60, -44, "Reino da Dácia (Burebista)", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...merge(-43, -1, "Dácia (getas e dácios) e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...named(-99, -10, "Hungary", "Bacia dos Cárpatos (celtas, panônios e dácios)"),
  ...named(-9, -1, "Hungary", "Bacia dos Cárpatos (Panônia romana, dácios e outros povos)"),
  // boios na Boêmia até os marcomanos de Marobóduo (c. 9–6 a.C.; Marcomanni); quados na Morávia na mesma época
  ...merge(-99, -10, "Boêmia (boios)", ["Bohemia"]),
  ...merge(-99, -10, "Morávia (celtas e outros povos)", ["CZ Moravia"]),
  ...merge(-99, 42, "Britânia (reinos e tribos dos bretões)", ["United Kingdom of Great Britain and Ireland", "GB Wales"]),
  ...named(-99, 99, "Scotland", "Caledônia (caledônios e outros povos)"),
  // China: Han Ocidental; Goguryeo 37 a.C. (Goguryeo); Protetorado das Regiões Ocidentais desde 60 a.C.
  ...(() => {
    const out = [];
    const K = ["Manchu Empire", "CN Henan", "CN Shanxi", "CN Guanzhong", "CN Shaanxi", "CN Jiangnan", "CN Zhejiang", "CN Fujian", "CN Jiangxi",
      "CN Hunan", "CN Guangdong", "CN Guangxi", "Hong Kong", "Macau", "CN Hubei", "CN Liaodong", "CN Sichuan"];
    for (let y = -99; y <= -1; y++) out.push(...merge(y, y, "Dinastia Han Ocidental", K));
    return out;
  })(),
  ...named(-99, -38, "Korea", "Coreia (comandarias chinesas, Buyeo e Samhan)"),
  ...named(-99, -38, "CN Manchuria", "Manchúria (Buyeo e outros povos)"),
  ...named(-99, -61, "Xinjiang", "Turquestão Oriental (cidades-estado do Tarim, sob os xiongnus)"),
  ...named(-60, 7, "Xinjiang", "Turquestão Oriental (Protetorado das Regiões Ocidentais, dinastia Han)"),
  ...named(-99, -1, "Mongolia", "Império Xiongnu"),
  ...named(-99, -1, "CN Inner Mongolia", "Império Xiongnu (sul)"),
  ...named(-99, -1, "India", "Norte da Índia (indo-gregos, indo-citas e reinos locais)"),
  ...named(-99, 0, "Cambodia", "Camboja (povos locais)"),
  ...named(-99, 0, "Ethiopia", "Etiópia (reinos pré-axumitas)"),

  // ---------------- nomes de ilhas e regiões que desciam até o piso com nomes de outras épocas (9/dez)
  // Egeu, Rodes, Malta, Ragusa e Kotor seguem o Império Romano (Malta romana desde 218 a.C.; Rodes aliada até a anexação por Cláudio em
  // 44; Ragusa só fundada no séc. VII, antes Epidauro dálmata); Malta bizantina só desde 535 (Malta: history)
  ...join(-3100, 394, "Ottoman Empire", "Aegean Islands"),
  ...named(-3100, 43, "_null_159", "Rodes (república aliada de Roma)"),
  ...join(44, 394, "Ottoman Empire", "_null_159"),
  ...join(-3100, 613, "Dalmatia", "Dubrovnik", "Bay of Kotor"),
  ...join(-3100, 534, "Sicily", "Malta"),
  // Sofena (Diyarbakır) e Vaspurakan (Van) com a Armênia (emires e príncipes Artsruni são de séculos depois)
  ...join(-3100, -1, "Erivan", "TR Van"),
  ...join(-95, -1, "Erivan", "TR Diyarbakir"), // Sofena anexada por Tigranes c. 95 a.C.
  ...join(1, 386, "Erivan", "TR Van"),
  // Champa só desde 192 (Champa); antes a comandaria Han de Rinan
  ...named(-3100, 191, "VN Quang Nam", "Rinan (comandaria Han) e povos chams"),
  ...named(-3100, 839, "Trucial Oman", "Costa do Golfo Pérsico (tribos árabes)"),
  ...named(-3100, 839, "Mosquito Coast", "Costa dos Mosquitos (povos indígenas)"), // misquitos só no séc. XVII
  // Ezo: Epi-Jomon até c. 600, Okhotsk desde o séc. V, Satsumon desde o séc. VII (Epi-Jōmon period, Okhotsk culture, Satsumon culture)
  ...named(-3100, 399, "Ezo", "Ezo (cultura Epi-Jomon)"),
  ...named(400, 599, "Ezo", "Ezo (culturas Epi-Jomon e Okhotsk)"),
  ...named(-3100, 839, "North Kurils", "Curilas do Norte (povos locais)"),
  ...named(-3100, 839, "French Polynesia", "Polinésia oriental (povoamento incerto)"), // Taiti povoado entre c. 300 e c. 1100 conforme o estudo
  ...named(-3100, 839, "Niue", "Niue (desabitada)"), // povoada c. 900 (Niue)
  ...named(-3100, 699, "Zanzibar", "Zanzibar e Pemba (povos locais)"),
  ...named(-3100, 699, "Mozambique PT", "Costa de Moçambique (povos locais)"),
  ...named(-3100, 499, "Faroe Islands", "Ilhas Faroé (desabitadas)"), // monges irlandeses no séc. VI, nórdicos no IX
  ...named(-3100, 839, "Goa", "Goa (reinos locais)"),
  ...named(-3100, 839, "Qatar", "Catar (tribos árabes)"),
  ...merge(-3100, 839, "Bornéu do norte (povos locais)", ["Brunei"]),
  ...named(-3100, 839, "Manipur", "Manipur (meiteis e outros povos)"),

  // ---------------- rodadas 199 a.C.–100 a.C. (anos −199 a −100)
  // Roma: Gália Cisalpina (ínsubres 194, boios 191), Hispânia interior (Lusitânia 139, Numância 133), Ilírico de Gêncio (168), Macedônia
  // (Pidna 168, província 148), Grécia e Cartago (146), Baleares (123), Gália Narbonense (121) (Roman Republic, Macedonian Wars, Third
  // Punic War, Numantine War, Gallia Narbonensis)
  ...(() => {
    const out = [];
    const ITA = ["Duchy of Modena", "Tuscany", "Lucca", "Liguria", "Venice", "Venetia", "Trentino", "Gorizia", "Romagna", "Marche and Umbria",
      "Papal States", "Umbria", "Two Sicilies", "Sicily", "Italy", "Corsica", "Ionian Islands"];
    const CIS = ["Lombardy", "Novara", "Piedmont", "Duchy of Parma"];
    const HCOAST = ["Catalonia", "Valencia", "ES Tortosa", "ES Murcia", "ES Almeria", "ES Granada", "ES Malaga", "ES Andalusia", "ES Lleida", "ES Zaragoza",
      "ES Aragon", "ES Navarra"];
    const HINT = ["Spain", "ES Toledo", "ES Extremadura", "ES Douro Sul", "ES Soria", "Portugal", "PT Lisbon", "PT South"];
    const NARB = ["FR Provence", "Grasse", "FR Comtat", "FR Septimania", "Roussillon", "Savoy and Nice", "Nice", "Geneva"];
    const N = [[-199, -100, "República Romana"]];
    for (let y = -199; y <= -100; y++) {
      const k = [...ITA, ...HCOAST];
      if (y >= -191) k.push(...CIS);
      if (y >= -168) k.push("Albania", "Montenegro", "Ulcinj", "Niksic", "Montenegro 1878 gains", "Ottoman Sandzak");
      if (y >= -148) k.push("Ottoman Macedonia", "Western Thrace", "Kosovo and Macedonia", "MK North");
      if (y >= -167) k.push("Epirus");
      if (y >= -146) k.push("Tunisia", "Greece", "Achaea", "Tinos");
      if (y >= -133) k.push(...HINT);
      if (y >= -123) k.push("Majorca", "Minorca");
      if (y >= -121) k.push(...NARB);
      out.push(...merge(y, y, "República Romana", k));
    }
    return out;
  })(),
  ...merge(-199, -192, "Gália Cisalpina (ínsubres, boios e outros povos)", ["Lombardy", "Novara", "Piedmont", "Duchy of Parma"]),
  ...merge(-199, -134, "Hispânia interior (celtiberos, lusitanos e outros povos)", ["Spain", "ES Toledo", "ES Extremadura", "ES Douro Sul", "ES Soria",
    "Portugal", "PT Lisbon", "PT South"]),
  ...merge(-199, -100, "Galécia (galaicos e outros povos)", ["ES Galicia"]),
  ...merge(-199, -124, "Ilhas Baleares (povos talaióticos)", ["Majorca", "Minorca"]),
  ...merge(-199, -122, "Gália do Sul (Massália, gauleses e lígures)", ["FR Provence", "Grasse", "FR Comtat", "FR Septimania", "Roussillon", "Savoy and Nice", "Nice", "Geneva"]),
  ...merge(-199, -100, "Gália (povos gauleses)", ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg",
    "Alsace-Lorraine", "Lorraine", "Rhine Left", "Palatinate", "Switzerland", "Valais", "FR Burgundy", "Franche-Comte", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Bretagne"]),
  ...merge(-199, -100, "Récia e Nórica (récios e Reino Nórico)", ["Kingdom of Bavaria", "Tyrol", "Salzburg", "Austria Hungary", "Illyria"]),
  ...merge(-199, -100, "Ilírico interior (dálmatas, panônios e outros povos)", ["Bosnia-Herzegovina", "HR Croatia"]),
  // Ilíria: reino de Gêncio até 168 (Illyrian kingdom); dálmatas e cidades gregas na costa depois
  ...merge(-199, -169, "Reino Ilírio", ["Dalmatia", "Albania", "Montenegro", "Ulcinj", "Niksic", "Montenegro 1878 gains", "Ottoman Sandzak"]),
  ...merge(-168, -100, "Dalmácia (dálmatas e cidades gregas)", ["Dalmatia"]),
  ...merge(-199, -100, "Mésia e Trácia (mésios, getas e reinos trácios)", ["Serbia", "Serbia 1878 gains", "Bulgaria", "Eastern Rumelia", "Northern Dobruja", "East Thrace"]),
  // Grécia: Macedônia até Pidna (168), quatro repúblicas (167–149); ligas Aqueia e Etólia, Atenas; Corinto destruída em 146
  ...merge(-199, -168, "Reino da Macedônia", ["Ottoman Macedonia", "Western Thrace", "Kosovo and Macedonia", "MK North"]),
  ...merge(-167, -149, "Macedônia (quatro repúblicas sob Roma)", ["Ottoman Macedonia", "Western Thrace", "Kosovo and Macedonia", "MK North"]),
  ...merge(-199, -168, "Epiro (Liga Epirota)", ["Epirus"]),
  ...merge(-199, -147, "Grécia (Liga Etólia, Atenas e outras cidades)", ["Greece", "Tinos"]),
  ...merge(-199, -147, "Liga Aqueia", ["Achaea"]),
  ...named(-199, -100, "Constantinople", "Bizâncio (cidade grega)"),
  // Anatólia: Pérgamo, Bitínia, Galácia, Capadócia; Pérgamo legado a Roma em 133 (província da Ásia); Ponto (Kingdom of Pontus)
  ...named(-199, -134, "Ottoman Empire", "Anatólia (Pérgamo, Bitínia, Galácia, Capadócia e outros reinos)"),
  ...named(-133, -100, "Ottoman Empire", "Anatólia (província romana da Ásia e reinos aliados)"),
  ...named(-199, -100, "Trebizond", "Reino do Ponto"),
  ...named(-199, -100, "TR Diyarbakir", "Sofena (reino)"),
  ...named(-199, -96, "TR Diyarbakir", "Sofena (reino)"),
  // Cartago até 146; Numídia (Massinissa); Mauritânia; Cirenaica ptolomaica (Ptolomeu Ápion desde 116)
  ...merge(-199, -147, "Cartago", ["Tunisia"]),
  ...merge(-199, -100, "Reino da Numídia", ["Algeria"]),
  ...named(-199, -100, "Morocco", "Reino da Mauritânia"),
  ...named(-199, -100, "Libya", "Cirenaica (ptolomaica) e tribos líbias"),
  ...merge(-199, -100, "Reino Ptolemaico", ["Egypt", "Cyprus"]),
  ...named(-199, -100, "Crete", "Creta (cidades gregas)"),
  // selêucidas: Média perdida para os partos em 148/147, Babilônia em 141 (Parthian Empire, Seleucid Empire)
  ...merge(-199, -148, "Império Selêucida", ["Egyptian Syria", "TR Cilicia", "IQ Baghdad", "IQ North", "West Persia", "Persia"]),
  ...merge(-147, -142, "Império Selêucida", ["Egyptian Syria", "TR Cilicia", "IQ Baghdad", "IQ North"]),
  ...merge(-141, -100, "Império Selêucida", ["Egyptian Syria", "TR Cilicia"]),
  ...merge(-199, -148, "Império Parta", ["Ahal"]),
  ...merge(-147, -142, "Império Parta", ["Persia", "West Persia"]),
  ...merge(-141, -100, "Império Parta", ["Persia", "West Persia", "IQ Baghdad", "IQ North"]),
  // Armênia: orôntidas sob os selêucidas; Artaxias I independente em 189 (Artaxiad dynasty)
  ...merge(-199, -190, "Armênia (orôntidas, sob os selêucidas)", ["Kars Oblast", "Erivan"]),
  ...merge(-189, -100, "Reino da Armênia (artáxidas)", ["Kars Oblast", "Erivan"]),
  ...merge(-199, -1, "Reinos georgianos (Cólquida e Ibéria)", ["Kartli-Kakheti", "Imereti", "Mingrelia", "Guria", "Abkhazia", "Adjara"]),
  ...merge(-199, -1, "Estepe pôntica (citas e sármatas)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(-199, -100, "Dácia (getas e dácios) e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...named(-199, -100, "Hungary", "Bacia dos Cárpatos (celtas, panônios e dácios)"),
  ...merge(-199, -100, "Boêmia (boios)", ["Bohemia"]),
  ...merge(-199, -100, "Morávia (celtas e outros povos)", ["CZ Moravia"]),
  ...merge(-199, -100, "Britânia (reinos e tribos dos bretões)", ["United Kingdom of Great Britain and Ireland", "GB Wales"]),
  ...named(-199, -100, "Scotland", "Caledônia (caledônios e outros povos)"),
  // Báctria greco-bactriana até c. 120 (iuechis); indo-gregos desde c. 180; Máurias até 185 (Shunga Empire)
  ...merge(-199, -121, "Reino Greco-Bactriano", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand", "Kabul", "Merv"]),
  ...merge(-120, -100, "Báctria e Sogdiana (iuechis e outros povos)", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand", "Kabul"]),
  ...named(-199, -186, "India", "Norte da Índia (Império Máuria e reinos locais)"),
  ...named(-185, -100, "India", "Norte da Índia (Império Shunga, indo-gregos e reinos locais)"),
  ...merge(-199, -100, "Gujarate e Malwa (reinos locais)", ["IN Malwa", "IN Gujarat"]),
  ...named(-199, -100, "Maratha", "Decão (reinos locais)"),
  // China: Han Ocidental; Nanyue até 111 (anexou Âu Lạc em 179), Minyue até 110, Dian até 109, Gojoseon até 108 (Nanyue, Gojoseon)
  ...(() => {
    const out = [];
    const K = ["Manchu Empire", "CN Henan", "CN Shanxi", "CN Guanzhong", "CN Shaanxi", "CN Jiangnan", "CN Zhejiang", "CN Jiangxi",
      "CN Hunan", "CN Hubei", "CN Liaodong", "CN Sichuan"];
    for (let y = -199; y <= -100; y++) {
      const k = [...K];
      if (y >= -111) k.push("CN Guangdong", "CN Guangxi", "Hong Kong", "Macau");
      if (y >= -110) k.push("CN Fujian");
      out.push(...merge(y, y, "Dinastia Han Ocidental", k));
    }
    return out;
  })(),
  ...merge(-199, -180, "Nanyue (dinastia Zhao)", ["CN Guangdong", "CN Guangxi", "Hong Kong", "Macau"]),
  ...named(-199, -180, "French Indochina", "Âu Lạc"),
  ...merge(-179, -112, "Nanyue (dinastia Zhao)", ["CN Guangdong", "CN Guangxi", "Hong Kong", "Macau", "French Indochina"]),
  ...named(-111, -100, "French Indochina", "Vietnã (Jiaozhou, sob dinastias chinesas)"),
  ...named(-199, -111, "CN Fujian", "Minyue"),
  ...named(-199, -110, "Three Feudatories", "Reino de Dian e outros povos"),
  ...named(-199, -195, "Korea", "Gojoseon"),
  ...named(-194, -109, "Korea", "Gojoseon (Wiman Joseon)"), // Wiman tomou o trono em 194 a.C.
  ...named(-108, -100, "Korea", "Coreia (comandarias chinesas, Buyeo e Samhan)"),
  ...named(-199, -100, "CN Manchuria", "Manchúria (Buyeo e outros povos)"),
  ...named(-199, -112, "VN Quang Nam", "Centro do Vietnã (cultura Sa Huỳnh)"),
  ...named(-111, -100, "VN Quang Nam", "Rinan (comandaria Han) e povos chams"),
  ...named(-199, -100, "Xinjiang", "Turquestão Oriental (cidades-estado do Tarim, sob os xiongnus)"),
  ...named(-199, -100, "Mongolia", "Império Xiongnu"),
  ...named(-199, -100, "CN Inner Mongolia", "Império Xiongnu (sul)"),
  ...named(-199, -100, "Cambodia", "Camboja (povos locais)"),
  ...named(-199, -100, "Ethiopia", "Etiópia (reinos pré-axumitas)"),
  ...named(-199, -1, "Azerbaijani khanates", "Albânia caucasiana (reis locais)"), // arsácidas só no séc. I
  ...named(-199, -111, "North Yemen", "Reino de Sabá"), // Himiar desde 110 a.C. (Himyarite Kingdom)
  // ---------------- rodadas 299 a.C.–200 a.C. (anos −299 a −200)
  // Ahal (Nísia) e Merv: partas desde Ársaces (c. 238), Merv com os greco-bactrianos até c. 120; depois seguem a Pérsia (partas,
  // sassânidas, califado) até 839. Costa do Cáspio oriental sem Estado (daas e outras tribos nômades)
  ...join(-147, 839, "Persia", "Ahal"),
  ...join(-120, 839, "Persia", "Merv"),
  ...named(-3100, 839, "Balkan", "Costa oriental do Cáspio (tribos nômades)"),
  // Roma: Itália central; ager Gallicus (283), sul da Itália depois de Pirro e Tarento (272), Sicília (241), Sardenha e Córsega (238),
  // Corcira (229), nordeste da Hispânia (218), Valência e Cartago Nova (209), sul da Hispânia depois de Ilipa (206)
  // (Roman Republic, Pyrrhic War, First and Second Punic Wars, Carthaginian Iberia)
  ...(() => {
    const out = [];
    const CORE = ["Papal States", "Umbria", "Marche and Umbria"];
    const NE = ["Catalonia", "ES Tortosa", "ES Lleida"];
    const SUL = ["ES Andalusia", "ES Malaga", "ES Granada", "ES Almeria"];
    for (let y = -299; y <= -200; y++) {
      const r = [...CORE], c = ["Tunisia"];
      if (y >= -280) r.push("Tuscany");
      if (y >= -283) r.push("Romagna");
      if (y >= -272) r.push("Two Sicilies");
      if (y >= -241) r.push("Sicily");
      if (y >= -238) r.push("Italy", "Corsica"); else c.push("Italy");
      if (y >= -229) r.push("Ionian Islands");
      if (y >= -218) r.push(...NE);
      if (y >= -209) r.push("Valencia", "ES Murcia"); else { if (y >= -219) c.push("Valencia"); if (y >= -227) c.push("ES Murcia"); }
      if (y >= -206) r.push(...SUL); else if (y >= -237) c.push(...SUL);
      const nr = y >= -218 && y <= -201 ? "República Romana (Segunda Guerra Púnica)" : y >= -264 && y <= -241 ? "República Romana (Primeira Guerra Púnica)" : "República Romana";
      out.push(...merge(y, y, nr, r), ...merge(y, y, "Cartago", c));
    }
    return out;
  })(),
  ...named(-3100, -281, "Tuscany", "Etrúria (cidades etruscas)"),
  ...named(-3100, -284, "Romagna", "Gália Cisalpina (sênones)"),
  ...named(-3100, -273, "Two Sicilies", "Sul da Itália (samnitas, lucanos, Tarento e outras cidades gregas)"),
  ...named(-3100, -242, "Sicily", "Sicília (Siracusa e Cartago)"),
  ...named(-3100, -239, "Corsica", "Córsega (povos locais)"),
  ...named(-3100, -230, "Ionian Islands", "Ilhas Jônicas (Corcira e outras cidades gregas)"),
  ...merge(-3100, -200, "Gália Cisalpina (ínsubres, boios e outros povos)", ["Lombardy", "Novara", "Piedmont", "Duchy of Parma", "Duchy of Modena"]),
  ...merge(-3100, -200, "Ligúria (lígures)", ["Liguria", "Lucca"]),
  ...merge(-3100, -200, "Vêneto (vênetos)", ["Venetia", "Venice"]),
  ...named(-3100, -200, "Trentino", "Trentino (récios)"),
  ...named(-3100, -200, "Gorizia", "Ístria e Carso (histros e carnos)"),
  ...merge(-3100, -219, "Iberos do nordeste (ilergetas, indiketes e outros povos)", ["Catalonia", "ES Tortosa", "ES Lleida"]),
  ...named(-3100, -220, "Valencia", "Iberos do leste (edetanos e Sagunto)"),
  ...named(-3100, -228, "ES Murcia", "Iberos do sudeste (contestanos)"),
  ...merge(-3100, -238, "Sul da Hispânia (turdetanos, bastetanos e cidades fenícias)", ["ES Andalusia", "ES Malaga", "ES Granada", "ES Almeria"]),
  ...merge(-3100, -200, "Hispânia interior (celtiberos, lusitanos e outros povos)", ["Spain", "ES Toledo", "ES Extremadura", "ES Douro Sul", "ES Soria",
    "Portugal", "PT Lisbon", "PT South", "ES Zaragoza", "ES Aragon", "ES Navarra"]),
  ...merge(-3100, -200, "Galécia (galaicos e outros povos)", ["ES Galicia"]),
  ...merge(-3100, -200, "Ilhas Baleares (povos talaióticos)", ["Majorca", "Minorca"]),
  ...merge(-3100, -200, "Gália do Sul (Massália, gauleses e lígures)", ["FR Provence", "Grasse", "FR Comtat", "FR Septimania", "Roussillon", "Savoy and Nice", "Nice", "Geneva"]),
  ...merge(-3100, -200, "Gália (povos gauleses)", ["France", "Paris", "Normandy", "Calais", "FR Anjou", "Artois", "Belgium", "French Flanders", "Luxembourg",
    "Alsace-Lorraine", "Lorraine", "Rhine Left", "Palatinate", "Switzerland", "Valais", "FR Burgundy", "Franche-Comte", "FR Aquitaine", "Guyenne", "FR Poitou", "FR Bretagne"]),
  ...merge(-3100, -200, "Récia e Nórica (récios e celtas nóricos)", ["Kingdom of Bavaria", "Tyrol", "Salzburg", "Austria Hungary", "Illyria"]),
  ...merge(-3100, -200, "Ilírico interior (dálmatas, panônios e outros povos)", ["Bosnia-Herzegovina", "HR Croatia"]),
  ...merge(-3100, -200, "Ilíria (reinos ilírios)", ["Dalmatia", "Albania", "Montenegro", "Ulcinj", "Niksic", "Montenegro 1878 gains", "Ottoman Sandzak"]),
  // Trácia: Lisímaco até Corupédio (281); depois reinos trácios e o reino celta de Tylis (c. 277–212)
  ...merge(-299, -200, "Mésia e Trácia (mésios, getas e reinos trácios)", ["Serbia", "Serbia 1878 gains", "Bulgaria", "Eastern Rumelia", "Northern Dobruja"]),
  ...named(-299, -282, "East Thrace", "Reino de Lisímaco (Trácia)"),
  ...named(-281, -200, "East Thrace", "Trácia (reinos trácios e celtas de Tylis)"),
  // Macedônia (Cassandro, Demétrio, Pirro e Lisímaco, Antígono II desde 277), Epiro de Pirro até 232, ligas Etólia e Aqueia (refeita em 280)
  ...merge(-299, -200, "Reino da Macedônia", ["Ottoman Macedonia", "Western Thrace", "Kosovo and Macedonia", "MK North"]),
  ...merge(-299, -232, "Reino do Epiro", ["Epirus"]),
  ...merge(-231, -200, "Epiro (Liga Epirota)", ["Epirus"]),
  ...merge(-299, -200, "Grécia (Liga Etólia, Atenas e outras cidades)", ["Greece", "Tinos"]),
  ...merge(-3100, -281, "Peloponeso (Esparta e outras cidades gregas)", ["Achaea"]),
  ...merge(-280, -200, "Liga Aqueia", ["Achaea"]),
  ...named(-3100, -200, "Constantinople", "Bizâncio (cidade grega)"),
  ...named(-299, -282, "Ottoman Empire", "Anatólia (Reino de Lisímaco, Bitínia, Capadócia e outros)"),
  ...named(-281, -200, "Ottoman Empire", "Anatólia (selêucidas, Pérgamo, Bitínia, Galácia e outros reinos)"),
  ...named(-3100, -282, "Trebizond", "Ponto (cidades gregas e povos locais)"),
  ...named(-281, -200, "Trebizond", "Reino do Ponto"), // Mitrídates I Ctistes, 281
  ...named(-3100, -200, "Crete", "Creta (cidades gregas)"),
  // África: Cartago; Numídia (massílios e masesílios até Massinissa, 202); Mauritânia (rei Baga c. 225)
  ...named(-3100, -203, "Algeria", "Numídia (massílios e masesílios)"),
  ...named(-202, -200, "Algeria", "Reino da Numídia"),
  ...named(-3100, -200, "Morocco", "Mauritânia (mauros)"),
  ...named(-299, -200, "Libya", "Cirenaica (cidades gregas) e Tripolitânia (Cartago)"),
  // Ptolomeus: Egito, Chipre (desde 294) e Celessíria (Fenícia e Palestina) até Pânio (200) (Syrian Wars)
  ...merge(-299, -295, "Reino Ptolemaico", ["Egypt", "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"]),
  ...named(-299, -295, "Cyprus", "Chipre (Demétrio Poliorcetes)"),
  ...merge(-294, -201, "Reino Ptolemaico", ["Egypt", "Cyprus", "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"]),
  ...merge(-200, -200, "Reino Ptolemaico", ["Egypt", "Cyprus"]),
  // selêucidas: Síria, Mesopotâmia e Irã; Báctria até Diodoto (c. 245); Pártia (Ársaces, c. 238)
  ...merge(-299, -261, "Império Selêucida", ["Egyptian Syria", "TR Cilicia", "TR Hatay", "IQ Baghdad", "IQ North", "West Persia", "Persia", "TR Diyarbakir", "TR Urfa"]),
  ...merge(-260, -201, "Império Selêucida", ["Egyptian Syria", "TR Cilicia", "TR Hatay", "IQ Baghdad", "IQ North", "West Persia", "Persia", "TR Urfa"]),
  ...merge(-200, -200, "Império Selêucida", ["Egyptian Syria", "TR Cilicia", "TR Hatay", "IQ Baghdad", "IQ North", "West Persia", "Persia", "TR Urfa",
    "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"]),
  ...named(-260, -200, "TR Diyarbakir", "Sofena (reino)"),
  ...merge(-299, -239, "Império Selêucida", ["Persia", "Ahal"]),
  ...merge(-238, -200, "Reino Parta", ["Ahal"]),
  ...merge(-299, -246, "Império Selêucida", ["Persia", "Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand", "Merv"]),
  ...merge(-245, -200, "Reino Greco-Bactriano", ["Balkh", "Bukhara", "Samarkand", "Kokand", "Khujand", "Merv"]),
  ...merge(-299, -200, "Armênia (orôntidas, sob os selêucidas)", ["Kars Oblast", "Erivan"]),
  ...merge(-299, -200, "Reinos georgianos (Cólquida e Ibéria)", ["Kartli-Kakheti", "Imereti", "Mingrelia", "Guria", "Abkhazia", "Adjara"]),
  ...named(-3100, -200, "Azerbaijani khanates", "Albânia caucasiana (reis locais)"),
  ...merge(-299, -200, "Estepe pôntica (citas e sármatas)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(-299, -200, "Dácia (getas e dácios) e sármatas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...named(-3100, -200, "Hungary", "Bacia dos Cárpatos (celtas, panônios e dácios)"),
  ...merge(-3100, -200, "Boêmia (boios)", ["Bohemia"]),
  ...merge(-3100, -200, "Morávia (celtas e outros povos)", ["CZ Moravia"]),
  ...merge(-3100, -200, "Britânia (reinos e tribos dos bretões)", ["United Kingdom of Great Britain and Ireland", "GB Wales"]),
  ...named(-3100, -200, "Scotland", "Caledônia (caledônios e outros povos)"),
  // Índia: Império Máuria (Chandragupta, Bindusara, Asoka; Kalinga em 261); depois de Asoka (232) o império encolhe
  ...(() => {
    const out = [];
    const K = ["India", "Oudh", "Bengal Subah", "Peshawar", "Punjab", "IN Punjab", "IN Uttarakhand", "PK Balochistan", "Kabul", "Sind",
      "IN Rajputana", "IN Malwa", "IN Gujarat", "IN Gondwana", "Maratha"];
    for (let y = -299; y <= -232; y++) out.push(...merge(y, y, "Império Máuria", y >= -261 ? [...K, "Orissa"] : K));
    return out;
  })(),
  ...named(-3100, -262, "Orissa", "Kalinga"),
  ...named(-231, -200, "India", "Norte da Índia (Império Máuria e reinos locais)"),
  ...named(-231, -200, "Kabul", "Cabul (reis locais)"),
  ...merge(-231, -200, "Gujarate e Malwa (reinos locais)", ["IN Malwa", "IN Gujarat"]),
  ...named(-231, -200, "Maratha", "Decão (reinos locais)"),
  ...named(-231, -200, "Orissa", "Kalinga (reis locais)"),
  ...named(-231, -200, "Sind", "Sind (reinos locais)"),
  ...named(-231, -200, "IN Rajputana", "Rajastão (reinos locais)"),
  ...named(-231, -200, "IN Gondwana", "Chhattisgarh (reinos locais)"),
  ...named(-231, -200, "Bengal Subah", "Bengala (reinos locais)"),
  // China: Qin (Sichuan desde 316, Ying/Hubei 278) conquista Han 230, Zhao 228, Wei 225, Chu 223, Yan 222, Qi 221; Lingnan 214;
  // queda em 207, guerra Chu–Han 206–202; Nanyue (Zhao Tuo) 204 (Qin's wars of unification, Chu–Han Contention)
  ...(() => {
    const out = [];
    const ALL = ["CN Guanzhong", "CN Shaanxi", "CN Sichuan", "CN Hubei", "CN Shanxi", "CN Henan", "Manchu Empire", "CN Liaodong",
      "CN Jiangnan", "CN Jiangxi", "CN Hunan", "CN Zhejiang"];
    const LN = ["CN Guangdong", "CN Guangxi", "Hong Kong", "Macau"];
    for (let y = -299; y <= -200; y++) {
      if (y <= -222) {
        const q = ["CN Guanzhong", "CN Shaanxi", "CN Sichuan"];
        if (y >= -278) q.push("CN Hubei");
        if (y >= -228) q.push("CN Shanxi");
        if (y >= -225) q.push("CN Henan");
        if (y >= -223) q.push("CN Jiangnan", "CN Jiangxi", "CN Hunan", "CN Zhejiang");
        if (y >= -222) q.push("Manchu Empire", "CN Liaodong");
        out.push(...merge(y, y, "Reino de Qin", q));
      } else if (y <= -207) out.push(...merge(y, y, "Dinastia Qin", y >= -214 ? [...ALL, ...LN] : ALL));
      else if (y <= -203) out.push(...merge(y, y, "China (guerra Chu–Han)", ALL));
      else out.push(...merge(y, y, "Dinastia Han Ocidental", ALL));
    }
    return out;
  })(),
  ...merge(-399, -279, "Reino de Chu", ["CN Hubei", "CN Jiangnan"]),
  ...named(-3100, -229, "CN Shanxi", "Reino de Zhao"),
  ...named(-299, -231, "CN Henan", "Reinos de Wei, Han, Zhao e Qi"),
  ...named(-230, -226, "CN Henan", "Reinos de Wei, Zhao e Qi"),
  ...merge(-299, -224, "Reino de Chu", ["CN Jiangnan", "CN Jiangxi", "CN Hunan", "CN Zhejiang"]),
  ...merge(-3100, -223, "Reino de Yan", ["Manchu Empire", "CN Liaodong"]),
  ...merge(-3100, -215, "Lingnan (povos baiyue)", ["CN Guangdong", "CN Guangxi", "Hong Kong", "Macau"]),
  ...merge(-206, -205, "Lingnan (Zhao Tuo, antigo comandante Qin)", ["CN Guangdong", "CN Guangxi", "Hong Kong", "Macau"]),
  ...merge(-204, -200, "Nanyue (dinastia Zhao)", ["CN Guangdong", "CN Guangxi", "Hong Kong", "Macau"]),
  ...named(-3100, -258, "French Indochina", "Norte do Vietnã (povos lạc việt)"),
  ...named(-257, -200, "French Indochina", "Âu Lạc"), // An Dương Vương, 257 a.C. (tradicional)
  ...named(-299, -200, "CN Fujian", "Minyue"),
  ...named(-299, -200, "Three Feudatories", "Reino de Dian e outros povos"), // Zhuang Qiao, c. 279
  ...named(-3100, -200, "Korea", "Gojoseon"),
  ...named(-3100, -200, "CN Manchuria", "Manchúria (donghus e outros povos)"),
  ...named(-3100, -200, "VN Quang Nam", "Centro do Vietnã (cultura Sa Huỳnh)"),
  ...named(-3100, -200, "Xinjiang", "Turquestão Oriental (cidades-estado do Tarim e sacas)"),
  // xiongnus: Modu Chanyu desde 209
  ...named(-299, -210, "Mongolia", "Xiongnus e outros povos nômades"),
  ...named(-209, -200, "Mongolia", "Império Xiongnu"),
  ...named(-299, -210, "CN Inner Mongolia", "Xiongnus, donghus e iuechis"),
  ...named(-209, -200, "CN Inner Mongolia", "Império Xiongnu (sul)"),
  ...named(-3100, -200, "Cambodia", "Camboja (povos locais)"),
  ...named(-3100, -200, "Ethiopia", "Etiópia (reinos pré-axumitas)"),
  ...named(-3100, -200, "North Yemen", "Reino de Sabá"),
  // ---------------- rodadas 399 a.C.–300 a.C. (anos −399 a −300)
  // Pérsia aquemênida (Egito independente 404–343, retomado por Artaxerxes III em 343); conquistas de Alexandre: Grânico (334), Isso (333),
  // Tiro e Egito (332), Gaugamela (331), Persépolis e morte de Dario III (330), Báctria e Sogdiana (329–327), Punjab (326), Sind e
  // Gedrósia (325); morte em 323; diádocos: Antígono (Ásia, 319–301), Ptolomeu (Egito; Celessíria 319–316 e desde 301, Chipre 313–306),
  // Seleuco (Babilônia 312, Irã 311, Báctria c. 305, norte da Síria 301), Lisímaco (Trácia); Ipso (301)
  // (Achaemenid Empire, Wars of Alexander the Great, Wars of the Diadochi, Seleucid Empire, Ptolemaic Kingdom)
  ...(() => {
    const out = [];
    const MAC = ["Ottoman Macedonia", "Kosovo and Macedonia", "MK North"];
    const ANA = ["Ottoman Empire", "Karaman", "Candar"];
    const SYR = ["Egyptian Syria", "TR Cilicia", "TR Hatay"];
    const COE = ["Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"];
    const MES = ["IQ Baghdad", "IQ North", "TR Urfa", "TR Diyarbakir"];
    const IRA = ["Persia", "Persian Caspian", "Ahal"];
    const BAC = ["Balkh", "Bukhara", "Samarkand", "Khujand", "Merv"];
    const ARA = ["Kabul", "PK Balochistan"];
    const IND = ["Peshawar", "Punjab", "IN Punjab"];
    const ARM = ["Kars Oblast", "Erivan"];
    for (let y = -399; y <= -300; y++) {
      if (y <= -324) {
        // Império Aquemênida e conquistas de Alexandre
        const al = [...MAC, ...(y >= -356 ? ["Western Thrace"] : []), ...(y >= -341 ? ["East Thrace"] : [])];
        const pe = [];
        const take = (from, ks) => (y >= from ? al : pe).push(...ks);
        take(-334, ANA); take(-333, SYR); take(-332, [...COE, "Cyprus"]);
        if (y >= -343) take(-332, ["Egypt"]);
        take(-331, MES); take(-330, [...IRA, "West Persia"]); if (y <= -331) pe.push(...ARM); take(-329, [...BAC, "Kabul"]); take(-325, ["PK Balochistan"]);
        if (y >= -326) al.push(...IND); if (y >= -325) al.push("Sind");
        if (pe.length) out.push(...merge(y, y, y >= -334 ? "Império Aquemênida (Dario III)" : "Império Aquemênida", pe));
        out.push(...merge(y, y, y >= -334 ? "Império de Alexandre, o Grande" : "Reino da Macedônia", al));
      } else {
        // diádocos (323–301) e reinos helenísticos
        const mac = [...MAC, "Western Thrace"];
        out.push(...merge(y, y, "Reino da Macedônia", mac));
        const eg = ["Egypt"];
        if ((y >= -319 && y <= -316) || y >= -301) eg.push(...COE);
        if (y >= -319 && y <= -316) eg.push(...SYR);
        if (y >= -313 && y <= -307) eg.push("Cyprus");
        out.push(...merge(y, y, y >= -305 ? "Reino Ptolemaico" : "Egito (Ptolomeu, sátrapa)", eg));
        if (y >= -319 && y <= -302) {
          const an = [...ANA];
          if (y >= -315) an.push(...SYR, ...COE);
          if (y >= -316 && y <= -313) an.push(...MES);
          if (y >= -316 && y <= -312) an.push(...IRA);
          out.push(...merge(y, y, y >= -306 ? "Reino de Antígono Monoftalmo" : "Domínio de Antígono Monoftalmo", an));
        }
        if (y >= -312) {
          const se = [...MES];
          if (y >= -311) se.push(...IRA);
          if (y >= -305) se.push(...BAC);
          if (y >= -301) se.push(...SYR);
          out.push(...merge(y, y, "Império Selêucida", se));
        }
      }
    }
    return out;
  })(),
  ...named(-399, -344, "Egypt", "Egito (faraós das dinastias XXIX e XXX)"),
  ...named(-323, -320, "Ottoman Empire", "Anatólia (sátrapas dos diádocos)"),
  ...merge(-323, -320, "Síria (sátrapa Laomedonte)", ["Egyptian Syria", "TR Cilicia", "TR Hatay", "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"]),
  ...merge(-323, -317, "Babilônia (sátrapas dos diádocos)", ["IQ Baghdad", "IQ North", "TR Urfa", "TR Diyarbakir"]),
  ...merge(-323, -317, "Irã (sátrapas dos diádocos)", ["Persia", "Persian Caspian", "Ahal"]),
  ...merge(-323, -306, "Báctria e Sogdiana (sátrapas greco-macedônios)", ["Balkh", "Bukhara", "Samarkand", "Khujand", "Merv"]),
  ...merge(-323, -304, "Paropamisadas e Aracósia (sátrapas greco-macedônios)", ["Kabul", "PK Balochistan"]),
  ...merge(-323, -317, "Satrapias indianas (Taxila, Poro e sátrapas macedônios)", ["Peshawar", "Punjab", "IN Punjab", "Sind"]),
  ...named(-323, -300, "West Persia", "Média Atropatene (Atropates)"),
  ...named(-330, -300, "Kars Oblast", "Armênia (orôntidas)"),
  ...named(-323, -314, "Cyprus", "Chipre (reinos locais)"),
  ...named(-306, -300, "Cyprus", "Chipre (Demétrio Poliorcetes)"),
  ...named(-301, -300, "Ottoman Empire", "Anatólia (Reino de Lisímaco, Bitínia, Capadócia e outros)"),
  // Trácia: reino odrísio até Filipe II (342–340); Lisímaco desde 323
  ...named(-399, -357, "Western Thrace", "Trácia ocidental (reino odrísio e cidades gregas)"),
  ...named(-399, -342, "East Thrace", "Reino Odrísio (Trácia)"),
  ...named(-323, -300, "East Thrace", "Reino de Lisímaco (Trácia)"),
  ...merge(-3100, -342, "Mésia e Trácia (reino odrísio, getas e tribálios)", ["Serbia", "Serbia 1878 gains", "Bulgaria", "Eastern Rumelia", "Northern Dobruja"]),
  ...merge(-341, -300, "Mésia e Trácia (getas, tribálios e outros povos trácios)", ["Serbia", "Serbia 1878 gains", "Bulgaria", "Eastern Rumelia", "Northern Dobruja"]),
  // Grécia: hegemonia espartana até Leuctra (371), tebana até Mantineia (362); Queroneia (338) e Liga de Corinto
  ...merge(-399, -372, "Grécia (cidades-estado; hegemonia de Esparta)", ["Greece", "Tinos"]),
  ...merge(-371, -363, "Grécia (cidades-estado; hegemonia de Tebas)", ["Greece", "Tinos"]),
  ...merge(-362, -339, "Grécia (Atenas, Tebas e outras cidades-estado)", ["Greece", "Tinos"]),
  ...merge(-338, -323, "Grécia (Liga de Corinto, sob a Macedônia)", ["Greece", "Tinos"]),
  ...merge(-322, -300, "Grécia (cidades-estado sob os diádocos)", ["Greece", "Tinos"]),
  ...merge(-3100, -300, "Epiro (reino dos molossos)", ["Epirus"]),
  ...named(-3100, -300, "Libya", "Cirenaica (cidades gregas) e Tripolitânia (Cartago)"),
  ...named(-322, -300, "Libya", "Cirenaica (ptolomaica) e Tripolitânia (Cartago)"),
  ...named(-3100, -300, "Umbria", "Úmbria (úmbrios)"),
  ...named(-3100, -300, "Marche and Umbria", "Piceno (picenos)"),
  // Roma (Lácio; Veios 396, guerra latina 340–338, guerras samnitas) e Cartago (com a Sardenha)
  ...merge(-3100, -300, "República Romana", ["Papal States"]),
  ...merge(-499, -300, "Cartago", ["Tunisia", "Italy"]),
  ...merge(-3100, -300, "Dácia (getas e dácios) e citas", ["Wallachia", "Romania", "Right-bank Ukraine"]),
  ...merge(-399, -300, "Estepe pôntica (citas) e Reino do Bósforo", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(-3100, -300, "Cólquida e Ibéria (povos georgianos)", ["Kartli-Kakheti", "Imereti", "Mingrelia", "Guria", "Abkhazia", "Adjara"]),
  ...merge(-3100, -300, "Estepe cazaque (sacas e outros povos)", ["Kazakh Middle", "Kazakh Junior", "Lower Syr", "Syr", "Tashkent", "RU Sibir"]),
  // Índia: Magadha (dinastia Shishunaga), Nanda (c. 345–322), Chandragupta Máuria (c. 322); Punjab máuria c. 317; Aracósia e Paropamisadas
  // cedidas por Seleuco (303)
  ...named(-3100, -346, "India", "Norte da Índia (Magadha e reinos locais)"),
  ...named(-345, -322, "India", "Norte da Índia (Império Nanda e reinos locais)"),
  ...(() => {
    const out = [];
    for (let y = -321; y <= -300; y++) {
      const k = ["India", "Oudh", "Bengal Subah", "IN Uttarakhand", "IN Malwa", "IN Gujarat", "IN Rajputana"];
      if (y >= -316) k.push("Peshawar", "Punjab", "IN Punjab", "Sind");
      if (y >= -303) k.push("Kabul", "PK Balochistan");
      out.push(...merge(y, y, "Império Máuria", k));
    }
    return out;
  })(),
  ...merge(-399, -327, "Gandara e Punjab (reinos locais)", ["Peshawar", "Punjab", "IN Punjab"]),
  ...named(-399, -326, "Sind", "Sind (reinos locais)"),
  ...merge(-3100, -322, "Gujarate e Malwa (reinos locais)", ["IN Malwa", "IN Gujarat"]),
  ...named(-3100, -322, "IN Rajputana", "Rajastão (reinos locais)"),
  ...named(-3100, -322, "Bengal Subah", "Bengala (reinos locais)"),
  ...named(-3100, -300, "IN Gondwana", "Chhattisgarh (reinos locais)"),
  ...named(-3100, -300, "Maratha", "Decão (reinos locais)"),
  // China (Reinos Combatentes): Qin conquista Shu e Ba em 316; Chu anexa Yue (c. 333); casa real Zhou em Luoyang
  ...merge(-762, -317, "Reino de Qin", ["CN Guanzhong", "CN Shaanxi"]),
  ...merge(-316, -300, "Reino de Qin", ["CN Guanzhong", "CN Shaanxi", "CN Sichuan"]),
  ...named(-3100, -317, "CN Sichuan", "Reinos de Shu e Ba"),
  ...merge(-399, -300, "Reino de Chu", ["CN Hubei", "CN Jiangnan", "CN Jiangxi", "CN Hunan"]),
  ...merge(-333, -300, "Reino de Chu", ["CN Hubei", "CN Zhejiang"]),
  ...named(-3100, -334, "CN Zhejiang", "Reino de Yue"),
  ...named(-399, -300, "CN Henan", "Reinos de Wei, Han, Zhao e Qi e domínio real Zhou"),
  ...named(-3100, -335, "CN Fujian", "Fujian (povos min yue)"),
  ...named(-334, -300, "CN Fujian", "Minyue"),
  ...named(-3100, -300, "Three Feudatories", "Yunnan (povos locais)"),
  ...named(-3100, -300, "Mongolia", "Povos nômades da Mongólia"),
  ...named(-3100, -300, "CN Inner Mongolia", "Donghus, iuechis e outros povos nômades"),
  // ---------------- rodadas 499 a.C.–400 a.C. (anos −499 a −400)
  // Pérsia aquemênida no auge (Dario I, Xerxes I, Artaxerxes I, Dario II): Trácia (Skudra) e Macedônia vassala até a derrota de Xerxes
  // (480–479); Egito persa até a revolta de Amirteu (404); satrapias de Gandara e Hindush no Indo (Achaemenid Empire,
  // Achaemenid conquest of the Indus Valley, Greco-Persian Wars)
  ...(() => {
    const out = [];
    const K = ["Ottoman Empire", "Karaman", "Candar", "Egyptian Syria", "TR Cilicia", "TR Hatay", "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem",
      "Cyprus", "IQ Baghdad", "IQ North", "TR Urfa", "TR Diyarbakir", "Persia", "Persian Caspian", "Ahal", "West Persia", "Kars Oblast", "Erivan",
      "Balkh", "Bukhara", "Samarkand", "Khujand", "Merv", "Khiva", "Kabul", "PK Balochistan", "Peshawar", "Sind"];
    for (let y = -499; y <= -400; y++) {
      const k = [...K];
      if (y <= -405) k.push("Egypt");
      if (y <= -479) k.push("East Thrace", "Western Thrace");
      out.push(...merge(y, y, "Império Aquemênida", k));
    }
    return out;
  })(),
  ...merge(-499, -480, "Reino da Macedônia (vassalo persa)", ["Ottoman Macedonia", "Kosovo and Macedonia", "MK North"]),
  ...merge(-479, -400, "Reino da Macedônia", ["Ottoman Macedonia", "Kosovo and Macedonia", "MK North"]),
  ...named(-478, -400, "East Thrace", "Reino Odrísio (Trácia)"),
  ...named(-478, -400, "Western Thrace", "Trácia ocidental (reino odrísio e cidades gregas)"),
  ...named(-404, -400, "Egypt", "Egito (Amirteu, dinastia XXVIII)"),
  ...merge(-3100, -400, "Punjab (reinos locais)", ["Punjab", "IN Punjab"]),
  // Grécia: Guerras Médicas (499–479), Liga de Delos (478), Guerra do Peloponeso (431–404), hegemonia espartana
  ...merge(-3100, -479, "Grécia (cidades-estado)", ["Greece", "Tinos"]),
  ...merge(-478, -432, "Grécia (Liga de Delos, de Atenas, e Liga do Peloponeso)", ["Greece", "Tinos"]),
  ...merge(-431, -405, "Grécia (Guerra do Peloponeso)", ["Greece", "Tinos"]),
  ...merge(-404, -400, "Grécia (cidades-estado; hegemonia de Esparta)", ["Greece", "Tinos"]),
  ...merge(-3100, -480, "Estepe pôntica (citas) e colônias gregas", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(-479, -400, "Estepe pôntica (citas) e Reino do Bósforo", ["RU Astrakhan", "RU Nogai", "Crimea"]), // arqueanáctidas, 480
  ...named(-3100, -400, "Hungary", "Bacia dos Cárpatos (panônios, trácios e citas)"),
  ...named(-3100, -400, "Romagna", "Romanha (etruscos e úmbrios)"),
  ...merge(-3100, -400, "Vale do Pó (etruscos, ínsubres e lígures)", ["Lombardy", "Novara", "Piedmont", "Duchy of Parma", "Duchy of Modena"]),
  ...named(-3100, -438, "Ceylon", "Ceilão (reinos cingaleses)"), // Anuradhapura, 437 a.C.
  // China: fim do período das Primaveras e Outonos (476); Yue destrói Wu (473); partilha de Jin entre Han, Zhao e Wei (453)
  ...merge(-3100, -400, "Reino de Chu", ["CN Hubei", "CN Jiangxi", "CN Hunan"]),
  ...named(-3100, -474, "CN Jiangnan", "Reino de Wu"),
  ...merge(-473, -400, "Reino de Yue", ["CN Zhejiang", "CN Jiangnan"]),
  ...named(-3100, -454, "CN Shanxi", "Estado de Jin"),
  ...named(-453, -400, "CN Shanxi", "Reinos de Zhao, Han e Wei (partilha de Jin)"),
  ...named(-770, -454, "CN Henan", "Planície Central (Jin, Qi, Song, Zheng, Lu e casa real Zhou)"),
  ...named(-453, -400, "CN Henan", "Reinos de Wei, Han, Zhao e Qi e domínio real Zhou"),
  // ---------------- rodadas 599 a.C.–500 a.C. (anos −599 a −500)
  // Média (Ciaxares, Astíages; Urartu c. 590), Lídia (até 547/546), Babilônia neobabilônica (até 539), Egito saíta (até 525); Ciro II
  // derruba a Média (550), toma a Lídia (546), a Ásia central (c. 540) e a Babilônia (539); Cambises toma o Egito (525); Dario I
  // (Behistun, 522: Gandara, Aracósia, Corásmia), Hindush (c. 515), Trácia e Macedônia vassala (512) (Median Empire, Neo-Babylonian
  // Empire, Lydia, Twenty-sixth Dynasty of Egypt, Achaemenid Empire)
  ...(() => {
    const out = [];
    const MED = ["Persia", "Persian Caspian", "Ahal", "West Persia"];
    const URA = ["Kars Oblast", "Erivan"];
    const ANA = ["Ottoman Empire", "Karaman", "Candar"];
    const BAB = ["IQ Baghdad", "IQ North", "TR Urfa", "TR Diyarbakir", "Egyptian Syria", "TR Cilicia", "TR Hatay", "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"];
    const BAC = ["Balkh", "Bukhara", "Samarkand", "Khujand", "Merv"];
    for (let y = -599; y <= -500; y++) {
      if (y <= -551) {
        out.push(...merge(y, y, "Império Medo", y >= -590 ? [...MED, ...URA] : MED));
        continue;
      }
      const k = [...MED, ...URA];
      if (y >= -546) k.push(...ANA);
      if (y >= -539) k.push(...BAC, ...BAB);
      if (y >= -525) k.push("Egypt", "Cyprus");
      if (y >= -522) k.push("Kabul", "PK Balochistan", "Peshawar", "Khiva");
      if (y >= -515) k.push("Sind");
      if (y >= -512) k.push("East Thrace", "Western Thrace");
      out.push(...merge(y, y, "Império Aquemênida", k));
    }
    return out;
  })(),
  ...merge(-860, -591, "Urartu", ["Kars Oblast", "Erivan"]),
  ...merge(-599, -547, "Anatólia (Reino da Lídia, Frígia e outros povos)", ["Ottoman Empire", "Karaman", "Candar"]),
  ...merge(-599, -540, "Império Neobabilônico", ["IQ Baghdad", "IQ North", "TR Urfa", "TR Diyarbakir", "Egyptian Syria", "TR Cilicia", "TR Hatay",
    "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"]),
  ...named(-599, -526, "Egypt", "Egito (dinastia saíta)"),
  ...named(-3100, -526, "Cyprus", "Chipre (reinos locais)"),
  ...merge(-3100, -540, "Báctria e Sogdiana (povos iranianos)", ["Balkh", "Bukhara", "Samarkand", "Khujand", "Merv"]),
  ...merge(-3100, -523, "Aracósia e Paropamisadas (povos iranianos)", ["Kabul", "PK Balochistan"]),
  ...named(-3100, -523, "Peshawar", "Gandara (mahajanapada)"),
  ...named(-3100, -516, "Sind", "Sind (reinos locais)"),
  ...named(-3100, -513, "East Thrace", "Trácia (povos trácios e cidades gregas)"),
  ...named(-3100, -513, "Western Thrace", "Trácia ocidental (povos trácios e cidades gregas)"),
  ...merge(-3100, -513, "Reino da Macedônia", ["Ottoman Macedonia", "Kosovo and Macedonia", "MK North"]),
  ...merge(-512, -500, "Reino da Macedônia (vassalo persa)", ["Ottoman Macedonia", "Kosovo and Macedonia", "MK North"]),
  ...merge(-3100, -500, "Mésia e Trácia (getas, tribálios e outros povos trácios)", ["Serbia", "Serbia 1878 gains", "Bulgaria", "Eastern Rumelia", "Northern Dobruja"]),
  // Roma: reis até 509 (Tarquínio, o Soberbo); Cartago toma a Sardenha (tratado com Roma, 509)
  ...merge(-3100, -510, "Reino de Roma", ["Papal States"]),
  ...merge(-509, -500, "República Romana", ["Papal States"]),
  ...merge(-814, -510, "Cartago", ["Tunisia"]),
  ...named(-3100, -510, "Italy", "Sardenha (nurágicos e cidades fenícias)"),
  ...merge(-509, -500, "Cartago", ["Tunisia", "Italy"]),
  ...merge(-3100, -500, "Sul da Hispânia (Tartessos e cidades fenícias)", ["ES Andalusia", "ES Malaga", "ES Granada", "ES Almeria"]),
  ...merge(-3100, -500, "Grécia (cidades-estado)", ["Greece", "Tinos"]),
  // Japão: Wa só aparece nas fontes chinesas no séc. I a.C./I d.C. (Wa (Japan), Yayoi period)
  ...named(-3100, -1, "Imperial Japan", "Japão (culturas Jōmon e Yayoi)"),
  // ---------------- rodadas 699 a.C.–600 a.C. (anos −699 a −600)
  // Assíria neoassíria (Senaqueribe, Esarhaddon, Assurbanípal): Egito tomado em 671 e perdido para Psamético I (c. 656); Babilônia
  // independente com Nabopolassar (626); Nínive cai em 612, Harã em 610; Necho II domina a Síria e a Palestina até Carquemis (605)
  // (Neo-Assyrian Empire, Fall of Assyria, Twenty-fifth and Twenty-sixth Dynasties of Egypt, Median kingdom, Lydia)
  ...(() => {
    const out = [];
    const SYR = ["Egyptian Syria", "TR Cilicia", "TR Hatay", "Lebanon", "PS Palestine", "IL Coast", "IL Jerusalem"];
    const MES = ["IQ Baghdad", "IQ North", "TR Urfa", "TR Diyarbakir"];
    for (let y = -699; y <= -600; y++) {
      if (y <= -627) out.push(...merge(y, y, "Império Neoassírio", y >= -671 && y <= -664 ? [...MES, ...SYR, "Egypt"] : [...MES, ...SYR]));
      else if (y <= -613) out.push(...merge(y, y, "Império Neoassírio (guerra com a Babilônia de Nabopolassar)", [...MES, ...SYR]));
      else if (y <= -610) {
        out.push(...merge(y, y, "Império Neobabilônico", ["IQ Baghdad", "IQ North", "TR Diyarbakir"]));
        out.push(...merge(y, y, "Império Neoassírio (Assur-ubalite II em Harã)", ["TR Urfa", ...SYR]));
      } else if (y <= -605) {
        out.push(...merge(y, y, "Império Neobabilônico", MES));
        out.push(...merge(y, y, "Egito (dinastia saíta; Necho II)", ["Egypt", ...SYR]));
      } else out.push(...merge(y, y, "Império Neobabilônico", [...MES, ...SYR]));
    }
    return out;
  })(),
  ...named(-3100, -672, "Egypt", "Egito (dinastia XXV, núbia)"),
  ...named(-663, -657, "Egypt", "Egito (dinastia saíta, vassala da Assíria)"),
  ...named(-656, -611, "Egypt", "Egito (dinastia saíta)"),
  ...named(-604, -600, "Egypt", "Egito (dinastia saíta)"),
  ...named(-610, -610, "Egypt", "Egito (dinastia saíta; Necho II)"), // Psamético I morre em 610; Necho II 610–595 (Necho II) (issue #37)
  // Média: medos unidos por Ciaxares (625); antes medos, persas e outros povos iranianos (domínio cita segundo Heródoto)
  ...merge(-3100, -626, "Medos, persas e outros povos iranianos", ["Persia", "Persian Caspian", "Ahal", "West Persia"]),
  ...merge(-625, -600, "Império Medo", ["Persia", "Persian Caspian", "Ahal", "West Persia"]),
  ...merge(-3100, -600, "Anatólia (Lídia, Frígia, cimérios e outros povos)", ["Ottoman Empire", "Karaman", "Candar"]),
  ...named(-699, -668, "Constantinople", "Bósforo (trácios e Calcedônia)"), // Bizâncio fundada c. 667
  ...named(-3100, -632, "Libya", "Líbia (tribos líbias)"), // Cirene fundada c. 631
  ...merge(-3100, -601, "Gália do Sul (gauleses e lígures)", ["FR Provence", "Grasse", "FR Comtat", "FR Septimania", "Roussillon", "Savoy and Nice", "Nice", "Geneva"]), // Massália, c. 600
  ...merge(-699, -651, "Estepe pôntica (citas e cimérios)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  ...merge(-650, -600, "Estepe pôntica (citas) e colônias gregas", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  // ---------------- rodadas 799 a.C.–700 a.C. (anos −799 a −700)
  // Assíria: fraqueza até Tiglate-Pileser III (745); Arpad (740), Damasco e Galileia (732), Samaria e o fim do Reino de Israel (722),
  // Hamate (720); Judá vassalo; Fenícia tributária (Tiglath-Pileser III, Sargon II, Kingdom of Israel (Samaria), Aram-Damascus)
  ...merge(-911, -700, "Império Neoassírio", ["IQ North", "TR Diyarbakir"]),
  ...merge(-856, -700, "Império Neoassírio", ["IQ North", "TR Urfa"]), // Bit-Adini anexado em 856
  ...merge(-729, -700, "Império Neoassírio", ["IQ North", "IQ Baghdad"]), // Babilônia sob Tiglate-Pileser III (729)
  ...named(-3100, -730, "IQ Baghdad", "Babilônia"),
  ...merge(-732, -700, "Império Neoassírio", ["IQ North", "Egyptian Syria", "TR Cilicia", "TR Hatay", "IL Coast"]),
  ...merge(-1180, -733, "Síria (reinos arameus: Damasco, Hamate, Arpad)", ["Egyptian Syria", "TR Cilicia", "TR Hatay"]),
  ...named(-3100, -733, "IL Coast", "Reino de Israel e cidades filisteias"),
  ...named(-930, -723, "PS Palestine", "Reinos de Israel e Judá"),
  ...named(-722, -700, "PS Palestine", "Samaria (província assíria) e Reino de Judá"),
  ...named(-930, -700, "IL Jerusalem", "Reino de Judá"),
  ...named(-3100, -700, "Lebanon", "Fenícia (cidades-estado)"),
  ...named(-3100, -721, "Egypt", "Egito (Terceiro Período Intermediário)"),
  ...named(-720, -700, "Egypt", "Egito (dinastia XXV, núbia)"),
  ...merge(-3100, -700, "Anatólia (Frígia, reinos neo-hititas e outros povos)", ["Ottoman Empire", "Karaman", "Candar"]),
  ...named(-3100, -686, "Constantinople", "Bósforo (trácios)"), // Calcedônia c. 685
  // Itália: Roma fundada em 753 (tradicional); colônias gregas na Sicília (Siracusa, 733) e no sul
  ...merge(-3100, -754, "Lácio (latinos)", ["Papal States"]),
  ...merge(-753, -700, "Reino de Roma", ["Papal States"]),
  ...named(-3100, -700, "Sicily", "Sicília (sículos, fenícios e colônias gregas)"),
  ...named(-3100, -700, "Two Sicilies", "Sul da Itália (povos itálicos e colônias gregas)"),
  ...merge(-3100, -700, "Macedônia (povos macedônios)", ["Ottoman Macedonia", "Kosovo and Macedonia", "MK North"]),
  ...merge(-3100, -700, "Estepe pôntica (cimérios)", ["RU Astrakhan", "RU Nogai", "Crimea"]),
  // China: Zhou Ocidental até 771 (rei You, saque dos quanrong); Zhou Oriental em Luoyang (770); Qin no vale do Wei (c. 762)
  ...merge(-1046, -771, "Dinastia Zhou Ocidental", ["CN Guanzhong", "CN Henan"]),
  ...named(-770, -763, "CN Guanzhong", "Vale do Wei (quanrong e Qin)"),
  ...named(-3100, -763, "CN Shaanxi", "Qin (marca ocidental dos Zhou)"),
  ...named(-3100, -700, "India", "Norte da Índia (reinos védicos)"),
  ...named(-3100, -700, "Peshawar", "Gandara (reinos védicos)"),
  // ---------------- rodadas 899 a.C.–800 a.C. (anos −899 a −800)
  // Assíria (Assurnasirpal II, Salmanasar III; Bit-Adini/Harã 856; Qarqar 853), Urartu (c. 860), Cartago (814, tradicional),
  // Grécia na Idade das Trevas (Neo-Assyrian Empire, Urartu, Carthage, Greek Dark Ages)
  ...merge(-3100, -861, "Nairi (povos hurritas e urartianos)", ["Kars Oblast", "Erivan"]),
  ...merge(-860, -800, "Urartu", ["Kars Oblast", "Erivan"]),
  ...named(-3100, -815, "Tunisia", "Tunísia (líbios e Útica fenícia)"),
  ...merge(-814, -800, "Cartago", ["Tunisia"]),
  ...merge(-3100, -800, "Grécia (Idade das Trevas; comunidades gregas)", ["Greece", "Tinos"]),
  // ---------------- rodadas 999 a.C.–900 a.C. (anos −999 a −900)
  // Assíria média até 912 (Assur-dan II, Adad-nirari II inicia o Império Neoassírio em 911); arameus no Eufrates;
  // monarquia unida de Israel (tradicional, até c. 930) (Middle Assyrian Empire, Neo-Assyrian Empire, Kingdom of Israel (united monarchy))
  ...merge(-3100, -912, "Assíria (Império Médio Assírio)", ["IQ North"]),
  ...named(-3100, -912, "TR Diyarbakir", "Arameus e hurritas (Bit-Zamani e Nairi)"),
  ...named(-3100, -857, "TR Urfa", "Arameus (Bit-Adini)"),
  ...merge(-3100, -931, "Reino de Israel (monarquia unida, tradicional)", ["PS Palestine", "IL Jerusalem"]),
  // ---------------- nomes genéricos antes das culturas/reinos citados nos nomes dos séculos seguintes (anacronismos achados em 999–900 a.C.)
  ...named(-3100, -409, "_null_159", "Rodes (cidades dóricas)"),
  ...named(-408, -165, "_null_159", "Rodes (cidade-estado)"), // aliança formal com Roma em 164
  ...named(-3100, -544, "Ceylon", "Ceilão (povos locais)"),
  ...named(-3100, -401, "Bohemia", "Boêmia (povos locais)"),
  ...named(-3100, -501, "Denmark", "Dinamarca (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "Duchy of Schleswig", "Schleswig (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "Duchy of Holstein", "Holstein (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "Mecklenburg-Schwerin", "Mecklemburgo (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "Free City of Lübeck", "Wagria (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "SwPom", "Pomerânia (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "Sweden–Norway", "Suécia (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "Norway", "Noruega (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "SE Gotland", "Gotlândia (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "SE Jamtland", "Jämtland (Idade do Bronze nórdica)"),
  ...named(-3100, -501, "Netherlands", "Frísia (povos locais)"),
  ...named(-3100, -501, "Kingdom of Hanover", "Baixa Saxônia (povos locais)"),
  ...named(-3100, -501, "Grand Duchy of Hesse", "Hesse (povos locais)"),
  ...named(-3100, -501, "Kingdom of Saxony", "Turíngia (povos locais)"),
  ...named(-3100, -501, "Kingdom of Württemberg", "Sudoeste da Germânia (povos locais)"),
  ...named(-3100, -501, "NRW", "Baixo Reno e Vestfália (povos locais)"),
  ...named(-3100, -501, "West Volhynia", "Volínia e Galícia oriental (povos locais)"),
  ...named(-3100, -501, "Congress Poland", "Polônia (cultura lusaciana)"),
  ...named(-3100, -501, "Silesia", "Silésia (cultura lusaciana)"),
  ...named(-3100, -501, "Kraków", "Pequena Polônia (cultura lusaciana)"),
  ...named(-3100, -501, "Royal Prussia", "Pomerélia (cultura lusaciana)"),
  ...named(-3100, -501, "Ireland", "Irlanda (Idade do Bronze)"),
  ...named(-3100, -801, "United Kingdom of Great Britain and Ireland", "Britânia (povos da Idade do Bronze)"),
  ...named(-3100, -801, "Scotland", "Caledônia (povos da Idade do Bronze)"),
  ...named(-3100, -270, "Maldives", "Maldivas (povoamento incerto)"),
  ...named(-3100, -301, "Mysore", "Sul da Índia (povos locais)"),
  ...named(-3100, -128, "Tibet", "Tibete (povos locais)"),
  ...named(-3100, -301, "Madagascar", "Madagascar (povoamento incerto)"),
  ...named(-3100, -1, "Comoros", "Comores (desabitadas)"),
  ...named(-3100, -201, "Upper Burma", "Alta Birmânia (povos locais)"),
  ...named(-3100, -301, "Pegu", "Baixa Birmânia (povos mons)"),
  ...named(-3100, -1, "ID Java", "Java (povos locais)"),
  ...named(-3100, -1, "ID Sumatra", "Sumatra (povos locais)"),
  ...named(-3100, -1, "Aceh", "Norte de Sumatra (povos locais)"),
  ...named(-3100, -1, "ID Sulawesi", "Celebes (povos locais)"),
  ...named(-3100, -1, "ID Borneo", "Bornéu (povos locais)"),
  ...named(-3100, -1, "Malaya", "Península Malaia (povos locais)"),
  ...named(-3100, -1, "Portuguese Timor", "Timor (povos locais)"),
  ...named(-3100, -1, "ID Lesser Sundas", "Pequenas Ilhas da Sonda (povos locais)"),
  ...named(-3100, -1, "Siamese Malay States", "Kedah, Kelantan e Terengganu (povos locais)"),
  ...named(-3100, -1, "RU Bashkiria", "Bashkíria (povos locais)"),
  ...named(-3100, -1, "RU Altai", "Altai (povos locais)"),
  ...named(-3100, -1, "RU Transbaikal", "Transbaikália (povos locais)"),
  // ---------------- rodada 1100 a.C.–1001 a.C. (paradas de 10 em 10 anos; cada uma mostra a situação no seu 1º ano)
  // Egito: Novo Império até 1069 (Ramessés XI); Terceiro Período Intermediário (dinastia XXI em Tânis) (New Kingdom of Egypt)
  ...named(-3100, -1070, "Egypt", "Egito (Novo Império)"),
  // Núbia: vice-reino egípcio de Kush até o fim do Novo Império; depois chefias locais até o reino de Napata (Alara, c. 785) (Kingdom of Kush)
  // (Kush: ver EARLY_RENAME "Reino da Macúria")
  // Levante: período dos Juízes; monarquia unida de Israel desde Saul (c. 1047, tradicional) (Kingdom of Israel (united monarchy))
  ...named(-3100, -1048, "PS Palestine", "Canaã (tribos israelitas)"),
  ...named(-3100, -1048, "IL Coast", "Cidades filisteias e tribos israelitas"),
  // China: Zhou derrota os Shang em Muye (1046) (Shang dynasty, Zhou dynasty); Jin (c. 1033), Chu (Xiong Yi, c. 1030), Yan (1045) e Qin (c. 900)
  ...named(-3100, -1047, "CN Henan", "Dinastia Shang"),
  ...named(-3100, -1047, "CN Guanzhong", "Zhou (vassalo dos Shang)"),
  ...named(-3100, -1046, "CN Liaodong", "Hebei e Liaodong (povos locais)"),
  ...named(-3100, -1034, "CN Shanxi", "Shanxi (povos locais)"),
  ...named(-3100, -1031, "CN Hubei", "Médio Yangtzé (povos locais)"),
  ...named(-3100, -901, "CN Shaanxi", "Shaanxi (rongs e outros povos)"),
  // Japão: Yayoi só a partir de c. 1000 a.C. (Yayoi period)
  ...named(-3100, -1001, "Imperial Japan", "Japão (cultura Jōmon)"),
  // Irã: medos e persas só aparecem em textos assírios do séc. IX (Shalmaneser III, 835); Elam neoelamita (Elam)
  ...named(-3100, -836, "Persia", "Planalto iraniano (Elam e povos iranianos)"),
  // nomes que desciam até aqui com povos, reinos ou cidades de séculos depois (anacronismos achados na rodada 1100–1001 a.C.)
  ...named(-3100, -601, "Arakan", "Arracão (povos locais)"),
  ...named(-3100, -601, "Assam", "Assam (povos locais)"),
  ...named(-3100, -601, "Bengal Subah", "Bengala (povos locais)"),
  ...named(-3100, -601, "IN Gondwana", "Chhattisgarh (povos locais)"),
  ...named(-3100, -601, "Hyderabad", "Decão (povos locais)"),
  ...named(-3100, -601, "IN Malwa", "Gujarate e Malwa (povos locais)"),
  ...named(-3100, -601, "Goa", "Goa (povos locais)"),
  ...named(-3100, -601, "Bhutan", "Butão (povos locais)"),
  ...named(-3100, -601, "IN Rajputana", "Rajastão (povos locais)"),
  ...named(-3100, -601, "Khiva", "Corásmia (povos locais)"),
  ...named(-3100, -331, "Azerbaijani khanates", "Albânia caucasiana (povos locais)"),
  ...named(-3100, -701, "Habsburg Serbia", "Bacia dos Cárpatos (cultura dos Campos de Urnas)"),
  ...named(-3100, -701, "Romania", "Dácia (povos trácios)"),
  ...named(-3100, -801, "Luxembourg", "Gália (cultura dos Campos de Urnas)"),
  ...named(-3100, -801, "Savoy and Nice", "Gália do Sul (lígures e outros povos)"),
  ...named(-3100, -801, "Austria Hungary", "Alpes orientais (cultura dos Campos de Urnas)"),
  ...named(-3100, -401, "Bosnia-Herzegovina", "Ilírico interior (povos ilírios)"),
  ...named(-3100, -401, "Montenegro", "Ilíria (povos ilírios)"),
  ...named(-3100, -601, "Spain", "Hispânia interior (povos locais)"),
  ...named(-3100, -601, "ES Galicia", "Galécia (povos locais)"),
  ...named(-3100, -601, "Valencia", "Valência (povos locais)"),
  ...named(-3100, -601, "Catalonia", "Catalunha (povos locais)"),
  ...named(-3100, -601, "ES Murcia", "Múrcia (povos locais)"),
  ...named(-3100, -301, "Algeria", "Numídia (povos líbios)"),
  ...named(-3100, -701, "East Thrace", "Trácia (povos trácios)"),
  ...named(-3100, -701, "Western Thrace", "Trácia ocidental (povos trácios)"),
  ...named(-3100, -701, "Trebizond", "Ponto (povos locais)"),
  ...named(-3100, -735, "Ionian Islands", "Ilhas Jônicas (povos gregos)"),
  ...named(-3100, -501, "Epirus", "Epiro (povos epirotas)"),
  ...named(-3100, -751, "Malta", "Sicília (sicanos, sículos e élimos)"),
  ...named(-3100, -776, "Two Sicilies", "Sul da Itália (povos itálicos)"),
  ...named(-3100, -601, "Lombardy", "Vale do Pó (povos locais)"),
  ...named(-3100, -801, "Romagna", "Romanha (povos itálicos)"),
  ...named(-3100, -901, "Tuscany", "Etrúria (cultura protovilanoviana)"),
  ...named(-3100, -751, "Nicaragua", "América Central (povos indígenas)"),
  ...named(-3100, -751, "Yucatan", "Iucatã (povos maias)"),
  ...named(-3100, -981, "Ethiopia", "Etiópia (povos locais)"),
  ...named(-3100, -801, "Italy", "Sardenha (cultura nurágica)"),
  // ---------------- rodada 1200 a.C.–1101 a.C. (paradas de 10 em 10 anos)
  // Colapso da Idade do Bronze: Hatusa destruída c. 1180 e fim do Império Hitita (Hittite Empire; Late Bronze Age collapse);
  // Ugarit destruída c. 1185; frígios na Anatólia; reinos neo-hititas (Carquemis) e arameus na Síria (Syro-Hittite states)
  ...merge(-1344, -1181, "Império Hitita", ["Ottoman Empire", "Karaman", "Candar", "TR Cilicia", "TR Hatay"]),
  ...named(-1344, -1181, "Egyptian Syria", "Síria (Ugarit, Amurru e outros vassalos hititas; Damasco egípcio)"),
  ...merge(-1180, -1101, "Síria (reinos neo-hititas e arameus)", ["Egyptian Syria", "TR Cilicia", "TR Hatay"]),
  // Assíria média: Hanigalbat (alta Mesopotâmia) assíria desde Salmanasar I; Babilônia cassita até a conquista elamita de 1155,
  // depois a 2ª dinastia de Isin (Middle Assyrian Empire; Kassites; Second Dynasty of Isin)
  ...merge(-1263, -1101, "Assíria (Império Médio Assírio)", ["IQ North", "TR Urfa", "TR Diyarbakir"]),
  ...named(-1595, -1156, "IQ Baghdad", "Babilônia (dinastia cassita)"),
  // Levante: Canaã sob o Egito até Ramessés VI (c. 1150); filisteus no litoral c. 1175 (Egyptian Canaan; Philistines)
  ...named(-1457, -1151, "PS Palestine", "Canaã (domínio egípcio)"),
  ...named(-1457, -1176, "IL Coast", "Canaã costeira (domínio egípcio)"),
  ...named(-1175, -1101, "IL Coast", "Cidades filisteias e tribos de Canaã"),
  // Grécia: palácios micênicos destruídos c. 1200–1190; período pós-palacial (Mycenaean Greece; Greek Dark Ages);
  // Esparta dórica só c. 950
  ...merge(-3100, -1191, "Grécia micênica (reinos micênicos)", ["Greece", "Tinos"]),
  ...merge(-1190, -1101, "Grécia (período pós-palacial micênico)", ["Greece", "Tinos"]),
  ...named(-3100, -1191, "Morea", "Peloponeso (reinos micênicos: Micenas, Pilos e outros)"),
  ...named(-1190, -951, "Morea", "Peloponeso (comunidades gregas)"),
  ...named(-1450, -1101, "Crete", "Creta (micênicos e minoicos)"),
  // ---------------- rodada 1300 a.C.–1201 a.C. (paradas de 10 em 10 anos)
  // Hanigalbat (resto do Mitanni na alta Mesopotâmia): vassalo de Adad-nirari I, anexado por Salmanasar I (c. 1263) (Mitanni; Shalmaneser I)
  ...merge(-1300, -1264, "Hanigalbat (Mitanni, vassalo da Assíria)", ["TR Urfa", "TR Diyarbakir"]),
  ...merge(-1363, -1264, "Assíria (Império Médio Assírio)", ["IQ North"]),
  // Babilônia: Tukulti-Ninurta I toma a Babilônia c. 1225 e a governa até c. 1217 (Tukulti-Ninurta I)
  ...named(-1225, -1217, "IQ Baghdad", "Babilônia (sob a Assíria de Tukulti-Ninurta I)"),
  // Egito: dinastia XIX (Seti I, Ramessés II, Merneptá); Kadesh (1274) e tratado com os hititas (1259) (Nineteenth Dynasty of Egypt)
  ...named(-1292, -1201, "Egypt", "Egito (Novo Império, dinastia XIX)"),
  // ---------------- rodada 1400 a.C.–1301 a.C. (paradas de 10 em 10 anos)
  // Mitanni até a campanha de Suppiluliuma I (c. 1345), depois Hanigalbat vassalo dos hititas; Assíria vassala do Mitanni até
  // Assur-uballit I (1363) (Mitanni; Middle Assyrian Empire); Síria do Norte (Alalakh/Mukish) com o Mitanni até c. 1345
  ...merge(-1550, -1345, "Reino de Mitanni", ["TR Urfa", "TR Diyarbakir", "TR Hatay"]),
  ...merge(-1344, -1301, "Hanigalbat (Mitanni, vassalo dos hititas)", ["TR Urfa", "TR Diyarbakir"]),
  ...named(-1450, -1364, "IQ North", "Assíria (vassala do Mitanni)"),
  // Hatti antes das conquistas de Suppiluliuma I na Síria (Hittite Empire); Kizzuwatna (Cilícia) hitita desde Tudhaliya I
  ...merge(-1400, -1345, "Império Hitita", ["Ottoman Empire", "Karaman", "Candar", "TR Cilicia"]),
  ...named(-3100, -1345, "Egyptian Syria", "Síria (Ugarit, Qatna, Amurru e outros vassalos do Egito e do Mitanni)"),
  // Egito: dinastia XVIII (Amenófis III, Aquenáton em Amarna, Tutancâmon, Ay, Horemheb) (Eighteenth Dynasty of Egypt)
  ...named(-1550, -1293, "Egypt", "Egito (Novo Império, dinastia XVIII)"),
  // ---------------- rodada 1500 a.C.–1401 a.C. (paradas de 10 em 10 anos)
  // Hatti no Médio Reino (fraco) e Kizzuwatna (Cilícia) independente, aliado do Mitanni, até Tudhaliya I (c. 1400) (Kizzuwatna; Hittites)
  ...merge(-3100, -1401, "Reino Hitita", ["Ottoman Empire", "Karaman", "Candar"]),
  ...named(-1550, -1401, "TR Cilicia", "Kizzuwatna"),
  // Síria do Norte com o Mitanni; Canaã de cidades-estado até a vitória de Tutmés III em Megido (1457) (Battle of Megiddo)
  ...named(-3100, -1458, "Egyptian Syria", "Síria (reinos amoritas e hurritas, vassalos do Mitanni)"),
  ...named(-3100, -1458, "PS Palestine", "Canaã (cidades-estado cananeias)"),
  ...named(-3100, -1458, "IL Coast", "Canaã costeira (cidades-estado cananeias)"),
  // Creta minoica até a tomada micênica de Cnossos (c. 1450) (Minoan civilization)
  ...named(-3100, -1451, "Crete", "Creta (civilização minoica)"),
  // Índia: período védico antigo (Rigveda, c. 1500–1100): tribos indo-arianas no Punjab; reinos (janapadas) só no védico tardio (Vedic period)
  ...named(-3100, -1101, "India", "Norte da Índia (povos locais e tribos indo-arianas)"),
  ...named(-3100, -1101, "Peshawar", "Gandara (tribos indo-arianas)"),
  ...merge(-3100, -1101, "Punjab (tribos védicas)", ["Punjab", "IN Punjab"]),
  // ---------------- rodada 1600 a.C.–1501 a.C. (paradas de 10 em 10 anos)
  // Egito: Segundo Período Intermediário até Amósis I expulsar os hicsos (c. 1550) (Second Intermediate Period of Egypt)
  ...named(-3100, -1551, "Egypt", "Egito (Segundo Período Intermediário: hicsos em Avaris, dinastia XVII em Tebas)"),
  // Hatti do Antigo Reino: Mursili I saqueia Alepo e a Babilônia (c. 1595); Kizzuwatna e Mitanni só c. 1550 (Old Hittite Kingdom)
  ...merge(-3100, -1551, "Reino Hitita", ["Ottoman Empire", "Karaman", "Candar", "TR Cilicia"]),
  ...merge(-3100, -1551, "Reinos hurritas", ["TR Urfa", "TR Diyarbakir"]),
  ...named(-3100, -1551, "TR Hatay", "Alalakh (Mukish)"),
  ...named(-3100, -1551, "Egyptian Syria", "Síria (Qatna e outros reinos amoritas)"),
  ...named(-3100, -1451, "IQ North", "Assíria (cidade-Estado de Assur)"),
  // Babilônia: fim da dinastia amorita (Samsu-ditana) com o saque hitita de c. 1595; depois os cassitas (First Babylonian dynasty)
  ...named(-3100, -1596, "IQ Baghdad", "Babilônia (dinastia amorita)"),
  // Índia: civilização do Indo em fase tardia (c. 1900–1300) (Indus Valley Civilisation)
  ...named(-3100, -1501, "India", "Norte da Índia (cultura harappiana tardia e povos locais)"),
  ...merge(-3100, -1501, "Punjab (cultura harappiana tardia)", ["Punjab", "IN Punjab"]),
  ...named(-3100, -1301, "Sind", "Sind (cultura harappiana tardia)"),
  ...named(-1300, -601, "Sind", "Sind (povos locais)"),
  // ---------------- rodada 1700 a.C.–1601 a.C. (paradas de 10 em 10 anos)
  // Egito: dinastias XIII e XIV até os hicsos tomarem o norte (c. 1650) (Thirteenth Dynasty; Fifteenth Dynasty of Egypt)
  ...named(-3100, -1651, "Egypt", "Egito (Segundo Período Intermediário: dinastias XIII e XIV)"),
  // Anatólia: Hattusili I funda o Antigo Reino Hitita (c. 1650); antes, cidades-estado (Kanesh, Kussara) (Hittites)
  ...merge(-3100, -1651, "Anatólia (cidades-estado hatianas e hititas)", ["Ottoman Empire", "Karaman", "Candar", "TR Cilicia"]),
  // Síria: Yamhad (Alepo) até a conquista hitita (c. 1600) (Yamhad)
  ...named(-3100, -1601, "Egyptian Syria", "Síria (Yamhad, Qatna e outros reinos amoritas)"),
  // Planalto armênio: Nairi e Urartu só aparecem em textos assírios do séc. XIII (Nairi)
  ...named(-3100, -1301, "Kars Oblast", "Planalto armênio (povos hurritas)"),
  // Grécia: Heládico Médio até c. 1600; micênicos desde c. 1600 (Helladic chronology)
  ...merge(-3100, -1601, "Grécia (cultura heládica média)", ["Greece", "Tinos"]),
  ...named(-3100, -1601, "Morea", "Peloponeso (cultura heládica média)"),
  // China: cultura de Erlitou antes dos Shang (c. 1600) (Erlitou culture; Xia dynasty, tradicional); Zhou, Wu e Yue só depois
  ...named(-3100, -1601, "CN Henan", "Henan (cultura de Erlitou; dinastia Xia, tradicional)"),
  ...named(-3100, -1151, "CN Guanzhong", "Vale do Wei (povos locais)"),
  ...named(-3100, -1151, "CN Jiangnan", "Baixo Yangtzé (povos locais)"),
  ...named(-3100, -601, "CN Zhejiang", "Zhejiang (povos yue)"),
  // ---------------- rodada 1800 a.C.–1701 a.C. (paradas de 10 em 10 anos)
  // Mesopotâmia: Shamshi-Adad I (c. 1808–1776) e o Reino da Alta Mesopotâmia; Larsa (Rim-Sin I) no sul até Hamurabi (1763);
  // Hamurabi toma Eshnunna (1762) e Mari (1761) e submete a Assíria (Hammurabi; Shamshi-Adad I; Larsa)
  ...merge(-1808, -1777, "Reino da Alta Mesopotâmia (Shamshi-Adad I)", ["IQ North", "TR Urfa", "TR Diyarbakir"]),
  ...named(-1776, -1757, "IQ North", "Assíria (Ishme-Dagan I)"),
  ...named(-1756, -1750, "IQ North", "Assíria (vassala da Babilônia)"),
  ...named(-3100, -1764, "IQ Baghdad", "Babilônia (dinastia amorita; Larsa ao sul)"),
  ...named(-1763, -1750, "IQ Baghdad", "Babilônia (dinastia amorita; império de Hamurabi)"),
  ...named(-3100, -1762, "Egyptian Syria", "Síria (Yamhad, Qatna, Mari e outros reinos amoritas)"),
  // Egito: fim da dinastia XII (Sobekneferu, c. 1802); dinastia XIII; dinastia XIV no Delta c. 1725 (Thirteenth Dynasty of Egypt)
  ...named(-3100, -1726, "Egypt", "Egito (Médio Império tardio, dinastia XIII)"),
  // ---------------- rodada 1900 a.C.–1801 a.C. (paradas de 10 em 10 anos)
  // Egito: Médio Império, dinastia XII (até Sobekneferu, c. 1802) (Twelfth Dynasty of Egypt)
  ...named(-3100, -1803, "Egypt", "Egito (Médio Império, dinastia XII)"),
  // Mesopotâmia: período de Isin-Larsa; dinastia amorita da Babilônia desde Sumu-abum (1894); Assur cidade-Estado até
  // Shamshi-Adad I tomá-la (1808) (Isin-Larsa period; Old Assyrian period)
  ...named(-3100, -1895, "IQ Baghdad", "Isin e Larsa (reinos amoritas)"),
  ...named(-1894, -1801, "IQ Baghdad", "Babilônia (dinastia amorita; Isin e Larsa ao sul)"),
  ...named(-3100, -1809, "IQ North", "Assíria (cidade-Estado de Assur)"),
  // ---------------- rodada 2000 a.C.–1901 a.C. (paradas de 10 em 10 anos)
  // Egito: dinastia XI até Amenemés I (1991) (Eleventh Dynasty of Egypt); Síria antes de Yamhad (Sumu-Epuh, c. 1810): Ebla e Mari (Ebla; Mari)
  ...named(-3100, -1992, "Egypt", "Egito (Médio Império, dinastia XI)"),
  ...named(-3100, -1811, "Egyptian Syria", "Síria (Ebla, Mari, Qatna e outros reinos amoritas)"),
  // Índia: civilização do Indo na fase madura até c. 1900 (Indus Valley Civilisation); indo-arianos só c. 1500
  ...named(-2600, -1901, "Sind", "Sind (civilização do Indo, fase madura)"),
  ...merge(-2600, -1901, "Punjab (civilização do Indo, fase madura)", ["Punjab", "IN Punjab"]),
  ...named(-2600, -1901, "India", "Norte da Índia (civilização do Indo e povos locais)"),
  ...named(-2600, -1901, "IN Malwa", "Gujarate (civilização do Indo) e Malwa (povos locais)"),
  ...named(-3100, -1501, "Peshawar", "Gandara (povos locais)"),
  // China: cultura de Longshan tardia antes de Erlitou (c. 1900) (Longshan culture)
  ...named(-3000, -1901, "CN Henan", "Henan (cultura de Longshan tardia; dinastia Xia, tradicional)"),
  // ---------------- rodada 2100 a.C.–2001 a.C. (paradas de 10 em 10 anos)
  // Mesopotâmia: Utu-hengal de Uruk expulsa os gútios (c. 2119); Terceira Dinastia de Ur (Ur-Nammu, 2112) até a queda de Ur (2004),
  // com Assur como província (Third Dynasty of Ur)
  ...named(-2119, -2113, "IQ Baghdad", "Suméria (Uruk de Utu-hengal, depois dos gútios)"),
  ...merge(-2112, -2005, "Terceira Dinastia de Ur", ["IQ Baghdad", "IQ North"]),
  // Egito: Primeiro Período Intermediário (Heracleópolis e Tebas) até Mentuhotep II reunificar o país (c. 2055) (First Intermediate Period)
  ...named(-2134, -2056, "Egypt", "Egito (Primeiro Período Intermediário: Heracleópolis e Tebas)"),
  // Grécia: Heládico Antigo III até c. 2000 (Helladic chronology)
  ...merge(-3000, -2001, "Grécia (cultura heládica antiga)", ["Greece", "Tinos"]),
  ...named(-3000, -2001, "Morea", "Peloponeso (cultura heládica antiga)"),
  // ---------------- 2200–2101 a.C. (10 em 10): fim do Império Acádio (c. 2154) e gútios; fim do Antigo Império egípcio (2181)
  // Akkadian Empire (c. 2334–2154, cronologia média); Gutian dynasty; Lagash (Gudea)
  ...merge(-2334, -2155, "Império Acádio", ["IQ Baghdad", "IQ North"]),
  ...named(-2154, -2120, "IQ Baghdad", "Suméria e Acádia (dinastia gútia; Lagash e outras cidades-estado)"),
  // Sixth Dynasty of Egypt (até c. 2181); First Intermediate Period: VII/VIII em Mênfis, IX/X em Heracleópolis desde c. 2160, XI em Tebas desde c. 2134
  ...named(-2345, -2182, "Egypt", "Egito (Antigo Império, dinastia VI)"),
  ...named(-2181, -2161, "Egypt", "Egito (Primeiro Período Intermediário: dinastias VII e VIII em Mênfis)"),
  ...named(-2160, -2135, "Egypt", "Egito (Primeiro Período Intermediário: Heracleópolis)"),
  // Levante: Bronze Intermediário (c. 2500–2000), sem cidades (Intermediate Bronze Age)
  ...named(-3000, -2001, "PS Palestine", "Canaã (aldeias e povos pastoris)"),
  ...named(-3000, -2001, "IL Coast", "Canaã costeira (aldeias e povos pastoris)"),
  // Anatólia: hititas (Kanesh) só nos textos assírios de c. 1950 em diante (Hittites)
  ...merge(-3000, -2001, "Anatólia (cidades-estado hatianas e outros povos)", ["Ottoman Empire", "Karaman", "Candar", "TR Cilicia"]),
  // China: Xia tradicional desde c. 2070 (Xia dynasty)
  ...named(-3000, -2071, "CN Henan", "Henan (cultura de Longshan)"),
  // ---------------- nomes genéricos antes das culturas citadas nos nomes seguintes (anacronismos achados em 2100 a.C.)
  // Nordic Bronze Age (c. 1750–500); Lusatian culture (c. 1300–500); Urnfield culture (c. 1300–750); Proto-Villanovan (c. 1200–900);
  // Nuragic civilization (desde o séc. XVIII a.C.); Talaiotic culture (desde c. 1000); Utica (1101, tradicional); Phoenicians in Spain (c. 1100)
  ...named(-3100, -1751, "Denmark", "Dinamarca (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "Duchy of Schleswig", "Schleswig (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "Duchy of Holstein", "Holstein (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "Mecklenburg-Schwerin", "Mecklemburgo (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "Free City of Lübeck", "Wagria (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "SwPom", "Pomerânia (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "Sweden–Norway", "Suécia (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "Norway", "Noruega (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "SE Gotland", "Gotlândia (Neolítico tardio nórdico)"),
  ...named(-3100, -1751, "SE Jamtland", "Jämtland (Neolítico tardio nórdico)"),
  ...named(-3100, -1301, "Congress Poland", "Polônia (povos da Idade do Bronze)"),
  ...named(-3100, -1301, "Silesia", "Silésia (povos da Idade do Bronze)"),
  ...named(-3100, -1301, "Kraków", "Pequena Polônia (povos da Idade do Bronze)"),
  ...named(-3100, -1301, "Royal Prussia", "Pomerélia (povos da Idade do Bronze)"),
  ...named(-3100, -1301, "Habsburg Serbia", "Bacia dos Cárpatos (povos da Idade do Bronze)"),
  ...named(-3100, -1301, "Luxembourg", "Gália (povos da Idade do Bronze)"),
  ...named(-3100, -1301, "Austria Hungary", "Alpes orientais (povos da Idade do Bronze)"),
  ...named(-3100, -1201, "Tuscany", "Etrúria (povos da Idade do Bronze)"),
  ...named(-3100, -1801, "Italy", "Sardenha (povos pré-nurágicos)"),
  ...named(-3100, -1001, "Majorca", "Ilhas Baleares (povos pré-talaióticos)"),
  ...named(-3100, -1102, "Tunisia", "Tunísia (tribos líbias)"),
  ...named(-3100, -1101, "ES Andalusia", "Sul da Hispânia (povos da Idade do Bronze)"),
  ...named(-3100, -1101, "_null_159", "Rodes (povos locais)"),
  // Itália e Bálcãs: etnônimos da Idade do Ferro (latinos, úmbrios, vênetos, ilírios, trácios...) só a partir de c. 1000
  ...named(-3100, -1001, "Papal States", "Lácio (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Umbria", "Úmbria (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Marche and Umbria", "Piceno (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Venetia", "Vêneto (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Trentino", "Trentino (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Gorizia", "Ístria e Carso (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Romagna", "Romanha (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Two Sicilies", "Sul da Itália (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Malta", "Sicília (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Montenegro", "Ilíria (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Bosnia-Herzegovina", "Ilírico interior (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Romania", "Dácia (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Ottoman Macedonia", "Macedônia (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Epirus", "Epiro (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "East Thrace", "Trácia (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Western Thrace", "Trácia ocidental (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Serbia", "Bálcãs centrais (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Constantinople", "Bósforo (povos da Idade do Bronze)"),
  // Estepes e Ásia Central: cimérios (séc. VIII), sacas (c. 900), donghus (Zhou), povos iranianos (c. 1000); Oxus/BMAC c. 2250–1700
  ...named(-3100, -1001, "RU Astrakhan", "Estepe pôntica (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Kazakh Middle", "Estepe cazaque (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "Xinjiang", "Turquestão Oriental (povos da Idade do Bronze)"),
  ...named(-3100, -1001, "CN Inner Mongolia", "Mongólia Interior (povos locais)"),
  ...named(-3100, -1001, "CN Manchuria", "Manchúria (povos locais)"),
  ...named(-3100, -1001, "Persia", "Planalto iraniano (Elam e outros povos)"),
  ...named(-3100, -1001, "Kabul", "Aracósia e Paropamisadas (povos locais)"),
  ...named(-3100, -1001, "French Indochina", "Norte do Vietnã (povos locais)"),
  ...named(-3100, -1001, "VN Quang Nam", "Centro do Vietnã (povos locais)"),
  ...named(-3100, -1001, "CN Fujian", "Fujian (povos locais)"),
  ...named(-3100, -1001, "RU Circassia", "Circássia (povos locais)"),
  ...named(-3100, -1001, "Swedish Baltic", "Estônia (povos locais)"),
  ...named(-3100, -1001, "Polish Livonia", "Livônia (povos locais)"),
  ...named(-3100, -1001, "Courland", "Curlândia (povos locais)"),
  ...named(-3100, -1001, "East Prussia", "Prússia (povos locais)"),
  ...named(-3100, -1001, "Lithuania GD", "Lituânia e Bielorrússia (povos locais)"),
  ...named(-3100, -1001, "RU Tver", "Alto Volga (povos locais)"),
  // BMAC (civilização do Oxus) só c. 2300–1700 a.C. (Bactria–Margiana Archaeological Complex); antes, povos locais
  ...named(-3100, -2301, "Balkh", "Báctria e Sogdiana (povos locais)"),
  ...named(-2300, -1701, "Balkh", "Báctria e Margiana (civilização do Oxus) e Sogdiana"),
  ...named(-1700, -1001, "Balkh", "Báctria e Sogdiana (povos locais)"),
  ...named(-3100, -501, "CZ Moravia", "Morávia (povos locais)"),
  // Arábia: árabes atestados só em 853 a.C.; Dilmun (Bahrein) e Magan (Omã) nos textos mesopotâmicos (Dilmun; Magan)
  ...named(-3100, -1001, "Hejaz", "Hejaz (povos locais)"),
  ...named(-3100, -1001, "Bahrain", "Dilmun (Bahrein)"),
  ...named(-3100, -1001, "Hasa", "Al-Hasa e Kuwait (povos locais)"),
  ...named(-3100, -1001, "Qatar", "Catar (povos locais)"),
  ...named(-3100, -1001, "Trucial Oman", "Costa do Golfo Pérsico (povos locais)"),
  ...named(-3100, -1001, "Oman", "Magan (Omã)"),
  ...named(-3100, -1001, "Aden", "Sul da Arábia (povos locais)"),
  // Ártico e Japão: Dorset desde c. 500 a.C. (antes Saqqaq e Independência); Epi-Jōmon desde c. 300 a.C.; beotucos (Little Passage) só d.C.
  ...named(-3100, -501, "Greenland", "Groenlândia (paleoesquimós: Saqqaq e Independência)"),
  ...named(-3100, -1, "Newfoundland", "Terra Nova (povos arcaicos marítimos e paleoesquimós)"),
  ...named(-3100, -301, "Ezo", "Ezo (cultura Jōmon)"),
  ...named(-3100, -1, "Ryukyu", "Okinawa (povos locais)"),
  // Caribe: taínos e caribes são de séculos depois de Cristo; antes povos arcaicos; Jamaica povoada só c. 600 d.C.; saladoides nas Pequenas Antilhas desde c. 500 a.C.
  ...named(-3100, -1, "Cuba", "Cuba (povos arcaicos)"),
  ...named(-3100, -1, "Haiti", "Hispaniola (povos arcaicos)"),
  ...named(-3100, -1, "JM Jamaica", "Jamaica (desabitada)"),
  ...named(-3100, -1, "Netherlands Antilles", "Curaçao, Aruba e Bonaire (povos arcaicos)"),
  ...named(-3100, -501, "Guadeloupe", "Guadalupe (povos arcaicos)"),
  ...named(-500, -1, "Guadeloupe", "Guadalupe (povos saladoides)"),
  ...named(-3100, -501, "Martinique", "Martinica (povos arcaicos)"),
  ...named(-500, -1, "Martinique", "Martinica (povos saladoides)"),
  ...named(-3100, -501, "Dominica", "Dominica (povos arcaicos)"),
  ...named(-500, -1, "Dominica", "Dominica (povos saladoides)"),
  ...named(-3100, -501, "Saint Lucia", "Santa Lúcia (povos arcaicos)"),
  ...named(-500, -1, "Saint Lucia", "Santa Lúcia (povos saladoides)"),
  ...named(-3100, -501, "Grenada", "Granada (povos arcaicos)"),
  ...named(-500, -1, "Grenada", "Granada (povos saladoides)"),
  ...named(-3100, -501, "Saint Vincent", "São Vicente (povos arcaicos)"),
  ...named(-500, -1, "Saint Vincent", "São Vicente (povos saladoides)"),
  ...named(-3100, -501, "Tobago", "Tobago (povos arcaicos)"),
  ...named(-500, -1, "Tobago", "Tobago (povos saladoides)"),
  // ---------------- 2300–2201 a.C. (10 em 10): Império Acádio (Sargão c. 2334, Naram-Sin); Egito da dinastia VI
  // Síria: Ebla destruída pelos acádios (Sargão ou Naram-Sin, séc. XXIII); amoritas só depois (Ebla; Amorites)
  ...named(-3000, -2201, "Egyptian Syria", "Síria (Ebla, Mari e outras cidades-estado)"),
  // ---------------- 2400–2301 a.C. (10 em 10): cidades-estado sumérias, Lugal-zage-si de Uruk (c. 2358–2334); Egito da dinastia V (até c. 2345)
  ...named(-2900, -2359, "IQ Baghdad", "Suméria (cidades-estado: Lagash, Umma, Uruk, Kish e outras)"),
  ...named(-2358, -2335, "IQ Baghdad", "Suméria (Lugal-zage-si de Uruk)"),
  ...named(-2494, -2346, "Egypt", "Egito (Antigo Império, dinastia V)"),
  // ---------------- 2500–2401 a.C. (10 em 10): Egito da dinastia IV (até c. 2494) e V; cidades-estado sumérias (Lagash de Eannatum)
  ...named(-2613, -2495, "Egypt", "Egito (Antigo Império, dinastia IV)"),
  // Europa ocidental e central ainda no Calcolítico: Idade do Bronze na Europa central (Únětice) c. 2300, na Itália, Gália e Hispânia c. 2200
  // (Bronze Age Europe; Chalcolithic Europe; Únětice culture; El Argar)
  ...named(-3100, -2301, "Congress Poland", "Polônia (povos do Calcolítico)"),
  ...named(-3100, -2301, "Silesia", "Silésia (povos do Calcolítico)"),
  ...named(-3100, -2301, "Kraków", "Pequena Polônia (povos do Calcolítico)"),
  ...named(-3100, -2301, "Royal Prussia", "Pomerélia (povos do Calcolítico)"),
  ...named(-3100, -2301, "Austria Hungary", "Alpes orientais (povos do Calcolítico)"),
  ...named(-3100, -2201, "Luxembourg", "Gália (povos do Calcolítico)"),
  ...named(-3100, -2201, "Tuscany", "Etrúria (povos do Calcolítico)"),
  ...named(-3100, -2201, "Papal States", "Lácio (povos do Calcolítico)"),
  ...named(-3100, -2201, "Umbria", "Úmbria (povos do Calcolítico)"),
  ...named(-3100, -2201, "Marche and Umbria", "Piceno (povos do Calcolítico)"),
  ...named(-3100, -2201, "Venetia", "Vêneto (povos do Calcolítico)"),
  ...named(-3100, -2201, "Trentino", "Trentino (povos do Calcolítico)"),
  ...named(-3100, -2201, "Gorizia", "Ístria e Carso (povos do Calcolítico)"),
  ...named(-3100, -2201, "Romagna", "Romanha (povos do Calcolítico)"),
  ...named(-3100, -2201, "Two Sicilies", "Sul da Itália (povos do Calcolítico)"),
  ...named(-3100, -2201, "Malta", "Sicília (povos do Calcolítico)"),
  ...named(-3100, -2201, "ES Andalusia", "Sul da Hispânia (povos do Calcolítico)"),
  // ---------------- 2600–2501 a.C. (10 em 10): Egito da dinastia IV (pirâmides de Gizé); cidades-estado sumérias
  // Escandinávia: cultura da cerâmica cordada (sepulturas individuais) até c. 2350 (Corded Ware culture; Nordic Late Neolithic);
  // Grã-Bretanha e Irlanda: Idade do Bronze desde c. 2500 (British Bronze Age; Prehistoric Ireland)
  ...named(-2900, -2351, "Denmark", "Dinamarca (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "Duchy of Schleswig", "Schleswig (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "Duchy of Holstein", "Holstein (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "Mecklenburg-Schwerin", "Mecklemburgo (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "Free City of Lübeck", "Wagria (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "SwPom", "Pomerânia (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "Sweden–Norway", "Suécia (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "Norway", "Noruega (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "SE Gotland", "Gotlândia (cultura da cerâmica cordada)"),
  ...named(-2900, -2351, "SE Jamtland", "Jämtland (cultura da cerâmica cordada)"),
  ...named(-3100, -2501, "United Kingdom of Great Britain and Ireland", "Britânia (povos do Neolítico)"),
  ...named(-3100, -2501, "Scotland", "Caledônia (povos do Neolítico)"),
  ...named(-3100, -2501, "Ireland", "Irlanda (povos do Neolítico)"),
  // ---------------- 2700–2601 a.C. (10 em 10): Egito das dinastias II e III (Djoser e a pirâmide de degraus); civilização do Indo em fase inicial
  // (Second Dynasty of Egypt, c. 2890–2686; Third Dynasty of Egypt, c. 2686–2613; Indus Valley Civilisation: Early Harappan até c. 2600)
  ...named(-3100, -2891, "Egypt", "Egito (Período Dinástico Arcaico, dinastia I)"),
  ...named(-2890, -2687, "Egypt", "Egito (Período Dinástico Arcaico, dinastia II)"),
  ...named(-2686, -2614, "Egypt", "Egito (Antigo Império, dinastia III)"),
  ...named(-3100, -2601, "Sind", "Sind (civilização do Indo, fase inicial)"),
  ...merge(-3100, -2601, "Punjab (civilização do Indo, fase inicial)", ["Punjab", "IN Punjab"]),
  ...named(-3100, -2601, "India", "Norte da Índia (civilização do Indo, fase inicial, e povos locais)"),
  ...named(-3100, -2601, "IN Malwa", "Gujarate (civilização do Indo, fase inicial) e Malwa (povos locais)"),
  // ---------------- 2800–2701 a.C. (10 em 10): sem mudança de fronteiras conferida além do piso (Egito da dinastia II desde c. 2890; Suméria no Dinástico Arcaico I–II;
  // Indo na fase inicial; Henan em Longshan) (Second Dynasty of Egypt; Early Dynastic Period (Mesopotamia); Indus Valley Civilisation; Longshan culture)
  // ---------------- 2900–2801 a.C. (10 em 10): Egito da dinastia I até c. 2890 e da II depois (First Dynasty of Egypt, c. 3150–2890; Second Dynasty of Egypt, c. 2890–2686)
  // ---------------- 3000–2901 a.C. (10 em 10): Egito da dinastia I (c. 3150–2890) (First Dynasty of Egypt)
  // ---------------- 3100–3001 a.C. (uma parada de 100 anos): Egito da dinastia I (c. 3150–2890) e Suméria no período de Jemdet Nasr (c. 3100–2900)
  // (First Dynasty of Egypt; Jemdet Nasr period). Antes de 3100 a.C. valem os mapas de época do historical-basemaps.
  ...named(-3100, -2901, "IQ Baghdad", "Suméria (período de Jemdet Nasr)"),
  // nomes de períodos posteriores começam em 3000 a.C.; antes, só "povos locais" (sem fonte conferida para o resto)
  ...merge(-3100, -3001, "Grécia (povos locais)", ["Greece", "Tinos"]),
  ...named(-3100, -3001, "Morea", "Peloponeso (povos locais)"),
  ...named(-3100, -3001, "PS Palestine", "Canaã (povos locais)"),
  ...named(-3100, -3001, "IL Coast", "Canaã costeira (povos locais)"),
  ...merge(-3100, -3001, "Anatólia (povos locais)", ["Ottoman Empire", "Karaman", "Candar", "TR Cilicia"]),
  ...named(-3100, -3001, "CN Henan", "Henan (povos locais)"),
  ...named(-3100, -3001, "Egyptian Syria", "Síria (povos locais)"),
  // Caribe: taínos (cultura ostioinoide) só c. 600–1200 d.C. e caribes insulares (Cayo) só c. 1000–1200; antes, povos arcaicos e saladoides
  // (Wikipedia: Taíno; Island Caribs; Saladoid culture; Ostionoid culture). Cuba: taínos só depois de 800; Jamaica depois de 650.
  ...named(-3100, 599, "Puerto Rico", "Porto Rico (povos arcaicos e saladoides)"),
  ...named(50, 599, "Dominican Republic", "Hispaniola (povos arcaicos e saladoides)"),
  ...named(50, 839, "Cuba", "Cuba (povos arcaicos)"),
  ...named(50, 649, "JM Jamaica", "Jamaica (povos arcaicos)"),
  ...["Guadeloupe", "Martinique", "Grenada", "Saint Lucia", "Dominica"].flatMap((k) => named(50, 999, k, "Pequenas Antilhas (povos saladoides)")),
  ...named(50, 999, "Saint Vincent", "São Vicente (povos saladoides)"),
  ...named(50, 999, "Tobago", "Tobago (povos saladoides)"),
];
