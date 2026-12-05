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
  // Kanem: o nome Kanem-Bornu é do séc. XIV em diante (Kanem Empire, c. 700–1387)
  ["Império de Kanem-Bornu", 700, 839, "Império de Kanem"],
  // Canato Caracânida só desde 840 (Kara-Khanid Khanate); antes, no Pamir, povos locais
  ["Canato Caracânida", 700, 839, "Pamir (povos locais)"],
];

export const EARLY = [
  // ---------------- rodada 830–839
  // Califado Abássida: capital em Samarra de 836 a 892 (Samarra); antes Bagdá (fundada em 762)
  ...named(762, 835, "IQ Baghdad", "Califado Abássida (capital em Bagdá)"),
  // Cabul: xás turcos até ~822, depois xás hindus (Turk Shahis; Hindu Shahis); Zabulistão (Gázni) com os zumbis até 870 (Turk Shahis)
  ...named(700, 821, "Kabul", "Cabul e Zabulistão (xás turcos e zumbis)"),
  ...named(822, 869, "Kabul", "Cabul e Zabulistão (xás hindus e zumbis)"),
  // Grande Morávia: Mojmir I toma Nitra e expulsa Pribina por volta de 833 (Great Moravia); antes, principado dos morávios
  ...named(700, 832, "CZ Moravia", "Morávia (morávios)"),
  // a Frância Oriental só existe desde o Tratado de Verdun (843)
  ...named(833, 842, "Hungary", "Bacia dos Cárpatos (Bulgária, Império Carolíngio e Grande Morávia)"),
  // Sicília: desembarque aglábida em Mazara em jun/827, Palermo em set/831 (Muslim conquest of Sicily)
  ...named(827, 830, "Two Sicilies", "Sul da Itália (bizantinos e lombardos) e Sicília (invasão aglábida desde 827)"),
  ...named(700, 826, "Two Sicilies", "Sul da Itália (bizantinos e lombardos) e Sicília bizantina"),
  // Creta: tomada pelos exilados andalusinos em 824 ou 827/828 (Emirate of Crete)
  ...named(824, 827, "Crete", "Creta (disputada entre bizantinos e exilados andalusinos)"),
  ...join(700, 823, "Ottoman Empire", "Crete"),
  // ---------------- rodada 800–829 (e nomes que desciam de 840 em diante)
  // Pérsia e Coraçone: governadores abássidas; Tahir governador do Coraçone em 821 (Tahirid dynasty)
  ...named(750, 820, "Persia", "Pérsia (Califado Abássida)"),
  ...named(821, 839, "Persia", "Pérsia (Califado Abássida; Coraçone com os Taíridas)"),
  // Transoxiana: os filhos de Asad ibn Saman governadores em 819 (Samanid Empire)
  ...merge(750, 818, "Transoxiana (Califado Abássida)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  // Corásmia: afríguidas sob os califas desde a conquista de Qutayba (712); vassalos dos samânidas só no início do séc. X (Afrighids)
  ...named(712, 899, "Khiva", "Corásmia (xás afríguidas, sob os califas)"),
  ...named(700, 711, "Khiva", "Corásmia (xás afríguidas)"),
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
  ...named(700, 729, "IN Malwa", "Malwa (reinos locais)"),
  // Sul da Índia: Rashtrakutas desde 753; os Cholas voltam só com Vijayalaya (Thanjavur, 848)
  ...named(753, 847, "Mysore", "Sul da Índia (Rashtrakutas, Pallavas e Pandyas)"),
  // Bacia dos Cárpatos: chefes ávaros rendidos aos francos em 796; Bulgária toma o leste (Transilvânia) em 804 (Avar Khaganate)
  ...named(796, 803, "Hungary", "Bacia dos Cárpatos (ávaros submetidos aos francos)"),
  // Holstein (Nordalbíngia): Bornhöved (798) e terras dadas aos obotritas; Esesfeld (809) e Heiligen (811) (Nordalbingia)
  ...named(809, 842, "Duchy of Holstein", "Holstein (Nordalbíngia, Império Carolíngio)"),
  ...named(798, 808, "Duchy of Holstein", "Holstein (obotritas, aliados dos francos)"),
  ...named(700, 797, "Duchy of Holstein", "Holstein (saxões nordalbíngios)"),
  // Sardenha: separação de fato de Bizâncio a partir de 827 (Byzantine Sardinia); antes, arcontado bizantino
  ...named(700, 826, "Italy", "Sardenha (arcontado bizantino)"),
  // Camboja: Jayavarman II proclamado em 802 (Khmer Empire); antes, os reinos de Chenla
  ...named(700, 801, "Cambodia", "Camboja (reinos de Chenla)"),
  // Havaí: chegada dos polinésios entre 940 e 1200 (Settlement of Hawaii); antes, desabitado
  ...named(700, 939, "Kingdom of Hawaii", "Ilhas Havaianas (desabitadas)"),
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
  ...merge(700, 733, "Frísia (frísios; terras francas ao sul)", ["Netherlands", "Dutch East"]),
  ...merge(700, 745, "Ducado da Alamânia", ["Kingdom of Württemberg", "Grand Duchy of Baden"]),
  ...merge(700, 784, "Saxônia (saxões)", ["Kingdom of Hanover", "Duchy of Brunswick", "Bremen-Verden", "Free City of Bremen",
    "Free City of Hamburg", "Grand Duchy of Oldenburg", "Lippe", "Schaumburg-Lippe", "Altmark"]),
  ...named(700, 784, "NRW", "Baixo Reno (francos) e Vestfália (saxões)"),
  ...merge(700, 787, "Ducado da Baviera (Agilolfingos)", ["Kingdom of Bavaria", "Tyrol", "Salzburg"]),
  // Carantânia sob a Baviera desde c. 743 (Carantania); Ístria bizantina até 788 (March of Istria)
  ...named(700, 742, "Austria Hungary", "Carantânia (eslavos; Alta Áustria bávara)"),
  ...named(743, 787, "Austria Hungary", "Carantânia (eslavos, sob a Baviera; Alta Áustria bávara)"),
  ...named(700, 787, "Illyria", "Carníola (eslavos) e Ístria (Império Bizantino)"),
  ...named(700, 795, "Hungary", "Canato Ávaro"),
  ...join(700, 795, "Hungary", "AT Niederosterreich"),
  ...named(700, 795, "HR Croatia", "Croácia Panônica (eslavos, sob os ávaros)"),
  ...named(700, 798, "FR Bretagne", "Bretanha (reinos bretões)"), // submissão em 799 (Brittany (administrative region): history)
  // Aquitânia: Odo, Hunaldo e Waifer; guerra com Pepino de 760 a 768 (Duchy of Aquitaine, Waifer)
  ...merge(700, 759, "Ducado da Aquitânia", ["FR Aquitaine", "Guyenne", "FR Poitou"]),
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
  ...named(700, 724, "Corsica", "Córsega (Império Bizantino)"),
  ...named(700, 773, "Umbria", "Ducado de Espoleto (lombardo)"),
  ...merge(700, 750, "Exarcado de Ravena (Império Bizantino)", ["Romagna", "Marche and Umbria"]),
  ...named(700, 755, "Papal States", "Ducado de Roma (papado; Império Bizantino)"),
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
  ...merge(700, 836, "Império Búlgaro", ["Bulgaria"]),
  ...merge(700, 836, "Macedônia (esclavínias)", ["Kosovo and Macedonia", "MK North", "Serbia 1878 gains"]),
  // Califado Omíada até 750: Merv (fev/748), Kufa (set/749), al-Saffah (nov/749), Zab (jan/750), Damasco (abr/750)
  // (Abbasid Revolution); Marwan II governa de Harã desde 744 (Marwan II)
  ...named(700, 749, "Egypt", "Egito (Califado Omíada)"),
  ...named(700, 743, "Egyptian Syria", "Califado Omíada (capital em Damasco)"),
  ...named(744, 749, "Egyptian Syria", "Califado Omíada (Marwan II, em Harã)"),
  ...named(700, 748, "IQ Baghdad", "Iraque (Califado Omíada)"),
  ...named(749, 761, "IQ Baghdad", "Califado Abássida (sede em Kufa e Anbar)"),
  ...named(700, 746, "Persia", "Pérsia (Califado Omíada)"),
  ...named(747, 748, "Persia", "Pérsia (revolução abássida)"),
  ...named(749, 749, "Persia", "Pérsia (Califado Abássida)"),
  ...merge(700, 749, "Principado da Armênia (Califado Omíada)", ["Kars Oblast", "Erivan"]),
  ...named(700, 749, "North Yemen", "Iêmen (governadores omíadas)"),
  // Transoxiana: Qutayba toma Bukhara (709) e Samarcanda (712); turgueses nos anos 720–730; Nasr ibn Sayyar (738–748)
  // (Muslim conquest of Transoxiana)
  ...merge(700, 711, "Sogdiana (cidades-estado sogdianas)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(712, 719, "Transoxiana (Califado Omíada)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(720, 739, "Transoxiana (disputada entre omíadas e turgueses)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(740, 747, "Transoxiana (Califado Omíada)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  ...merge(748, 749, "Transoxiana (revolução abássida)", ["Bukhara", "Samarkand", "Kokand", "Khujand"]),
  // Sind: Debal (711), morte de Dahir (712) (Muhammad ibn al-Qasim)
  ...named(700, 710, "Sind", "Sind (dinastia Chach)"),
  ...named(711, 711, "Sind", "Sind (conquista omíada)"),
  ...named(712, 749, "Sind", "Sind (governadores omíadas)"),
  // Magrebe: fihridas (745–757), carijitas em Cairuão (757–761), volta abássida em 761 (Ifriqiya); revolta berbere de 740;
  // berguatas (744), midráridas de Sijilmasa (757), rustâmidas (777), idríssidas (788)
  ...named(700, 744, "Tunisia", "Ifríquia (Califado Omíada)"),
  ...named(745, 756, "Tunisia", "Ifríquia (fihridas)"),
  ...named(757, 760, "Tunisia", "Ifríquia (carijitas)"),
  ...named(761, 799, "Tunisia", "Ifríquia (Califado Abássida)"),
  ...named(700, 739, "Algeria", "Magrebe central (tribos berberes, sob os omíadas)"),
  ...named(740, 776, "Algeria", "Magrebe central (tribos berberes)"),
  ...named(700, 707, "Morocco", "Marrocos (tribos berberes)"),
  ...named(708, 739, "Morocco", "Marrocos (Califado Omíada)"),
  ...named(740, 756, "Morocco", "Marrocos (berguatas e tribos berberes)"),
  ...named(757, 787, "Morocco", "Marrocos (berguatas, midráridas e tribos berberes)"),
  // Ásia central e Mongólia: Canato Uigur em 744 (Second Turkic Khaganate); carlucos em Suyab em 766; Anxi isolado desde 764
  // (Protectorate General to Pacify the West); Hexi tomado pelo Tibete desde 764 (Tibetan Empire)
  ...named(700, 743, "Mongolia", "Segundo Canato Turco"),
  ...named(700, 765, "Xinjiang", "Turquestão Oriental (Protetorado de Anxi, dinastia Tang; turgueses no Semirechye)"),
  ...named(766, 789, "Xinjiang", "Turquestão Oriental (Anxi, isolado da China; carlucos no Semirechye)"),
  ...named(700, 763, "CN Shaanxi", "Gansu e Ningxia (dinastia Tang)"),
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
  ...named(700, 760, "CN Liaodong", "Liaodong (Protetorado de Andong, dinastia Tang)"),
  ...named(700, 736, "Three Feudatories", "Yunnan (seis zhaos)"), // Nanzhao unifica os seis zhaos em 737–738 (Nanzhao)
  ...named(700, 709, "Imperial Japan", "Japão (corte de Fujiwara)"), // Nara 710, Nagaoka 784, Heian 794
  ...named(710, 783, "Imperial Japan", "Japão (corte de Nara)"),
  ...named(784, 793, "Imperial Japan", "Japão (corte de Nagaoka)"),
  // Índia: Rashtrakutas derrubam os Chalukyas de Badami em 753 (Rashtrakuta dynasty); Gopala, c. 750 (Pala Empire)
  ...named(700, 749, "India", "Norte da Índia (xás turcos em Gandara; Kanauj e outros reinos)"),
  ...named(700, 752, "Maratha", "Decão (Chalukyas de Badami)"),
  ...named(700, 752, "Mysore", "Sul da Índia (Chalukyas, Pallavas e Pandyas)"),
  ...named(700, 749, "Bengal Subah", "Bengala (reinos locais)"),
  // Sudeste Asiático: Medang desde 732 (inscrição de Canggal); Srivijaya, séc. VII–XI (Srivijaya)
  ...named(700, 731, "ID Java", "Java (Kalingga e Sunda)"),
  ...named(700, 839, "ID Sumatra", "Srivijaya"),
  // Mesoamérica depois de Teotihuacan (Epiclassic): Xochicalco, Cacaxtla, Cholula, El Tajín, Monte Albán
  ...named(700, 839, "Mexico", "Cidades-estado mesoamericanas e outros povos"),
  // Bulgária: Zagore cedida a Tervel (c. 705–716); expansão para a Macedônia só com Presiano (ver acima)
  // Sião central: cultura Dvaravati (séc. VI–XI) e Lavo (desde c. 648); Suphanburi só depois (Dvaravati, Lavo Kingdom)
  ...named(700, 999, "Rattanakosin Kingdom", "Sião central (Dvaravati e Lavo)"),
  // Planalto Shan: os shans chegam depois do séc. X (Shan States)
  ...named(700, 839, "Shan States", "Planalto Shan (povos locais)"),
  // estepe: quipchaques só em meados do séc. IX (Kimek–Kipchak confederation); antes, turgueses, oguzes e outros
  ...named(700, 839, "Kazakh Middle", "Estepe cazaque e Sibéria ocidental (povos turcos)"),
  // Jazira e Arrã: províncias dos califas (Al-Jazira (caliphal province), Arran (Caucasus)); xirvanxás iazídidas só em 861
  ...named(700, 749, "TR Diyarbakir", "Alta Mesopotâmia (Califado Omíada)"),
  ...named(750, 839, "TR Diyarbakir", "Alta Mesopotâmia (Califado Abássida)"),
  ...named(700, 749, "Azerbaijani khanates", "Arrã e Shirvan (Califado Omíada)"),
  ...named(750, 798, "Azerbaijani khanates", "Arrã e Shirvan (Califado Abássida)"),
];
