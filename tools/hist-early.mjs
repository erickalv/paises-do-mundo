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
  ...named(750, 807, "IN Malwa", "Malwa (Gurjara-Pratiharas)"),
  // Sul da Índia: Rashtrakutas desde 753; os Cholas voltam só com Vijayalaya (Thanjavur, 848)
  ...named(753, 847, "Mysore", "Sul da Índia (Rashtrakutas, Pallavas e Pandyas)"),
  // Bacia dos Cárpatos: chefes ávaros rendidos aos francos em 796; Bulgária toma o leste (Transilvânia) em 804 (Avar Khaganate)
  ...named(796, 803, "Hungary", "Bacia dos Cárpatos (ávaros submetidos aos francos)"),
  // Holstein (Nordalbíngia): Bornhöved (798) e terras dadas aos obotritas; Esesfeld (809) e Heiligen (811) (Nordalbingia)
  ...named(809, 842, "Duchy of Holstein", "Holstein (Nordalbíngia, Império Carolíngio)"),
  ...named(798, 808, "Duchy of Holstein", "Holstein (obotritas, aliados dos francos)"),
  ...named(750, 797, "Duchy of Holstein", "Holstein (saxões nordalbíngios)"),
  // Sardenha: separação de fato de Bizâncio a partir de 827 (Byzantine Sardinia); antes, arcontado bizantino
  ...named(700, 826, "Italy", "Sardenha (arcontado bizantino)"),
  // Camboja: Jayavarman II proclamado em 802 (Khmer Empire); antes, os reinos de Chenla
  ...named(700, 801, "Cambodia", "Camboja (reinos de Chenla)"),
  // Havaí: chegada dos polinésios entre 940 e 1200 (Settlement of Hawaii); antes, desabitado
  ...named(700, 939, "Kingdom of Hawaii", "Ilhas Havaianas (desabitadas)"),
  // Sind: governadores abássidas até os Habbaridas (854)
  ...named(750, 839, "Sind", "Sind (governadores abássidas)"),
];
