// Political units by year 1946–2026, built from pieces of today's countries (situation on 31 December).
// Row: [key, name (null = today's name), flag, fromYear, toYear, members[], labelPoint?, owner?] (owner: texto de "pertence a"; minúsculo = frase completa)
const G = "x:gb", F = "x:fr", P = "x:pt", BE = "x:be", NL = "x:nl", ES = "h:es45"; // Espanha franquista até 1981
export const MODERN_FROM = 1946;
// primeiro ano liberado na régua do app: vai descendo conforme a revisão ano a ano avança. Daqui para frente vale o mapa
// revisado ano a ano (hist-old.mjs); antes, os mapas antigos (hist-ancient.mjs). HIST_OPEN=ano (variável de ambiente)
// abre mais anos só para conferir um build local durante a revisão.
export const OPEN_FROM = process.env.HIST_OPEN ? +process.env.HIST_OPEN : -3100;
// trechos da régua com passo maior que 1 ano (decisão do Erick, 9/dez/2026): de 3000 a 1001 a.C. de 10 em 10 anos, de 10.000 a 3001 a.C.
// de 100 em 100; cada parada vale para todo o passo (ex.: −1100 = 1100–1091 a.C.). Só a parte a partir de OPEN_FROM vale.
export const STEPS = [[-10000, -3001, 100], [-3000, -1001, 10]].filter(([, b]) => b >= OPEN_FROM).map(([a, b, s]) => [Math.max(a, OPEN_FROM), b, s]);
/** [passo, último ano da parada] do ano y (passo 1 fora dos trechos de STEPS) */
export const stepAt = (y) => { for (const [a, b, s] of STEPS) if (y >= a && y <= b) return [s, Math.min(y - ((y - a) % s) + s - 1, b)]; return [1, y]; };
export const ROWS = [
  // ---------------- Europe
  ["GEROCC", "Alemanha (ocupada pelos Aliados)", "blank", 1946, 1948, ["DEU", "DEU~E"]],
  ["FRG", "Alemanha Ocidental", "x:de", 1949, 1989, ["DEU"], [9, 50.6]],
  ["GDR49", "Alemanha Oriental", "x:de", 1949, 1958, ["DEU~E"], [12.6, 52.2], null], // brasão só a partir de 1/out/1959
  ["GDR", "Alemanha Oriental", "h:ddr", 1959, 1989, ["DEU~E"], [12.6, 52.2]],
  ["AUTOCC", "Áustria (ocupada pelos Aliados)", "x:at", 1946, 1954, ["AUT"]], // Tratado de Estado em vigor em 27/jul/1955; últimas tropas fora em outubro
  ["SUN", "União Soviética", "h:su", 1946, 1990, ["RUS", "UKR", "BLR", "EST", "LVA", "LTU", "MDA", "GEO", "ARM", "AZE", "KAZ", "UZB", "TKM", "KGZ", "TJK"], [95, 62]],
  // Crimeia: transferida à RSS da Ucrânia em 1954 (dentro da URSS); Ucrânia independente em 1991; anexada pela Rússia em 2014 (disputada)
  ["UKR91", null, "x:ua", 1991, 2013, ["UKR", "RUS~CR"]],
  ["CRI14", "Crimeia", "x:ru", 2014, 2026, ["RUS~CR"], null, "disputada (controlada pela Rússia)"],
  ["YUG1", "Iugoslávia", "h:yu_sfr", 1946, 1990, ["SVN", "HRV", "BIH", "SRB", "MNE", "UNK", "MKD"], [18.8, 44.3]],
  ["YUG2", "Iugoslávia", "h:yu_sfr", 1991, 1991, ["BIH", "SRB", "MNE", "UNK"], [19.6, 43.8]],
  ["YUG3", "Iugoslávia", "h:yu_fr", 1992, 2002, ["SRB", "MNE", "UNK"], [20.6, 43.6]],
  ["SCG", "Sérvia e Montenegro", "h:yu_fr", 2003, 2005, ["SRB", "MNE", "UNK"], [20.6, 43.6]],
  ["SRB06", "Sérvia", "x:rs", 2006, 2007, ["SRB", "UNK"], [20.8, 43.9]],
  ["CSK", "Tchecoslováquia", "x:cz", 1946, 1992, ["CZE", "SVK"], [17, 49.4]],
  ["CZE93", "República Tcheca", "x:cz", 1993, 2015, ["CZE"]],
  ["ROU0", null, "x:ro", 1946, 1947, ["ROU"]],
  ["ROU1", null, "h:ro_old", 1948, 1988, ["ROU"]],
  ["BGR1", null, "h:bg_old", 1946, 1989, ["BGR"]],
  ["ALB1", null, "h:al_old", 1946, 1991, ["ALB"]],
  // Grécia: cruz até 1968; listras como única bandeira de 18/ago/1969 a 7/jun/1975; cruz até 22/dez/1978
  ["GRC1", null, "h:gr_cross", 1946, 1968, ["GRC"]],
  ["GRC69", null, "x:gr", 1969, 1974, ["GRC"]],
  ["GRC75", null, "h:gr_cross", 1975, 1977, ["GRC"]],
  ["CYP0", "Chipre (britânico)", G, 1946, 1959, ["CYP"]],
  ["MLT0", "Malta (britânica)", G, 1946, 1963, ["MLT"]],
  ["GEO1", null, "h:ge90", 1991, 2003, ["GEO"]],
  // Ásia Central: bandeiras da época soviética até 1992 (Cazaquistão 4/jun/1992, Turcomenistão 19/fev/1992, Quirguistão 3/mar/1992, Tadjiquistão 24/nov/1992)
  ["KAZ91", null, "h:kz_ssr", 1991, 1991, ["KAZ"]],
  ["TKM91", null, "h:tm_ssr", 1991, 1991, ["TKM"]],
  ["KGZ91", null, "h:kg_ssr", 1991, 1991, ["KGZ"]],
  ["KGZ92", null, "h:kg92", 1992, 2022, ["KGZ"]], // raios retos desde 26/dez/2023
  ["TJK91", null, "h:tj_ssr", 1991, 1991, ["TJK"]],
  ["BLR1", null, "h:by91", 1991, 1994, ["BLR"]],
  ["BIH1", null, "h:ba92", 1992, 1997, ["BIH"]],
  ["MKD1", "Macedônia", "h:mk92", 1991, 1994, ["MKD"]],
  ["MKD2", "Macedônia", "x:mk", 1995, 2018, ["MKD"]],
  ["ESP39", null, "h:es45", 1946, 1980, ["ESP"]], // brasão atual desde out–dez/1981
  ["BTN0", null, "blank", 1946, 1948, ["BTN"]],
  ["BTN49", null, "h:bt49", 1949, 1955, ["BTN"]], // 1949: amarelo e vermelho com dragão verde
  ["BTN56", null, "h:bt56", 1956, 1968, ["BTN"]], // dragão branco desde 1956; laranja só em 1968–69
  ["HUN46", null, "h:hu_k", 1946, 1948, ["HUN"]],
  ["HUN49", null, "h:hu49", 1949, 1955, ["HUN"]],
  ["HUN56", null, "h:hu_k", 1956, 1956, ["HUN"]], // tricolor sem brasão oficial desde 23/mai/1957
  // ---------------- Asia
  ["KORUS", "Coreia (ocupação americana)", "h:us48", 1946, 1947, ["KOR"]],
  ["KORSU", "Coreia (ocupação soviética)", "h:su", 1946, 1947, ["PRK"]],
  ["ROC", "República da China", "x:tw", 1946, 1948, ["CHN", "TWN"]],
  ["TIB", "Tibete", "blank", 1946, 1950, ["CHN~T"]], // de fato independente até a invasão de out/1950 (Chamdo) e o acordo de mai/1951
  ["JPNOCC", "Japão (ocupação americana)", "x:jp", 1946, 1951, ["JPN"]],
  ["OKI", "Okinawa (adm. americana)", "h:us48", 1946, 1958, ["JPN~O"]],
  ["OKI59", "Okinawa (adm. americana)", "h:us49", 1959, 1959, ["JPN~O"]],
  ["OKI60", "Okinawa (adm. americana)", "x:us", 1960, 1971, ["JPN~O"]],
  ["INDBR", "Índia Britânica", G, 1946, 1946, ["IND", "PAK", "BGD"]],
  ["PAK1", "Paquistão", "x:pk", 1947, 1970, ["PAK", "BGD"]],
  ["BGD71", null, "h:bd71", 1971, 1971, ["BGD"]], // mapa tirado em 13/jan/1972
  ["SKM", "Sikkim", "h:sik_old", 1946, 1966, ["IND~SK"]], // branca com borda tripla e roda vermelha (simplificada)
  ["SKM67", "Sikkim", "h:sik67", 1967, 1974, ["IND~SK"]], // borda vermelha e chakra amarelo
  ["GOA", "Goa (Portugal)", P, 1946, 1960, ["IND~GA"]],
  ["LKA0", "Ceilão (britânico)", G, 1946, 1947, ["LKA"]],
  ["LKA48", "Ceilão", "h:lk48", 1948, 1950, ["LKA"]],
  ["LKA1", "Ceilão", "x:lk", 1951, 1971, ["LKA"]],
  ["MMR0", "Birmânia (britânica)", G, 1946, 1947, ["MMR"]],
  ["MMR48", "Birmânia", "h:mm48", 1948, 1973, ["MMR"]],
  ["MMR1", "Birmânia", "h:mm_old", 1974, 1988, ["MMR"]],
  ["MMR2", null, "h:mm_old", 1989, 2009, ["MMR"]],
  ["MAL0", "Malásia Britânica", G, 1946, 1956, ["MYS"]],
  ["MAL1", "Federação Malaia", "h:my50", 1957, 1962, ["MYS"]], // 11 listras até 16/set/1963
  ["BOR", "Bornéu do Norte e Sarawak (britânicos)", G, 1946, 1962, ["MYS~B"]],
  ["SGP0", "Singapura (britânica)", G, 1946, 1962, ["SGP"]],
  ["MYS63", "Malásia", "x:my", 1963, 1964, ["MYS", "MYS~B", "SGP"]],
  ["DEI", "Índias Orientais Holandesas", NL, 1946, 1948, ["IDN", "IDN~P"]],
  ["NNG", "Nova Guiné Holandesa", NL, 1949, 1961, ["IDN~P"]],
  ["UNTEA", "Nova Guiné Ocidental (adm. da ONU)", "h:un", 1962, 1962, ["IDN~P"]],
  ["TLS0", "Timor Português", P, 1946, 1974, ["TLS"]],
  ["TLS1", "Timor-Leste (ocupado pela Indonésia)", "x:id", 1975, 1998, ["TLS"]],
  ["TLS2", "Timor-Leste (administração da ONU)", "h:un", 1999, 2001, ["TLS"]],
  ["FIC", "Indochina Francesa", F, 1946, 1952, ["VNM", "VNM~S", "LAO", "KHM"]],
  ["FIC53", "Indochina Francesa (Vietnã)", F, 1953, 1953, ["VNM", "VNM~S"]], // Laos (22/out/1953) e Camboja (9/nov/1953) independentes
  ["NVN", "Vietnã do Norte", "x:vn", 1954, 1975, ["VNM"], [105.5, 20.5]],
  ["SVN", "Vietnã do Sul", "h:vn_s", 1954, 1974, ["VNM~S"]],
  ["PRG", "Vietnã do Sul (Governo Revolucionário)", "h:prg", 1975, 1975, ["VNM~S"]],
  ["LAOK", "Reino do Laos", "h:lao_k", 1953, 1974, ["LAO"]],
  ["KHM70", "República Khmer", "h:kh70", 1970, 1974, ["KHM"]],
  ["KHM75", "Kampuchea", "x:kh", 1975, 1975, ["KHM"]], // bandeira de 1948 até a do Kampuchea Democrático (1976)
  ["KHM1", "Kampuchea Democrática", "h:kh76", 1976, 1978, ["KHM"]],
  ["KHM2", "Kampuchea", "h:kh79", 1979, 1988, ["KHM"]],
  ["KHM3", "Camboja", "h:kh89", 1989, 1992, ["KHM"]],
  ["THA46", "Sião", "x:th", 1946, 1948, ["THA"]], // nome voltou a Sião em 7/set/1946; Tailândia de novo em 1949
  ["HKG1", "Hong Kong (britânico)", "h:hk_brit", 1946, 1996, ["HKG"]],
  ["MAC1", "Macau (português)", P, 1946, 1998, ["MAC"]],
  ["BRN0", "Brunei (protetorado britânico)", "h:bn06", 1946, 1958, ["BRN"]], // emblema vermelho só em 29/set/1959
  ["BRN1", "Brunei (protetorado britânico)", "x:bn", 1959, 1983, ["BRN"]],
  ["MDV0", "Maldivas (protetorado britânico)", G, 1946, 1964, ["MDV"]],
  ["MNG1", null, "h:mn_old", 1946, 1991, ["MNG"]],
  ["AFGK", "Reino do Afeganistão", "h:af_old", 1946, 1972, ["AFG"]],
  ["AFG1", null, "h:af74", 1973, 1977, ["AFG"]],
  ["AFG2", null, "h:af78", 1978, 1979, ["AFG"]],
  ["AFG3", null, "h:af80", 1980, 1986, ["AFG"]],
  ["AFG87", null, "h:af87", 1987, 1991, ["AFG"]], // List of Afghan flags: 1987–1992
  ["AFG4", null, "h:af92", 1992, 1995, ["AFG"]],
  // Talibã em Cabul desde 27/set/1996: bandeira branca lisa; chahada desde 27/out/1997 (governo de fato)
  ["AFGT1", null, "h:af96", 1996, 1996, ["AFG"]],
  ["AFGT2", null, "h:af21", 1997, 2000, ["AFG"]],
  ["AFG4B", null, "h:af92", 2001, 2001, ["AFG"]], // Talibã caiu em nov/2001; bandeira do Estado Islâmico até 27/jan/2002
  ["AFG5", null, "h:af21", 2021, 2026, ["AFG"]], // bandeira do governo de fato (Emirado Islâmico) desde ago/2021
  ["IRN1", null, "h:ir_old", 1946, 1978, ["IRN"]],
  ["IRN79", null, "h:ir79", 1979, 1979, ["IRN"]], // leão e sol retirados em 1979; tricolor lisa até 29/jul/1980
  ["IRQK", "Reino do Iraque", "h:iq_k", 1946, 1958, ["IRQ"]],
  ["IRQ59", null, "h:iq59", 1959, 1962, ["IRQ"]],
  ["IRQ1", null, "h:iq63", 1963, 1990, ["IRQ"]],
  ["IRQ2", null, "h:iq91", 1991, 2007, ["IRQ"]],
  ["PALM", "Palestina (mandato britânico)", G, 1946, 1947, ["ISR", "PSE", "PSE~G"]],
  ["TRANS0", "Transjordânia", "x:jo", 1946, 1947, ["JOR"]],
  ["TRANS", "Transjordânia", "x:jo", 1948, 1948, ["JOR", "PSE"]],
  ["JORWB", "Jordânia", "x:jo", 1949, 1966, ["JOR", "PSE"]],
  ["GAZA", "Faixa de Gaza (adm. egípcia)", "x:eg", 1948, 1966, ["PSE~G"]],
  ["PSE1", "Cisjordânia e Gaza (ocupação israelense)", "x:ps", 1967, 1987, ["PSE", "PSE~G"]],
  ["SINAI", "Sinai (ocupação israelense)", "x:il", 1967, 1981, ["EGY~S"]],
  ["SYR0", null, "x:sy", 1946, 1957, ["SYR"]],
  ["SYR61", null, "x:sy", 1961, 1962, ["SYR"]],
  ["SYR63", null, "h:iq63", 1963, 1971, ["SYR"]],
  ["SYR1", null, "h:far", 1972, 1979, ["SYR"]],
  ["SYR80", null, "h:uar", 1980, 2023, ["SYR"]], // governo novo usa a bandeira da independência desde 8/dez/2024
  ["YEMK", "Reino do Iêmen", "h:yem_k", 1946, 1961, ["YEM"]],
  ["YAR", "Iêmen do Norte", "h:yem_n", 1962, 1989, ["YEM"], [44.2, 15.4]],
  ["ADEN", "Áden e protetorados (britânicos)", G, 1946, 1966, ["YEM~S"]],
  ["PDRY", "Iêmen do Sul", "h:yem_s", 1967, 1989, ["YEM~S"], [48.6, 15.4]],
  ["MUSC", "Mascate e Omã", "h:om_red", 1946, 1969, ["OMN"]],
  ["OMN70", null, "h:om70", 1970, 1994, ["OMN"]], // 17/dez/1970: faixas 2:1:2; faixas iguais desde 25/abr/1995
  ["TRUC", "Estados da Trégua (britânicos)", G, 1946, 1970, ["ARE"]],
  ["QAT0", "Catar (protetorado britânico)", "h:qa36", 1946, 1948, ["QAT"]], // grená com faixa serrilhada
  ["QAT49", "Catar (protetorado britânico)", "x:qa", 1949, 1970, ["QAT"]], // 1949: com losangos e nome (simplificada)
  ["BHR0", "Bahrein (protetorado britânico)", "h:bh_old", 1946, 1970, ["BHR"]],
  ["BHR1", null, "h:bh_old", 1971, 2001, ["BHR"]],
  ["KWT0", "Kuwait (protetorado britânico)", "h:kw21", 1946, 1960, ["KWT"]],
  ["KWT90", "Kuwait (ocupação iraquiana)", "h:iq63", 1990, 1990, ["KWT"], null, null], // invadido em 2/ago/1990 e anexado pelo Iraque; libertado em 26/fev/1991
  // ---------------- Africa
  ["EGYK", "Reino do Egito", "h:eg_k", 1946, 1952, ["EGY"]],
  ["EGY53", "Egito", "h:eg_k", 1953, 1957, ["EGY"]], // a bandeira do reino seguiu oficial até 1958
  ["UAR", "República Árabe Unida", "h:uar", 1958, 1960, ["EGY", "SYR"], [30, 27]],
  ["UAR2", "República Árabe Unida", "h:uar", 1961, 1971, ["EGY"]],
  ["EGY1", null, "h:far", 1972, 1983, ["EGY"]],
  // Líbia sob administração dos Aliados (1943–51): Tripolitânia e Cirenaica britânicas, Fezzan-Ghadames francês; Cirenaica emirado autônomo desde 1/jun/1949
  ["LBYTRI", "Tripolitânia (administração britânica)", G, 1946, 1950, ["LBY"], [13.5, 31.5]],
  ["LBYCIR", "Cirenaica (administração britânica)", G, 1946, 1948, ["LBY~C"]],
  ["LBYCIR49", "Cirenaica (emirado autônomo, administração britânica)", G, 1949, 1950, ["LBY~C"]],
  ["LBYFEZ", "Fezzan-Ghadames (administração francesa)", F, 1946, 1950, ["LBY~F"]],
  ["LBYK", "Reino da Líbia", "h:ly_k", 1951, 1968, ["LBY"]],
  ["LBY69", null, "h:ly69", 1969, 1971, ["LBY"]],
  ["LBY1", null, "h:far", 1972, 1976, ["LBY"]],
  ["LBY2", null, "h:ly_green", 1977, 2010, ["LBY"]],
  ["TUN0", "Tunísia (protetorado francês)", F, 1946, 1955, ["TUN"]],
  ["DZA0", "Argélia (França)", F, 1946, 1961, ["DZA"]],
  ["MAR0", "Marrocos (protetorado francês)", F, 1946, 1955, ["MAR"]],
  ["ESH0", "Saara Espanhol", ES, 1946, 1975, ["ESH", "MAR~S"]], // MAR~S: oeste do Saara Ocidental (Laayoune, Dakhla), dentro da peça de hoje do Marrocos
  ["MRT0", "Mauritânia (França)", F, 1946, 1959, ["MRT"]],
  ["MRT1", null, "h:mr_old", 1960, 2016, ["MRT"]],
  ["SEN0", "Senegal (França)", F, 1946, 1959, ["SEN"]],
  ["MLI0", "Sudão Francês", F, 1946, 1959, ["MLI"]],
  ["MLI60", null, "h:ml59", 1960, 1960, ["MLI"]], // kanaga tirada em 1/mar/1961
  ["GIN0", "Guiné Francesa", F, 1946, 1957, ["GIN"]],
  ["CIV46", "Costa do Marfim (França)", F, 1946, 1946, ["CIV", "BFA"]], // 1946: Alto Volta ainda repartido (só a peça inteira; a maior parte era da Costa do Marfim)
  ["CIV0", "Costa do Marfim (França)", F, 1947, 1959, ["CIV"]],
  ["BFA0", "Alto Volta (França)", F, 1947, 1959, ["BFA"]], // recriado em 4/set/1947
  ["BFA1", "Alto Volta", "h:hv", 1960, 1983, ["BFA"]],
  ["NER0", "Níger (França)", F, 1946, 1959, ["NER"]],
  ["BEN0", "Daomé (França)", F, 1946, 1959, ["BEN"]],
  ["BEND", "Daomé", "x:bj", 1960, 1974, ["BEN"]],
  ["BEN1", null, "h:bj_old", 1975, 1989, ["BEN"]],
  ["TGO0", "Togo (França)", F, 1946, 1959, ["TGO"]],
  ["GHA0", "Costa do Ouro (britânica)", G, 1946, 1956, ["GHA"]],
  ["GHA64", null, "h:gh64", 1964, 1965, ["GHA"]], // faixa branca de 1964 a fev/1966
  ["NGA0", "Nigéria (britânica)", G, 1946, 1959, ["NGA"]],
  ["SLE0", "Serra Leoa (britânica)", G, 1946, 1960, ["SLE"]],
  ["GMB0", "Gâmbia (britânica)", G, 1946, 1964, ["GMB"]],
  ["GNB0", "Guiné Portuguesa", P, 1946, 1973, ["GNB"]],
  ["CPV0", "Cabo Verde (Portugal)", P, 1946, 1974, ["CPV"]],
  ["CPV1", null, "h:cv_old", 1975, 1991, ["CPV"]],
  ["STP0", "São Tomé e Príncipe (Portugal)", P, 1946, 1974, ["STP"]],
  ["CMR0", "Camarões (França)", F, 1946, 1959, ["CMR"]],
  ["CMR60", null, "h:cm60", 1960, 1960, ["CMR"]],
  ["CMR61", null, "h:cm61", 1961, 1974, ["CMR"]], // uma estrela só desde 20/mai/1975
  ["TCD0", "Chade (França)", F, 1946, 1959, ["TCD"]],
  ["CAF0", "Ubangui-Chari (França)", F, 1946, 1959, ["CAF"]],
  ["COG0", "Congo Francês", F, 1946, 1959, ["COG"]],
  ["COG60", null, "x:cg", 1960, 1969, ["COG"]],
  ["COG1", null, "h:cg_old", 1970, 1990, ["COG"]],
  ["GAB0", "Gabão (França)", F, 1946, 1959, ["GAB"]],
  ["GNQ0", "Guiné Espanhola", ES, 1946, 1967, ["GNQ"]],
  ["GNQ68", null, "h:gq68", 1968, 1968, ["GNQ"]], // 12/out/1968: sem o brasão
  ["GNQ73", null, "h:gq73", 1973, 1978, ["GNQ"]], // emblema de Macías Nguema (1972/73–21/ago/1979; fontes divergem no início)
  ["COD0", "Congo Belga", BE, 1946, 1959, ["COD"]],
  ["COD60", "Congo-Léopoldville", "h:cd97", 1960, 1962, ["COD"]],
  ["COD63", "Congo-Léopoldville", "h:cd63", 1963, 1970, ["COD"]],
  ["COD1", "Zaire", "h:zaire", 1971, 1996, ["COD"]],
  ["COD2", null, "h:cd97", 1997, 2005, ["COD"]],
  ["RUR", "Ruanda-Urundi (Bélgica)", BE, 1946, 1961, ["RWA", "BDI"], [29.9, -2.6]],
  ["BDI62", "Reino do Burundi", "h:bi62", 1962, 1965, ["BDI"]], // tambor karyenda e sorgo (FOTW; simplificada)
  ["BDI66", null, "h:bi66", 1966, 1966, ["BDI"]], // só o sorgo desde set/1966 // monarquia abolida em nov/1966; bandeira atual desde 28/jun/1967
  ["RWA1", null, "h:rw_old", 1962, 2000, ["RWA"]],
  ["AGO0", "Angola (Portugal)", P, 1946, 1974, ["AGO"]],
  ["MOZ0", "Moçambique (Portugal)", P, 1946, 1974, ["MOZ"]],
  ["MOZ75", null, "h:mz75", 1975, 1982, ["MOZ"]], // bandeira atual desde 1/mai/1983
  ["NRH", "Rodésia do Norte (britânica)", G, 1946, 1952, ["ZMB"]],
  ["NYA", "Niassalândia (britânica)", G, 1946, 1952, ["MWI"]],
  ["SRH", "Rodésia do Sul (britânica)", "h:brit_blue", 1946, 1952, ["ZWE"]],
  ["FRN", "Federação da Rodésia e Niassalândia", "h:brit_blue", 1953, 1963, ["ZMB", "ZWE", "MWI"], [28, -14]],
  ["SRH64", "Rodésia do Sul (britânica)", "h:rh64", 1964, 1964, ["ZWE"]],
  ["ZWE0", "Rodésia", "h:rh64", 1965, 1967, ["ZWE"]],
  ["ZWE1", "Rodésia", "h:rhodesia", 1968, 1978, ["ZWE"]], // verde-branco-verde desde 11/nov/1968
  ["ZWE2", "Rodésia do Sul (adm. britânica)", G, 1979, 1979, ["ZWE"]],
  ["MWI1", null, "h:mw10", 2010, 2011, ["MWI"]],
  ["BWA0", "Bechuanalândia (britânica)", G, 1946, 1965, ["BWA"]],
  ["LSO0", "Basutolândia (britânica)", G, 1946, 1965, ["LSO"]],
  ["LSO1", null, "h:ls66", 1966, 1986, ["LSO"]],
  ["LSO2", null, "h:ls87", 1987, 2005, ["LSO"]],
  ["SWZ0", "Suazilândia (britânica)", G, 1946, 1967, ["SWZ"]],
  ["SWZ1", "Suazilândia", "x:sz", 1968, 2017, ["SWZ"]],
  ["SWA", "Sudoeste Africano (adm. sul-africana)", "h:za_old", 1946, 1989, ["NAM"]],
  ["ZAF1", null, "h:za_old", 1946, 1993, ["ZAF"]],
  ["MDG0", "Madagascar (França)", F, 1946, 1959, ["MDG"]],
  ["COM0", "Comores (França)", F, 1946, 1974, ["COM"]],
  // Comores: bandeira de 1975–1978 (Ali Soilih) sem descrição completa no Wikipedia, fica sem bandeira
  ["COM1", null, "h:km75", 1975, 1977, ["COM"]], // Ali Soilih (FOTW km_1975)
  ["COM78", null, "h:km78", 1978, 1991, ["COM"]],
  ["COM92", null, "h:km92", 1992, 1995, ["COM"]],
  ["COM96", null, "h:km96", 1996, 2000, ["COM"]], // bandeira atual desde 23/dez/2001
  ["MUS0", "Maurício (britânico)", G, 1946, 1967, ["MUS"]],
  ["SYC0", "Seychelles (britânicas)", "h:brit_blue", 1946, 1975, ["SYC"]],
  ["SYC76", null, "h:syc76", 1976, 1976, ["SYC"]],
  ["SYC1", null, "h:syc77", 1977, 1995, ["SYC"]],
  ["TGK", "Tanganica (britânica)", G, 1946, 1960, ["TZA"]],
  ["TGK61", "Tanganica", "h:tg61", 1961, 1963, ["TZA"]],
  ["ZNZ0", "Zanzibar (protetorado britânico)", "h:zanzibar", 1946, 1962, ["TZA~Z"]],
  ["ZNZ63", "Zanzibar", "h:zanzibar", 1963, 1963, ["TZA~Z"]],
  ["KEN0", "Quênia (britânico)", G, 1946, 1962, ["KEN"]],
  ["UGA0", "Uganda (britânica)", G, 1946, 1961, ["UGA"]],
  ["BSOM", "Somalilândia Britânica", G, 1946, 1959, ["SOM~N"]],
  ["SOMADM", "Somália (adm. britânica)", G, 1946, 1949, ["SOM"]],
  ["SOMIT", "Somália Italiana (tutela da ONU)", "x:it", 1950, 1959, ["SOM"]],
  ["ERI0", "Eritreia (adm. britânica)", G, 1946, 1951, ["ERI"]],
  ["ETHE", "Império da Etiópia", "h:eth_emp", 1946, 1951, ["ETH"]],
  ["ETHE2", "Império da Etiópia", "h:eth_emp", 1952, 1974, ["ETH", "ERI"], [39.5, 9.5]],
  ["ETH1", "Etiópia", "h:eth_plain", 1975, 1986, ["ETH", "ERI"], [39.5, 9.5]],
  ["ETH2", "Etiópia", "h:eth_87", 1987, 1990, ["ETH", "ERI"], [39.5, 9.5]],
  ["ETH3", "Etiópia", "h:eth_plain", 1991, 1992, ["ETH", "ERI"], [39.5, 9.5]],
  ["ETH4", "Etiópia", "h:eth_plain", 1993, 1995, ["ETH"]],
  ["DJI0", "Somalilândia Francesa", F, 1946, 1966, ["DJI"]],
  ["DJI1", "Território Francês dos Afars e Issas", F, 1967, 1976, ["DJI"]],
  ["SDNAE", "Sudão Anglo-Egípcio", G, 1946, 1955, ["SDN", "SSD"], [30, 12]],
  ["SDN56", "Sudão", "h:sd56", 1956, 1969, ["SDN", "SSD"], [30, 12]],
  ["SDN1", "Sudão", "x:sd", 1970, 2010, ["SDN", "SSD"], [30, 12]],
  // ---------------- Americas
  ["NFL", "Domínio da Terra Nova", G, 1946, 1948, ["CAN~NL"]],
  ["CANR", null, "h:ca_red", 1946, 1964, ["CAN"]],
  ["JAM0", "Jamaica (britânica)", G, 1946, 1961, ["JAM"]],
  ["TTO0", "Trinidad e Tobago (britânicos)", G, 1946, 1961, ["TTO"]],
  ["BRB0", "Barbados (britânico)", G, 1946, 1965, ["BRB"]],
  ["GUY0", "Guiana Britânica", G, 1946, 1965, ["GUY"]],
  ["BHS0", "Bahamas (britânicas)", G, 1946, 1972, ["BHS"]],
  ["GRD0", "Granada (britânica)", G, 1946, 1973, ["GRD"]],
  ["DMA1", "Dominica (britânica)", "h:brit_blue", 1946, 1977, ["DMA"]],
  ["LCA0", "Santa Lúcia (britânica)", "h:brit_blue", 1946, 1966, ["LCA"]],
  ["LCA1", "Santa Lúcia (britânica)", "h:lc67", 1967, 1978, ["LCA"]], // 1/mar/1967: triângulo amarelo menor; aumentado em 22/fev/1979
  ["VCT1", "São Vicente (britânico)", "h:vct_old", 1946, 1978, ["VCT"]],
  ["VCT2", null, "h:vct_old", 1979, 1984, ["VCT"]],
  ["ATG0", "Antígua (britânica)", "h:brit_blue", 1946, 1966, ["ATG"]],
  ["ATG1", "Antígua (britânica)", "x:ag", 1967, 1980, ["ATG"]], // bandeira atual desde 27/fev/1967
  ["KNA1", "São Cristóvão-Névis-Anguila (britânico)", "h:kna_old", 1946, 1979, ["KNA", "AIA"]],
  ["KNA2", "São Cristóvão e Névis (Estado Associado)", "h:kna_old", 1980, 1982, ["KNA"]],
  ["BLZ1", "Honduras Britânica", "h:brit_blue", 1946, 1980, ["BLZ"]],
  ["SUR0", "Guiana Holandesa", NL, 1946, 1974, ["SUR"]],
  ["ANT0", "Curaçao e dependências (Holanda)", NL, 1946, 1953, ["CUW", "SXM", "BES", "ABW"], [-68.9, 12.2]],
  ["ANT1", "Antilhas Neerlandesas", "h:an6", 1954, 1985, ["CUW", "SXM", "BES", "ABW"], [-68.9, 12.2]],
  ["ANT2", "Antilhas Neerlandesas", "h:an5", 1986, 2009, ["CUW", "SXM", "BES"], [-68.9, 12.2]],
  ["GLP1", "Guadalupe", "x:gp", 1946, 2006, ["GLP", "MAF", "BLM"]],
  ["PCZ", "Zona do Canal do Panamá (EUA)", "h:us48", 1946, 1958, ["PAN~CZ"], [-79.7, 9.1]],
  ["PCZ59", "Zona do Canal do Panamá (EUA)", "h:us49", 1959, 1959, ["PAN~CZ"], [-79.7, 9.1]],
  ["PCZ60", "Zona do Canal do Panamá (EUA)", "x:us", 1960, 1978, ["PAN~CZ"], [-79.7, 9.1]],
  // EUA: 48 estrelas até 3/jul/1959, 49 até 3/jul/1960; Brasil: 21 estrelas até 1960, 22 até 1968, 23 até 1992; Espanha: águia até 1981
  ["USA48", null, "h:us48", 1946, 1958, ["USA"]],
  ["USA49", null, "h:us49", 1959, 1959, ["USA"]],
  ["HND26", null, "h:hn26", 2026, 2026, ["HND"]], // volta ao azul-marinho em 27/jan/2026 (turquesa de 1949 a 2025)
  ["BRA21", null, "h:br21", 1946, 1959, ["BRA"]],
  ["BRA22", null, "h:br22", 1960, 1967, ["BRA"]],
  ["BRA23", null, "h:br23", 1968, 1991, ["BRA"]],
  ["HTI1", null, "h:ht_old", 1964, 1985, ["HTI"]],
  ["VEN1", null, "h:ve7", 1946, 2005, ["VEN"]],
  // ---------------- Oceania
  ["TTPI", "Território Fiduciário das Ilhas do Pacífico", "h:ttpi", 1946, 1985, ["FSM", "MHL", "PLW", "MNP"], [152, 8]],
  ["PLW86", "Palau (sob tutela dos EUA)", "x:pw", 1986, 1993, ["PLW"]],
  ["PNG0", "Papua e Nova Guiné (Austrália)", "x:au", 1946, 1974, ["PNG"]],
  // Ilhas Cook: bandeira da Nova Zelândia; autogoverno em livre associação desde 1965; bandeira verde hasteada em 24/jan/1974; atual desde 4/ago/1979
  ["COK0", "Ilhas Cook", "x:nz", 1946, 1964, ["COK"], null, "Nova Zelândia"],
  ["COK65", "Ilhas Cook", "x:nz", 1965, 1973, ["COK"], null, "associado à Nova Zelândia"],
  ["COK74", "Ilhas Cook", "h:ck73", 1974, 1978, ["COK"], null, "associado à Nova Zelândia"],
  // Niue: bandeira anterior a 1975 não descrita no Wikipedia; autogoverno desde 1974
  ["NIU0", "Niue", "blank", 1946, 1973, ["NIU"], null, "Nova Zelândia"],
  ["NIU74", "Niue", "blank", 1974, 1974, ["NIU"], null, "associado à Nova Zelândia"],
  ["WSM0", "Samoa Ocidental (tutela da Nova Zelândia)", "x:nz", 1946, 1961, ["WSM"]],
  ["WSM1", "Samoa Ocidental", "x:ws", 1962, 1996, ["WSM"]],
  ["NRU0", "Nauru (tutela australiana)", "x:au", 1946, 1967, ["NRU"]],
  ["FJI0", "Fiji (britânica)", "h:brit_blue", 1946, 1969, ["FJI"]],
  ["TON0", "Tonga (protetorado britânico)", "x:to", 1946, 1969, ["TON"]],
  ["GEIC", "Ilhas Gilbert e Ellice (britânicas)", "h:brit_blue", 1946, 1974, ["KIR", "TUV"], [173, 1.4]],
  ["TUV1", "Tuvalu (colônia britânica)", "h:brit_blue", 1975, 1977, ["TUV"]],
  ["TUV95", null, "h:tv95", 1995, 1996, ["TUV"]], // bandeira de 22/dez/1995 até 11/abr/1997
  ["KIR1", "Ilhas Gilbert (colônia britânica)", "h:brit_blue", 1975, 1978, ["KIR"]],
  ["SLB1", "Ilhas Salomão (britânicas)", "h:brit_blue", 1946, 1977, ["SLB"]],
  ["VUT1", "Novas Hébridas", "h:nh", 1946, 1979, ["VUT"]],
];
