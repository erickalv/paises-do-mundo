// Correções da comparação com o atlas (historical-basemaps) e a Cliopatria: ver docs/comparacao-atlas.md.
// Eventos do mapa de 1900 (anos 700–1912; a régua abre em OPEN_FROM), somados ao fim de EVENTS[1900]: no mesmo ano vencem os anteriores.
// Unidades novas (chaves "UA ...", etc.) vêm de hist-overrides.json. Antes de 849 nada muda: as chaves novas
// voltam para a unidade de onde saíram.
import { SA_NATIVES } from "./hist-sa.mjs";
import { NA_NATIVES } from "./hist-na.mjs";
import { AU_NATIVES } from "./hist-au.mjs";
import { HB_GAPS } from "./hist-gaps.mjs";
import { CLIO_GAPS } from "./hist-clio.mjs";
import { SA_LOWLAND, SA_LOWLAND_BASE } from "./hist-sa-lowland.mjs";
import { readFileSync } from "node:fs";
const perYear = (y0, y1, e) => Array.from({ length: y1 - y0 + 1 }, (_, i) => ({ y: y0 + i, y1: y0 + i, ...e }));
const named = (y0, y1, key, name, flag = "blank") => perYear(y0, y1, { r: { [key]: name }, f: { [key]: flag }, o: { [key]: null } });
const join = (y0, y1, root, ...keys) => perYear(y0, y1, { m: [null, null, [root, ...keys]] });

// Leste e sul da Ucrânia, que o mapa de 1900 põe na chave "Russian Empire" (e por isso aparecia como Rostov,
// Vladimir, Moscou e Czarado desde 850). Fontes (en.wikipedia): Wild Fields; Sloboda Ukraine; Kharkiv (fundada em 1654,
// voivoda de Moscou); Zaporozhian Sich (Kiev Voivodeship 1583–1657; condomínio russo-polonês desde Andrusovo, 1667;
// Oleshky, sob a Crimeia, 1711–1734; protetorado russo e Nova Sich 1734–1775); Bakhmut Province (1719); New Serbia (1752);
// Treaty of Küçük Kaynarca (1774: Kinburn e a foz do Dniepre, com Kherson); Cossack Hetmanate (hetmanato abolido em 1764).
const STEPPE = "Campos Selvagens (estepe)";
const UA = [
  // antes de 849: como era (dentro de "Russian Empire")
  ...join(-3100, 848, "Russian Empire", "UA Sumy", "UA Kharkiv", "UA Donbas", "UA Zaporozhia", "UA Kirovohrad", "UA Kherson"),
  // Sumy (Putyvl, Severia) acompanha Chernihiv
  ...join(849, 1912, "Chernihiv", "UA Sumy"),
  // Kharkiv: estepe até 1361; Lituânia depois de Águas Azuis (1362) até Vorskla (1399); Campos Selvagens; Czarado desde 1654
  ...join(849, 1361, "Crimea", "UA Kharkiv"),
  ...join(1362, 1399, "Hetmanate L", "UA Kharkiv"),
  ...named(1400, 1653, "UA Kharkiv", STEPPE),
  ...join(1654, 1912, "Russian Empire", "UA Kharkiv"),
  // Donbas: estepe até a Grande Horda; Campos Selvagens; província de Bakhmut (1719)
  ...join(849, 1434, "Crimea", "UA Donbas"),
  ...named(1435, 1718, "UA Donbas", STEPPE),
  ...join(1719, 1912, "Russian Empire", "UA Donbas"),
  // Zaporíjia (Dnipro e Zaporíjia) e Kirovohrad
  ...join(849, 1361, "Crimea", "UA Zaporozhia", "UA Kirovohrad"),
  ...join(1362, 1399, "Hetmanate L", "UA Zaporozhia", "UA Kirovohrad"),
  ...perYear(1400, 1582, { r: { "UA Zaporozhia": STEPPE }, f: { "UA Zaporozhia": "blank" }, o: { "UA Zaporozhia": null }, m: [null, null, ["UA Zaporozhia", "UA Kirovohrad"]] }),
  ...join(1583, 1666, "Hetmanate L", "UA Zaporozhia", "UA Kirovohrad"),
  ...perYear(1667, 1710, { r: { "UA Zaporozhia": "Sich de Zaporíjia (condomínio russo-polonês)" }, f: { "UA Zaporozhia": "blank" }, o: { "UA Zaporozhia": null }, m: [null, null, ["UA Zaporozhia", "UA Kirovohrad"]] }),
  ...perYear(1711, 1733, { r: { "UA Zaporozhia": "Sich de Zaporíjia (sob proteção do Canato da Crimeia)" }, f: { "UA Zaporozhia": "blank" }, o: { "UA Zaporozhia": null }, m: [null, null, ["UA Zaporozhia", "UA Kirovohrad"]] }),
  ...perYear(1734, 1751, { r: { "UA Zaporozhia": "Sich de Zaporíjia (protetorado russo)" }, f: { "UA Zaporozhia": "blank" }, o: { "UA Zaporozhia": null }, m: [null, null, ["UA Zaporozhia", "UA Kirovohrad"]] }),
  ...named(1752, 1774, "UA Zaporozhia", "Sich de Zaporíjia (protetorado russo)"),
  ...join(1752, 1912, "Russian Empire", "UA Kirovohrad"), // Nova Sérvia, 1752
  ...join(1775, 1912, "Russian Empire", "UA Zaporozhia"), // Sich destruída em jun/1775
  // Kherson e Mykolaiv: estepe com o Yedisan; Canato da Crimeia; Rússia desde Küçük Kaynarca (1774)
  ...join(849, 1440, "Yedisan", "UA Kherson"),
  ...join(1441, 1773, "Crimea", "UA Kherson"),
  ...join(1774, 1912, "Russian Empire", "UA Kherson"),
  // Hetmanato da margem esquerda (com Chernihiv): autonomia sob o czar de Andrusovo (1667) até a abolição do hetmanato (1764)
  ...perYear(1667, 1764, { m: ["Hetmanato Cossaco (sob suserania russa)", "blank", ["Hetmanate L", "Chernihiv"]], o: { "Hetmanate L": null } }),
];

// Baluchistão (Kalat, Quetta), que o mapa de 1900 põe na chave "British Raj" e por isso aparecia como Sultanato de Délhi,
// Império Mogol (até 1802), Companhia Britânica (1803–1857) e Índia Britânica (1858–1875). Fontes (en.wikipedia):
// History of Balochistan (domínio árabe até o fim do séc. X; gaznévidas e gúridas; Délhi só brevemente com Iltutmish;
// arghúnidas; safávidas 1556–1595; mogóis 1595–1638; Nader Xá 1740; durranis); Khanate of Kalat ("Since 1748, Kalat was a
// vassal state of Durrani Empire"; aliança subsidiária com a Índia Britânica pelo Tratado de Kalat, 1876); Mehrab Khan II of Kalat.
const BAL = "PK Balochistan";
const BALO = [
  ...join(-303, 848, "British Raj", BAL),
  ...named(849, 976, BAL, "Baluchistão (Turan e Makran, sob o Califado Abássida)"),
  ...named(977, 1185, BAL, "Baluchistão (Império Gaznévida)"),
  ...named(1186, 1215, BAL, "Baluchistão (Império Gúrida)"),
  ...named(1216, 1469, BAL, "Baluchistão (chefes balúchis e brahuis; incursões mongóis e timúridas)"),
  ...named(1470, 1521, BAL, "Baluchistão (dinastia Arghun)"),
  ...named(1522, 1555, BAL, "Baluchistão (chefes balúchis e brahuis)"),
  ...named(1556, 1594, BAL, "Baluchistão (Império Safávida)"),
  ...join(1595, 1637, "British Raj", BAL),
  ...named(1638, 1665, BAL, "Baluchistão (Império Safávida)"),
  ...named(1666, 1739, BAL, "Canato de Kalat"),
  ...named(1740, 1747, BAL, "Canato de Kalat (vassalo de Nader Xá)"),
  ...named(1748, 1817, BAL, "Canato de Kalat (vassalo do Império Durrani)"),
  ...named(1818, 1875, BAL, "Canato de Kalat"),
  ...perYear(1876, 1912, { r: { [BAL]: "Canato de Kalat (aliança subsidiária britânica)" }, f: { [BAL]: "blank" }, o: { [BAL]: "Reino Unido" } }),
];

// Ladakh, que o mapa de 1900 põe na chave "Kashmir" (Sultanato da Caxemira, mogóis, durranis). Fontes (en.wikipedia):
// Kingdom of Maryul (fundado c. 930); Namgyal dynasty of Ladakh (desde 1460); History of Ladakh e Dogra invasion of Ladakh
// (invasão de Zorawar Singh, vassalo dos sikhs, em 1834–1835); Jammu and Kashmir (princely state) (Ladakh incluído, 1846).
const LAD = "IN Ladakh";
const LADAKH = [
  ...join(-3100, 848, "Kashmir", LAD),
  ...join(849, 929, "Tibet", LAD),
  ...named(930, 1459, LAD, "Reino de Maryul (Ladakh)"),
  ...named(1460, 1834, LAD, "Reino de Ladakh (dinastia Namgyal)"),
  ...join(1835, 1912, "Kashmir", LAD),
];

// Alxa (oeste da Mongólia Interior), que aparecia como Liao e Jin no tempo do Xia Ocidental. Fontes (en.wikipedia): Western Xia
// (Hexi e Ordos); Khara-Khoto (cidade tangute no Alxa); a Cliopatria e o atlas põem o Alxa no Xia Ocidental.
const ALXA = [
  ...join(-3100, 1031, "CN Inner Mongolia", "CN Alxa"),
  ...join(1032, 1233, "CN Shaanxi", "CN Alxa"),
  ...join(1234, 1912, "CN Inner Mongolia", "CN Alxa"),
];

// Rajastão: os maratas ocupam Ajmer em 1752 (Ajmer Subah) e os reinos rajputes pagam tributo a eles até os tratados com os
// britânicos de 1817–1818; o nosso mapa mostrava Império Mogol até 1802 e Companhia Britânica desde 1803.
const RAJ = [
  ...named(1752, 1817, "IN Rajputana", "Reinos rajputes (tributários dos maratas)"),
  ...join(1818, 1912, "British Raj", "IN Rajputana"),
];

// Kumaon e Garhwal (Uttarakhand), que estavam na chave "British Raj" (Império Mogol até 1802). Fontes (en.wikipedia):
// Chand dynasty (Kumaon; conquista gurkha em 1790); Garhwal kingdom (conquista gurkha em 1804; Tratado de Sugauli, 1815–1816);
// Decline of the Mughal Empire (em 1760 o poder marata cobre boa parte do antigo território mogol).
const UK = "IN Uttarakhand";
// Antes de 1760 (Sultanato de Délhi e Império Mogol no mapa): Katyuri dynasty (700–1065; capital em Baijnath desde 850;
// "fragmented into numerous principalities by the 12th century"); Chand dynasty (Kumaon desde o início do séc. XI até 1790;
// "the first and the last attack by Muslim rulers" foi o dos rohillas em 1744); Garhwal Kingdom (Ajay Pal une os principados em 1358).
// Nenhuma das fontes traz domínio de Délhi; o tributo aos mogóis só aparece no infobox de Garhwal (1655), então fica fora do nome.
const UTTAR = [
  ...join(-3100, 848, "British Raj", UK),
  ...named(849, 1064, UK, "Reino Katyuri"),
  ...named(1065, 1357, UK, "Kumaon (dinastia Chand) e principados de Garhwal"),
  ...named(1358, 1789, UK, "Reinos de Garhwal e Kumaon"),
  ...named(1790, 1803, UK, "Garhwal e Kumaon (Kumaon conquistado pelos gurkhas em 1790)"),
  ...join(1804, 1815, "Nepal", UK),
  ...join(1816, 1912, "British Raj", UK),
];


// Anjou, Maine e Touraine (FR Anjou) e Poitou com Aunis (FR Poitou), que apareciam como Reino da França no tempo dos Plantagenetas.
// Fontes (en.wikipedia): Angevin Empire (Henrique herda Anjou, Touraine e Maine em set/1151; casa com Leonor em 1152; rei da
// Inglaterra em 25/out/1154); County of Anjou (Filipe Augusto confisca as terras de João em 1202; "in 1203 assisted Philip
// Augustus in subduing the whole of Anjou"); Siege of La Rochelle (1224) (Poitou sob os Plantagenetas desde 1152; Luís VIII toma
// Niort em 5/jul e La Rochelle em 3/ago/1224: "only Gascony remained under Plantagenet rule"). Angoumois e Limousin ficam como
// estavam (sem data de passagem nas fontes lidas).
const ANJ = "FR Anjou", POI = "FR Poitou";
const own = (y0, y1, key, name) => perYear(y0, y1, { r: { [key]: name }, f: { [key]: "h:england" }, o: { [key]: "Reino da Inglaterra" } });
const ANGEVIN = [
  ...join(-3100, 1150, "France", ANJ),
  ...named(1151, 1153, ANJ, "Condado de Anjou (Henrique Plantageneta)"),
  ...own(1154, 1202, ANJ, "Anjou, Maine e Touraine (Inglaterra)"),
  ...join(1203, 1912, "France", ANJ),
  ...join(768, 1151, "France", POI),
  // Aquitânia (Odo, Hunaldo, Waifer) até 768 e Septimânia até 759: chaves tiradas de France (hist-early.mjs cuida de antes)
  ...join(768, 1912, "France", "FR Aquitaine"),
  ...join(759, 1912, "France", "FR Septimania"),
  // Reino dos Burgúndios (Lyon, Vienne, Genebra, Besançon) até a conquista franca de 534; Galícia sueva até 585 (hist-early.mjs)
  ...join(534, 1912, "France", "FR Burgundy"),
  ...join(585, 1912, "Spain", "ES Galicia"),
  ...named(1152, 1153, POI, "Condado de Poitou (Leonor e Henrique Plantageneta)"),
  ...own(1154, 1223, POI, "Poitou (Inglaterra)"),
  ...join(1224, 1912, "France", POI),
];

// Chade, que o mapa de 1900 põe na chave "French Congo" (sem nome até 1879 e Congo Francês desde 1880). Fontes (en.wikipedia):
// Kanem–Bornu Empire ("around the year 1380, the Bilala were able to oust the Sayfawa from power in Kanem"; Kanem "reconquered by
// ... Idris III Katagarmabe in the early 1500s", com os bilalas como vassalos); Sultanate of Bagirmi ("Founded in 1522"; conquistado
// pelo Wadai em 1805; "In 1893, warlord Rabih az-Zubayr conquered Baguirmi"; protetorado francês em 1897; colônia em 1902);
// Wadai Sultanate (1635; "in 1909 they took Abéché"); Rabih War (Kousséri, 22/abr/1900, abre a colonização do Chade).
// Sem data nas fontes lidas: fim do domínio bilala em Kanem (o Wadai os expulsa c. 1630, só em resumo), ocupação francesa do
// norte (Borkou, Ennedi, Tibesti) e do sul antes de 1900: essas terras ficam sem nome.
const TDK = "TD Kanem", TDB = "TD Bagirmi", TDW = "TD Wadai", TDN = "TD North", TDS = "TD South";
const unnamed = (y0, y1, ...keys) => perYear(y0, y1, { r: { [TDS]: null }, f: { [TDS]: "blank" }, o: { [TDS]: null }, m: [null, null, [TDS, ...keys]] });
const CHAD = [
  ...join(-3100, 848, "French Congo", TDK, TDB, TDW, TDN, TDS),
  ...named(849, 1379, TDK, "Império de Kanem"),
  ...named(1380, 1499, TDK, "Kanem (dinastia bilala)"),
  ...named(1500, 1629, TDK, "Kanem (bilalas, vassalos de Bornu)"),
  ...unnamed(849, 1521, TDB, TDW, TDN),
  ...named(1522, 1804, TDB, "Sultanato de Bagirmi"),
  ...named(1805, 1892, TDB, "Sultanato de Bagirmi (tributário do Wadai)"),
  ...named(1893, 1896, TDB, "Bagirmi (domínio de Rabih)"),
  ...perYear(1897, 1901, { r: { [TDB]: "Sultanato de Bagirmi (protetorado francês)" }, f: { [TDB]: "blank" }, o: { [TDB]: "França" } }),
  ...unnamed(1522, 1634, TDW, TDN),
  ...named(1635, 1908, TDW, "Sultanato de Wadai"),
  ...unnamed(1630, 1899, TDK, TDN),
  ...unnamed(1635, 1899, TDN),
  ...perYear(1900, 1912, { r: { [TDN]: null }, f: { [TDN]: "blank" }, o: { [TDN]: null } }), // norte ainda sem ocupação francesa
  ...join(1900, 1912, "French Congo", TDK, TDS),
  ...join(1902, 1912, "French Congo", TDB),
  ...join(1909, 1912, "French Congo", TDW),
];

// Punjab indiano (IN-PB e Chandigarh), que ficava na chave "British Raj" (Império Mogol até 1802, Companhia Britânica desde 1803).
// Fontes (en.wikipedia): Lahore Subah ("the subah of Lahore was now annexed by the Afghans", 1752; "By 1765, Ahmad Shah had lost
// Lahore to a triumvirate of Sikh sardars"); Sikh Empire (Lahore em 7/jul/1799; Amritsar em 1802); Cis-Sutlej states (Patiala,
// Nabha, Jind, Ludhiana; protetorado britânico em 1809; Doab de Jalandhar anexado em 9/mar/1846); Treaty of Amritsar (1809).
// A maior parte do estado fica ao sul do Sutlej (Malwa); Amritsar e Jalandhar, no Império Sikh de 1802 a 1846/1849, não dão para
// separar no nível de província.
const PB = "IN Punjab";
const PUNJAB = [
  ...join(-316, 1751, "British Raj", PB),
  ...join(1752, 1798, "Punjab", PB),
  ...named(1799, 1808, PB, "Estados sikhs de Malwa"),
  ...join(1809, 1912, "British Raj", PB),
];


// Povos nativos da América do Sul (mapa de 1492 do historical-basemaps, recortados por gen-natives.py): aparecem de 1400 a
// 1599 só onde o nosso mapa tinha nome genérico ("povos indígenas", "Reino de Cusco e outros povos") ou o Inca fora da área
// inca do mapa de 1530; na Pampa, Patagônia, Araucanía e Uruguai seguem indígenas até a conquista (anos e fontes em
// gen-natives.py); América do Norte do mapa de 1600, de 1400 a 1599, onde o nosso mapa não tem nome. Nos outros anos cada
// pedaço volta à unidade de onde saiu. Austrália: nações aborígenes do mapa de 1700 até a colônia de cada estado.
// África e Ásia: Estados e povos do historical-basemaps onde o nosso mapa não tem nome (gen-hbgaps.py, anos em hbpol.py).
// Pedaços com o mesmo nome viram uma unidade só.
// pedaços gerados que não são povos: bandeira e dono (Território do Noroeste: licença britânica à Cia. da Baía de Hudson, 1821–1870)
const NAT_FLAG = { "Território do Noroeste (licença da Cia. da Baía de Hudson)": ["x:gb", "Reino Unido"] };
const LOWKEYS = new Set(SA_LOWLAND.map(([k]) => k));
const NATKEYS = new Set([...SA_NATIVES, ...NA_NATIVES, ...AU_NATIVES].map(([k]) => k));
// Roraima: o mapa de 1900 do historical-basemaps põe o norte de Roraima na Venezuela; Cliopatria e OHM (e a fronteira de
// 1859) o dão ao Brasil. Depois do forte de São Joaquim (1775) esses povos seguem o resto de Roraima ("Maranhao").
// Oeste do Rio Grande do Sul (Sete Povos das Missões e Campanha): espanhol até a conquista portuguesa de 1801 (Cliopatria e
// OHM; Guerra de 1801); a forma (hist-shapes/rs-espanhol-ate-1801.geojson) separa de cada povo a parte " | esp". O mapa de
// 1900 põe povos do noroeste gaúcho na Argentina: depois de 1737 ficam com o resto do estado.
const RS_ESP = new Set(["SA Charrúa | Rio Grande do Sul | BR-RS", "SA Mbya | Rio Grande do Sul | BR-RS", "SA Tekohá (Guarani) | Argentina | BR-RS",
  "SA Kaingang | Rio Grande do Sul | BR-RS", "SA Tekohá (Guarani) | Rio Grande do Sul | BR-RS", "SA Povos indígenas | Argentina | BR-RS"]);
const REPARENT = (key, y) => {
  if (key.endsWith(" | Venezuela | BR-RR") && y >= 1775) return "Maranhao";
  // issue #26: o polígono da Venezuela/Colômbia do mapa de 1900 entra no Pará e no Amazonas; portugueses no Marajó desde o séc. XVII,
  // no Solimões desde a expulsão das missões de Samuel Fritz (1709–1710), no médio Rio Negro desde Mariuá/Barcelos (1728)
  if (key.endsWith(" | Venezuela | BR-PA")) return "Maranhao";
  if (key.endsWith(" | Venezuela | BR-AM") && y >= 1728) return "Maranhao";
  if (key.endsWith(" | Colombia | BR-AM") && y >= 1710) return "Maranhao";
  const esp = key.endsWith(" | esp"), base = esp ? key.slice(0, -6) : key;
  if (esp && y >= 1737 && y <= 1800) return "Liga Federal";
  if (base.endsWith(" | Argentina | BR-RS") && y >= 1737) return "Rio Grande do Sul";
  return null;
};
// Guianas (issue #33): os povos do mapa de 1492 seguem até o ano anterior à primeira colônia que o nosso mapa já desenha
// (en.wikipedia: Kyk-Over-Al/Essequibo 1616, Willoughbyland/Suriname 1650, Cayenne 1643), não só até 1599; o resto de cada
// colônia sem povo do mapa de 1492 fica "Povos indígenas" até lá
const GUIANA_COL = { "British Guiana": 1616, "Dutch Guiana": 1650, "French Guiana": 1643 };
const guianaSpan = ([k, p, r]) => (GUIANA_COL[p] && r.length && r[r.length - 1][1] === 1599 ? [k, p, [...r.slice(0, -1), [r[r.length - 1][0], GUIANA_COL[p] - 1, r[r.length - 1][2]]]] : [k, p, r]);
const GUIANA = Object.entries(GUIANA_COL).flatMap(([k, y]) => perYear(-3100, y - 1, { r: { [k]: "Povos indígenas" }, f: { [k]: "blank" }, o: { [k]: null } }));
const NATIVES = [...SA_NATIVES.map(guianaSpan), ...SA_NATIVES.filter(([k]) => RS_ESP.has(k)).map(([k, p, r]) => [k + " | esp", p, r])];
// Médio Ob e Tom (Narym, Tomsk) de 1447 até a chegada russa: nem o Canato de Sibir (a Cliopatria o estende até aqui, mas a
// Wikipedia o põe no Tobol e no Irtysh, com a "Horda Malhada" como vizinha a leste) nem os oirates (historical-basemaps
// 1492–1529; eles viviam na Zungária e no Altai). Wikipedia: Khanate of Sibir, Piebald Horde (confederação de selkups e kets
// nas bacias do Ob e do Tom no séc. XVI). Issue #19. Chaves e anos sem nome tirados do build de 10/dez.
const SIB_NAME = "Selkups, kets e outros povos do Ob e do Tom";
const SIB_KEYS = [["CL k13 | HB c25 | RU Tomsk", [[1447, 1603]]], ["CL k13 | HB c27 | RU Tomsk", [[1447, 1603]]], ["CL k2 | HB c27 | RU Tomsk", [[1447, 1603]]], ["CL k2 | RU Tomsk", [[1447, 1603]]], ["CL k36 | HB c25 | RU Tomsk", [[1492, 1529], [1588, 1603]]], ["CL k36 | HB c27 | RU Tomsk", [[1492, 1529], [1588, 1603]]], ["CL k36 | HB c40 | RU Tomsk", [[1588, 1603]]], ["CL k62 | HB c27 | RU Tomsk", [[1447, 1603]]], ["CL k62 | RU Tomsk", [[1447, 1603]]], ["HB c27 | RU Tomsk", [[1447, 1603]]], ["HB c40 | RU Tomsk", [[1447, 1603]]], ["HB c51 | RU Tomsk", [[1447, 1603]]], ["HB c8 | RU Tomsk", [[1447, 1603]]], ["RU Tomsk", [[1447, 1603]]]];
// Sibéria depois dos Yuan (1375–1618, até o Czarado aparecer): a taiga (chaves-raiz RU Yenisei, RU Yakutia, RU Irkutsk e, até a chegada do Canato de
// Sibir, RU Tomsk) ficava sem nome quando a dinastia Yuan sai (1374, Cliopatria). historical-basemaps: "Siberians" em todos os mapas de 1300 a 1500;
// en.wikipedia ("Indigenous peoples of Siberia": evenques, iacutos, samoiedos, kets etc.): povos sem Estado. Nome genérico, fronteira aproximada.
const SIB_NAT = "Povos da Sibéria (evenques, iacutos, samoiedos e outros)";
const SIB_POST = [["RU Yenisei", 1375, 1618], ["RU Yakutia", 1375, 1618], ["RU Irkutsk", 1375, 1618], ["RU Tomsk", 1375, 1446]]
  .flatMap(([k, a, b]) => perYear(a, b, { r: { [k]: SIB_NAT }, f: { [k]: "blank" }, o: { [k]: null } }));
const SIB = [];
const inSib = (k, y) => y >= 1447 && y <= 1603 && SIB_KEYS.some(([kk, sp]) => kk === k && sp.some(([a, b]) => a <= y && y <= b));
for (let y = 1447; y <= 1603; y++) {
  const ks = SIB_KEYS.filter(([, sp]) => sp.some(([a, b]) => a <= y && y <= b)).map(([k]) => k);
  if (ks.length) SIB.push({ y, y1: y, m: [SIB_NAME, "blank", ks] });
}


// Turcomenistão (Merv, Ahal, Balkan): o hb de 1000 dá ao Império Gaznévida e o gerador estendeu até 1186, mas os seljúcidas tomaram
// Merv em 1037 (en.wikipedia "Merv"; Cliopatria: Seljuk desde 1037; OHM: Seljuk Empire 1037–1186). Depois da morte de Sanjar (1157),
// nômades turcomanos, gúridas (Merv, 1192) e corásmios (1204): sem nome até 1186 (1187 em diante: MERV, abaixo).
const TURK_KEYS = ["HB c23 | Merv", "HB c33 | Merv", "HB c33 | Ahal", "HB c126 | Balkan", "HB c140 | Balkan", "HB c225 | Ahal", "HB c316 | Merv"];
// Kanem: as células do hb ao sul e ao norte de "TD Kanem" (Bahr el Ghazal) tinham "Kanem-Bornu" só até 1278 e depois ficavam
// sem nome (OHM: Kanem–Bornu Empire até 1379); vão com TD Kanem nos anos em que ela tem nome (CHAD, acima)
const KANEM_CELLS = ["HB c157 | TD South", "HB c157 | TD North"];
// [chaves, de, até, nome (null = sem nome), chave à qual juntar]
const HB_FIX = [[TURK_KEYS, 1037, 1156, "Império Seljúcida"], [TURK_KEYS, 1157, 1186, null], [KANEM_CELLS, 849, 1629, "Império de Kanem", "TD Kanem"]];
const SAN = [];
const JN = []; // chaves CL: juntar à unidade de mesmo nome no fim do ano (buildEras, hist-old.mjs)
for (let y = -3100; y <= 1912; y++) {
  const byParent = new Map(), byName = new Map();
  for (const [key, parent, rng] of [...NATIVES, ...NA_NATIVES, ...AU_NATIVES, ...HB_GAPS, ...CLIO_GAPS]) {
    if (inSib(key, y)) continue; // ver SIB
    // povos nativos (SA/NA/AU): o primeiro trecho começa em 1400 (mapas de 1492/1600/1700); antes disso valem os mesmos povos,
    // para o mapa não mudar de 1399 para 1400 (pedido do Erick, 5/dez). Os Estados do mapa (astecas, incas etc.) não são desta camada.
    const first = rng[0], early = y < 1400 && NATKEYS.has(key.replace(/ \| esp$/, "")) && first[0] === 1400 ? first : null;
    // chaves CL (gen-cliogaps.py): o alvo gravado é a chave que tinha o mesmo nome no build em que o gerador rodou, e muda de
    // dono quando o mapa muda (ex.: "Império Mongol" na Ásia Central virou "Grão-Principado de Vladimir"); então só o nome vale:
    // o buildEras (hist-old.mjs) junta a chave, no fim de cada ano, à unidade que então tiver esse nome (evento jn)
    const fx = HB_FIX.find(([ks, a, b]) => a <= y && y <= b && ks.includes(key));
    const hit = fx ? (fx[3] ? [fx[1], fx[2], fx[3], fx[4]] : undefined) : early ?? rng.find(([a, b]) => a <= y && y <= b), name = hit?.[2], tgt = key.startsWith("CL ") ? undefined : hit?.[3];
    if (key.startsWith("CL ") && name) JN.push({ y, y1: y, jn: [key, name] });
    if (tgt) { if (!byParent.has(tgt)) byParent.set(tgt, []); byParent.get(tgt).push(key); } // same name as a unit of our map: join it
    else if (name) { if (!byName.has(name)) byName.set(name, []); byName.get(name).push(key); }
    else { const p = LOWKEYS.has(key.replace(/ \| esp$/, "")) && y < 1400 ? `SA fora do Inca | ${parent}` : REPARENT(key, y) ?? parent; if (!byParent.has(p)) byParent.set(p, []); byParent.get(p).push(key); } // povos fora da área inca: ver LOWLAND
  }
  for (const [parent, keys] of byParent) SAN.push({ y, y1: y, m: [null, null, [parent, ...keys]] });
  for (const [name, keys] of byName) SAN.push({ y, y1: y, r: { [keys[0]]: name }, f: { [keys[0]]: NAT_FLAG[name]?.[0] ?? "blank" }, o: { [keys[0]]: NAT_FLAG[name]?.[1] ?? null }, ...(keys.length > 1 ? { m: [null, null, keys] } : {}) });
}


// Condado Venaissino e Avinhão, enclave papal na Provença: papal desde 1274 (legado de Afonso de Poitiers, 1271), Avinhão
// comprada em 1348, ocupações francesas em 1663 e 1768–1774, anexado pela França em 14/set/1791 (Wikipedia: Comtat Venaissin).
// Forma: Cliopatria (hist-shapes/comtat-venaissin.geojson); OHM e Cliopatria mostram a fronteira, o mapa de 1900 não.
const PAPAL = "Estados Papais";
const COMTAT = [
  ...join(534, 1273, "France", "FR Comtat"), // antes com os Burgúndios (hist-early.mjs)
  ...perYear(1274, 1347, { r: { "FR Comtat": "Condado Venaissino (Estados Papais)" }, f: { "FR Comtat": "blank" }, o: { "FR Comtat": PAPAL } }),
  ...perYear(1348, 1790, { r: { "FR Comtat": "Avinhão e Condado Venaissino (Estados Papais)" }, f: { "FR Comtat": "blank" }, o: { "FR Comtat": PAPAL } }),
  ...[1663, 1768, 1769, 1770, 1771, 1772, 1773].flatMap((y) => perYear(y, y, { r: { "FR Comtat": "Avinhão e Condado Venaissino (ocupação francesa)" }, o: { "FR Comtat": "França" } })),
  ...join(1791, 1912, "France", "FR Comtat"),
];

// Reino de Strathclyde (Alt Clud): reino britônico no sudoeste da Escócia, independente até ser absorvido pelo reino de Alba
// por volta de 1018 (Wikipedia: Kingdom of Strathclyde; Batalha de Carham). Cliopatria dá o território 870–959 e OHM o
// reino separado da Escócia; o mapa-base o fundia na Escócia. Só a parte hoje escocesa (corte de "Scotland").
const STRATH = [
  ...join(-3100, 849, "Scotland", "GB Strathclyde"),
  ...perYear(850, 1018, { r: { "GB Strathclyde": "Reino de Strathclyde (Alt Clud)" }, f: { "GB Strathclyde": "blank" }, o: { "GB Strathclyde": null } }),
  ...join(1019, 1912, "Scotland", "GB Strathclyde"),
];

// Reinos galeses: Gwynedd, Powys, Seisyllwg (depois Deheubarth, 922) e Morgannwg, de fato separados no século IX–XI; o mapa-base os
// fundia em "Gales". Wikipedia: Kingdom of Gwynedd/Powys/Seisyllwg/Deheubarth/Morgannwg; Cliopatria (Seshat) os desenha com estas
// formas de 960, aproximadas para todo o período). Seisyllwg formado c. 872–878 (Cliopatria 878); Hywel Dda une Seisyllwg e Dyfed
// em Deheubarth (c. 920); Gruffydd ap Llywelyn de Gwynedd toma Powys em 1039/40 (Gwynedd e Powys juntas 1040–1055) e depois todo o
// Gales (1055–63, fica fora). A parte restante da chave "GB Wales" (sul e oeste) é Seisyllwg/Deheubarth. Antes de 878 e depois de 1055,
// as peças voltam à chave "GB Wales" (nomes antigos do mapa-base).
const WALES = [
  ...["GB Gwynedd", "GB Powys", "GB Morgannwg"].flatMap((k) => join(-3100, 877, "GB Wales", k)),
  ...["GB Gwynedd", "GB Powys", "GB Morgannwg"].flatMap((k) => join(1056, 1912, "GB Wales", k)),
  ...perYear(878, 1055, { r: { "GB Gwynedd": "Gales (reino de Gwynedd)", "GB Powys": "Gales (reino de Powys)", "GB Morgannwg": "Gales (reino de Morgannwg)" }, f: { "GB Gwynedd": "blank", "GB Powys": "blank", "GB Morgannwg": "blank" }, o: { "GB Gwynedd": null, "GB Powys": null, "GB Morgannwg": null } }),
  ...perYear(878, 921, { r: { "GB Wales": "Gales (reino de Seisyllwg)" } }),
  ...perYear(922, 1055, { r: { "GB Wales": "Gales (reino de Deheubarth)" } }),
  ...join(1040, 1055, "GB Gwynedd", "GB Powys"),
];

// Condado de Toulouse (990–1270): principado de fato independente do Languedoc, vassalo nominal do rei da França; cruzada albigense
// (1209–29), tratado de Paris/Meaux (1229): Raimundo VII mantém o condado, que passa a Afonso de Poitiers (1249) e é anexado em 1271
// (Wikipedia: County of Toulouse). Cliopatria (Seshat) e hb (Comté de Toulouse) o desenham; o mapa-base o fundia na França. Formas da
// Cliopatria: núcleo (1040–65) desde 990; com o acréscimo de Narbona, Rouergue e arredores desde 1066 (aproximação para todo o período).
const TOUL = [
  ...["FR Toulouse A", "FR Toulouse B"].flatMap((k) => [...join(-3100, 989, "France", k), ...join(1271, 1912, "France", k)]),
  ...join(-3100, 1065, "France", "FR Toulouse B"), // antes de 1066 o acréscimo ainda é França
  ...perYear(990, 1228, { r: { "FR Toulouse A": "Condado de Toulouse" }, f: { "FR Toulouse A": "blank" }, o: { "FR Toulouse A": null } }),
  ...perYear(1229, 1270, { r: { "FR Toulouse A": "Condado de Toulouse (vassalo da França)" }, f: { "FR Toulouse A": "blank" }, o: { "FR Toulouse A": "Reino da França" } }),
  ...join(1066, 1270, "FR Toulouse A", "FR Toulouse B"),
];

// Condado de Flandres (990–1383): feudo da França (oeste do Escalda) e do Império, sempre distinto do resto dos Países Baixos até a
// herança de Filipe, o Audaz (jan/1384; ver hist-old). Cliopatria (County of Flanders 1010–1259) e hb o desenham; forma de 1188–1259
// (Flandres sem Artois) para todo o período. As duas chaves (parte belga e parte francesa) voltam às suas raízes fora do período.
const FLAND = [
  ...join(-3100, 989, "Belgium", "BE Flandres"), ...join(1384, 1912, "Belgium", "BE Flandres"),
  ...join(-3100, 989, "French Flanders", "FR Flandres"), ...join(1384, 1912, "French Flanders", "FR Flandres"),
  ...perYear(990, 1383, { r: { "BE Flandres": "Condado de Flandres" }, f: { "BE Flandres": "blank" }, o: { "BE Flandres": null } }),
  ...join(990, 1383, "BE Flandres", "FR Flandres"),
];

// Reino de Sukhothai (c. 1238–1438): independente até ser vassalo de Ayutthaya (1378) e anexado em 1438 (Wikipedia: Sukhothai Kingdom).
// O mapa-base o deixava como "Sião central"/Ayutthaya. Cliopatria o desenha em 1241–1449; forma do núcleo (Sukhothai, Phitsanulok,
// Kamphaeng Phet, Tak: 1375–1421) para todo o período, sem as conquistas de Ramkhamhaeng (disputadas).
const SUKHO = [
  ...join(-3100, 1240, "Rattanakosin Kingdom", "TH Sukhothai"),
  ...perYear(1241, 1377, { r: { "TH Sukhothai": "Reino de Sukhothai" }, f: { "TH Sukhothai": "blank" }, o: { "TH Sukhothai": null } }),
  ...perYear(1378, 1437, { r: { "TH Sukhothai": "Reino de Sukhothai (vassalo de Ayutthaya)" }, f: { "TH Sukhothai": "blank" }, o: { "TH Sukhothai": "Reino de Ayutthaya (Sião)" } }),
  ...join(1438, 1912, "Rattanakosin Kingdom", "TH Sukhothai"),
];

// Baixa Borgonha / Reino da Provença (879–927): o reino de Bosão e Luís, o Cego incluía, além da Provença, o Viennois e o Lionês
// (Wikipedia: Kingdom of Provence; Lower Burgundy). Cliopatria (Lower Burgundy 911–21) e hb/OHM o desenham; o mapa-base deixava
// Lyon e Vienne na Frância Ocidental. Só a parte que ainda era "France" (o resto já é a chave "FR Provence"); junta-se a ela no período.
const BAIXABORG = [
  ...join(-3100, 878, "France", "FR Baixa Borgonha"),
  ...join(879, 927, "FR Provence", "FR Baixa Borgonha"),
  ...join(928, 1912, "France", "FR Baixa Borgonha"),
];

// Sul da Itália 831–1058: o mapa-base tinha uma peça só ("bizantinos e lombardos e Sicília muçulmana"). Emirado da Sicília (Palermo
// 831; Noto 1091, a ilha em conquista normanda desde 1061: aqui até a queda de Palermo, 1072), Principado de Benevento (774–1077) e
// Principado de Salerno (separado em 849), em formas da Cliopatria (Seshat); hb e OHM concordam (Duchy/Principality of Benevento,
// Salerno, Emirate of Sicily). Salerno: núcleo desde 849 e acréscimo (Lucânia, Cilento) só até 969, quando os bizantinos o tomam;
// o resto continua "Sul da Itália" (Catepanato bizantino, ducados de Nápoles, Gaeta e Amalfi). Antes de 831/849 e depois de 1058/1071
// as peças voltam à chave "Two Sicilies" (normandos desde 1059).
const SULITALIA = [
  ...join(-3100, 830, "Sicily", "IT Sicilia emirado"),
  ...join(1072, 1912, "Sicily", "IT Sicilia emirado"),
  ...perYear(831, 1071, { r: { "IT Sicilia emirado": "Emirado da Sicília" }, f: { "IT Sicilia emirado": "blank" }, o: { "IT Sicilia emirado": null } }),
  ...["IT Benevento", "IT Salerno A", "IT Salerno B"].flatMap((k) => [...join(-3100, 848, "Two Sicilies", k), ...join(1059, 1912, "Two Sicilies", k)]),
  ...join(970, 1058, "Two Sicilies", "IT Salerno B"),
  ...perYear(849, 1058, { r: { "IT Benevento": "Principado de Benevento", "IT Salerno A": "Principado de Salerno" }, f: { "IT Benevento": "blank", "IT Salerno A": "blank" }, o: { "IT Benevento": null, "IT Salerno A": null } }),
  ...join(849, 969, "IT Salerno A", "IT Salerno B"),
  ...perYear(831, 1058, { r: { "Two Sicilies": "Sul da Itália (bizantinos e ducados costeiros)" } }),
];

// León e Castela: Castela, condado de fato independente de León desde Fernán González (c. 930–970) até Fernando I (1035; Wikipedia: County of
// Castile), e os dois reinos separados de 1157 (morte de Afonso VII) até a união definitiva por Fernando III em 1230 (Wikipedia: Kingdom of
// Castile; Kingdom of León; Cliopatria os desenha separados). Forma da Cliopatria (Castela 1010 e 1188–1201); a chave "Spain" fica
// "Reino de Leão". Fora desses anos as peças voltam à chave "Spain" (nomes do mapa-base).
const LEON = [
  ...join(-3100, 960, "Spain", "ES Condado Castela"), ...join(1035, 1912, "Spain", "ES Condado Castela"),
  ...perYear(961, 1034, { r: { "ES Condado Castela": "Condado de Castela", "Spain": "Reino de Leão" }, f: { "ES Condado Castela": "blank" }, o: { "ES Condado Castela": null } }),
  ...join(-3100, 1156, "Spain", "ES Reino Castela"), ...join(1230, 1912, "Spain", "ES Reino Castela"),
  ...perYear(1157, 1229, { r: { "ES Reino Castela": "Reino de Castela", "Spain": "Reino de Leão" }, f: { "ES Reino Castela": "blank" }, o: { "ES Reino Castela": null } }),
];

// Reino da Borgonha (Arles): a Borgonha a leste do Saône foi reino independente de 933 (união da Alta e Baixa Borgonha por Rodolfo II)
// até a morte de Rodolfo III em 1032, quando passou ao Sacro Império (Wikipedia: Kingdom of Burgundy; Kingdom of Arles).
// Cliopatria e OHM mostram o reino; o mapa-base deixava essa parte como Frância Ocidental/França. Forma: Cliopatria (Arles 960).
// Fora desse intervalo a peça segue a chave "FR Burgundy" de que foi cortada.
const ARLES = [
  ...join(-3100, 932, "FR Burgundy", "FR Arles"),
  ...join(933, 1031, "Franche-Comte", "FR Arles"),
  ...join(1032, 1912, "FR Burgundy", "FR Arles"),
];

// Judicatos da Sardenha: Gallura, Arborea, Logudoro (Torres) e Cagliari, quatro Estados de fato independentes desde o século IX–X
// (Wikipedia: Judicates of Sardinia; Giudicato di Cagliari/Torres/Gallura/Arborea): o mapa-base os tratava como "Sardenha (juízes locais)".
// Cliopatria e OHM os desenham separados (formas da Cliopatria). Fim: Cagliari 1187 (Pisa), Gallura 1209, Logudoro 1259, Arborea 1374
// (depois a chave volta à Sardenha do mapa-base, com os nomes que ela já tinha).
const SARD_J = [["Gallura", 900, 1209, "Judicato de Gallura"], ["Arborea", 900, 1374, "Judicato de Arborea"], ["Logudoro", 900, 1259, "Judicato de Logudoro (Torres)"], ["Cagliari", 900, 1187, "Judicato de Cagliari"]];
const SARD = SARD_J.flatMap(([n, a, b, nome]) => {
  const k = "IT Sardenha " + n;
  return [...join(-3100, a - 1, "Italy", k), ...perYear(a, b, { r: { [k]: nome }, f: { [k]: "blank" }, o: { [k]: null } }), ...join(b + 1, 1912, "Italy", k)];
});

// Sultanatos de Ifat (1285–1415) e Adal (1415–1577), no leste do atual território etíope: o mapa-base os tratava como Abissínia.
// Fontes: Wikipedia (Ifat Sultanate; Adal Sultanate; Conquista abissínia / guerra abissínio-adalita: Adal ocupa grande parte da
// Etiópia em 1529–1543); Cliopatria e OHM os desenham. Formas da Cliopatria (Ifat 1333, Adal 1415 e Adal 1534), em três peças sem
// sobreposição; a de 1415 vale para todo o período de Adal (aproximação). Fora disso as peças voltam à chave "Ethiopia".
const ETH_SUL = (k, a, b, nome) => ({ r: { [k]: nome }, f: { [k]: "blank" }, o: { [k]: null } });
const ETH = [
  ...join(-3100, 1284, "Ethiopia", "ET Ifat"),
  ...perYear(1285, 1414, ETH_SUL("ET Ifat", 1285, 1414, "Sultanato de Ifat")),
  ...perYear(1415, 1577, ETH_SUL("ET Ifat", 1415, 1577, "Sultanato de Adal")),
  ...join(1578, 1912, "Ethiopia", "ET Ifat"),
  ...join(-3100, 1414, "Ethiopia", "ET Adal"),
  ...perYear(1415, 1577, ETH_SUL("ET Adal", 1415, 1577, "Sultanato de Adal")),
  ...join(1578, 1912, "Ethiopia", "ET Adal"),
  ...join(-3100, 1533, "Ethiopia", "ET Adal II"),
  ...perYear(1534, 1546, ETH_SUL("ET Adal II", 1534, 1546, "Sultanato de Adal")),
  ...join(1547, 1912, "Ethiopia", "ET Adal II"),
];

// Vármia (Príncipe-Bispado) e o resto da Prússia Real a leste do Vístula: coroa polonesa da Segunda Paz de Thorn (1466)
// à Primeira Partilha (1772) (Wikipedia: Prince-Bishopric of Warmia, Royal Prussia). A chave "East Prussia" do mapa de 1900
// cobria tudo como Prússia. Forma: Cliopatria e OHM (hist-shapes/warmia-1466-1772.geojson).
const WARMIA = [
  ...join(-3100, 1465, "East Prussia", "PL Warmia"),
  ...join(1466, 1771, "Royal Prussia", "PL Warmia"),
  ...join(1772, 1912, "East Prussia", "PL Warmia"),
];

// Am. do Sul antes da conquista: terra fora do Império Inca de 1530 (hist-shapes/inca-1530.geojson) não é Cusco nem Inca.
// Os restos das chaves Argentina, Peru, Bolívia etc. no Chaco, Corrientes, Beni, Acre e Loreto (chaves "SA fora do Inca | X")
// se chamam "Povos indígenas" até 1532; antes de 1400 os povos de hist-sa.mjs fora da área inca vão com eles
// (hist-sa-lowland.mjs, gerado por gen-sa-lowland.py; aplicado no laço SAN acima). De 1533 em diante tudo volta à unidade de origem, como antes.
const LOWLAND = [
  ...SA_LOWLAND_BASE.flatMap((k) => [...named(-3100, 1532, `SA fora do Inca | ${k}`, "Povos indígenas"), ...join(1533, 1912, k, `SA fora do Inca | ${k}`)]),
];

// Sul do Douro: Ávila, Segóvia e Salamanca eram terra de Córdoba (emirado, califado desde 929) até a vitória leonesa em
// Simancas (939) e o repovoamento de Salamanca, Ledesma e Sepúlveda (940); Sória até 910. Historical-basemaps, Cliopatria e
// OHM concordam no mapa de 900 (Wikipedia: Battle of Simancas, Repopulation of the Iberian Peninsula). Antes o mapa as
// punha nas Astúrias desde 840.
// Arquipélago Ártico do Canadá (sem polígono nos mapas do historical-basemaps): britânico sem administração até a
// transferência ao Canadá em 1/set/1880 (en.wikipedia Arctic Archipelago; OHM). Antes, sem dono no mapa.
// Ilhas do Arquipélago Ártico (sem Baffin e as ilhas da baía de Hudson; hist-shapes/arctic-islands.geojson): o mapa de 1900 as punha
// na Terra de Rupert, que era só a bacia da baía de Hudson (carta de 1670); sem dono até a transferência ao Canadá em 1880.
const ARCTIC = [
  ...join(-3100, 1879, "_none", "CA Arctic", "CA Arctic Islands"),
  ...join(1880, 1912, "Canada", "CA Arctic", "CA Arctic Islands"),
];

// Prússia Real (Pomerélia com Danzig, e Elbląg/Malbork): coroa polonesa da Segunda Paz de Thorn (1466) à Primeira Partilha
// (1772); Danzig polonesa até a Segunda Partilha (1793). Distrito do Netze (Bydgoszcz): prussiano desde 1772. O mapa de 1900
// deixava Danzig e Elbląg na Prússia desde sempre e o Netze na Polônia até 1793. Formas: Cliopatria ∩ OHM (hist-shapes).
const PRUSSIA_R = [
  ...join(-3100, 1465, "Royal Prussia", "PL Danzig", "PL Pomerelia"),
  ...join(1466, 1771, "Royal Prussia", "PL Danzig", "PL Pomerelia", "PL Elblag"),
  ...join(1772, 1792, "Posen", "PL Danzig"),
  ...join(1772, 1912, "Germany", "PL Pomerelia"),
  ...join(1793, 1806, "Germany", "PL Danzig"),
  ...named(1807, 1813, "PL Danzig", "Cidade Livre de Danzig (sob proteção francesa)"), // Tilsit, 9/jul/1807; rendição em 2/jan/1814 (OHM)
  ...join(1814, 1912, "Germany", "PL Danzig"),
  ...join(-3100, 1465, "East Prussia", "PL Elblag"),
  ...join(1772, 1912, "East Prussia", "PL Elblag"),
  ...join(-3100, 1771, "Posen", "DE Netze"),
  ...join(1772, 1792, "Royal Prussia", "DE Netze"),
  ...join(1793, 1912, "Posen", "DE Netze"),
];

const DOURO = [
  ...join(714, 939, "ES Andalusia", "ES Douro Sul"),
  ...join(940, 1912, "Spain", "ES Douro Sul"),
  ...join(714, 910, "ES Andalusia", "ES Soria"),
  ...join(911, 1912, "Spain", "ES Soria"),
];

// Estepe cazaque e Sibéria ocidental (chaves "Kazakh Middle" e "RU Sibir"): o mapa dizia "cãs chinguisidas rivais" de 1219 a
// 1427, mas historical-basemaps (1279, 1300), Cliopatria e a en.wikipedia põem o lugar no Império Mongol e depois na Horda de
// Ouro (ala esquerda/Horda Branca, parte da Horda de Ouro; reunificada por Tokhtamysh em 1378; Tokhtamysh derrotado por Timur
// em 1395–1396). Achado pela varredura ano a ano (5/dez). Cliopatria: Mongol Empire 1227–1293, Golden Horde 1294–1362.
const KZ_STEPPE = [
  ...perYear(1219, 1226, { m: ["Estepe cazaque e Sibéria ocidental (quipchaques e povos locais)", "blank", ["Kazakh Middle", "RU Sibir"]], o: { "Kazakh Middle": null } }),
  ...join(1227, 1241, "Mongolia", "Kazakh Middle", "RU Sibir"),
  ...join(1242, 1395, "RU Astrakhan", "Kazakh Middle", "RU Sibir"),
];
// Merv e Ahal (Turcomenistão): anos que o mapa deixava sem nome e a Wikipedia ("Merv") data: "By 1380, Merv belonged to the
// empire of Timur"; "In 1505, the Uzbeks occupied Merv" (o Canato Xaibânida, aqui Canato de Bukhara) e "Five years later, Shah
// Ismail I ... expelled them" (1510); depois da morte de Ismail (1524) "the region became a dependency of Khiva". Cliopatria:
// timúridas desde 1385, xaibânidas 1507. 1344–1379 fica sem nome: nenhuma fonte diz quem tinha Merv. Issue #17.
const MERV_KEYS = ["Ahal", "Merv", "HB c23 | Merv", "HB c33 | Merv", "HB c33 | Ahal", "HB c225 | Ahal", "HB c316 | Merv", "CL k22 | HB c225 | Ahal",
  "CL k38 | HB c33 | Merv", "CL k38 | HB c33 | Ahal", "CL k45 | HB c33 | Merv", "CL k47 | HB c33 | Merv", "CL k47 | HB c33 | Ahal", "CL k57 | HB c33 | Ahal",
  "CL k57 | HB c316 | Merv", "CL k57 | HB c225 | Ahal", "CL k66 | HB c225 | Ahal", "CL k68 | HB c33 | Merv", "CL k68 | HB c33 | Ahal", "CL k68 | HB c316 | Merv",
  "CL k73 | HB c33 | Ahal", "CL k74 | HB c33 | Merv", "CL k75 | HB c33 | Merv", "CL k76 | HB c33 | Ahal", "CL k77 | HB c33 | Merv", "CL k79 | HB c225 | Ahal",
  "CL k80 | HB c33 | Ahal", "CL k82 | HB c33 | Merv", "CL k82 | HB c33 | Ahal", "CL k83 | HB c33 | Merv", "CL k84 | HB c33 | Merv", "CL k93 | HB c33 | Merv",
  "CL k99 | HB c33 | Merv", "CL k100 | HB c33 | Merv", "CL k102 | HB c33 | Merv", "CL k103 | HB c33 | Ahal"];
const MERV = [
  ...join(1380, 1384, "Samarkand", ...MERV_KEYS),
  ...join(1507, 1509, "Bukhara", ...MERV_KEYS),
  ...join(1510, 1511, "Persia", ...MERV_KEYS),
  ...join(1526, 1528, "Khiva", ...MERV_KEYS),
];
// Ahal e Merv de 1187 a 1334 (varredura de dez/2026: sem nome de 1187 a 1379 em Ahal): Corásmia desde a tomada de Nishapur por
// Tekish (1187; Cliopatria: Khwarezmid Dynasty em Ahal desde 1187), conquista mongol (1220–21) e Ilcanato (1256–1335), com a
// chave Persia, que já tem esses nomes (en.wikipedia: Khwarazmian Empire, Mongol conquest of the Khwarazmian Empire, Ilkhanate)
// as chaves CL ficam de fora nos anos em que hist-clio.mjs já lhes dá nome (senão a junção leva a unidade vizinha junto)
const CL_YEARS = new Map([...HB_GAPS, ...CLIO_GAPS].map(([k, , rng]) => [k, rng]));
const freeIn = (k, y) => !(CL_YEARS.get(k) || []).some(([a, b]) => a <= y && y <= b);
for (let y = 1187; y <= 1219; y++) for (const k of MERV_KEYS) if (freeIn(k, y)) JN.push({ y, y1: y, jn: [k, "Império Corásmio"] });
for (let y = 1220; y <= 1334; y++) MERV.push(...join(y, y, "Persia", ...MERV_KEYS.filter((k) => freeIn(k, y))));
// Merv sem nome onde hb, Cliopatria e OHM dão o mesmo Estado (varredura de dez/2026, issue #45): Pérsia de Nader Xá 1736–1748
// (hb "Safavid Empire", Cliopatria "Afsharid Iran", OHM "Afsharid Empire"); só a chave CL que cobre o ponto 61,5 E 37,4. (O Califado
// Abássida 840–897 em 61,4 E 36,9 já tinha nome por hist-clio.mjs: o vazio da varredura estava em outra célula, não achada.)
// Merv e Ahal de 1344 a 1379 (vazio da varredura; issue de revisão): Dinastia Kart de Herat. Cliopatria: Kartids em Merv 1344–1384; en.wikipedia
// "Merv": "the town became the seat of a Christian archbishopric ... under the rule of the Kartids, vassals of the Ilkhanids" e "By 1380,
// Merv belonged to the empire of Timur" (1380–1384 já em MERV acima). 1338–1343 (Cliopatria: Ilcanato nominal) fica sem nome.
for (let y = 1344; y <= 1379; y++) { const ks = MERV_KEYS.filter((k) => freeIn(k, y)); if (ks.length) MERV.push({ y, y1: y, m: ["Herat (dinastia Kart)", "blank", ks] }); }
for (let y = 1736; y <= 1748; y++) if (freeIn("CL k38 | HB c33 | Merv", y)) JN.push({ y, y1: y, jn: ["CL k38 | HB c33 | Merv", "Pérsia"] });
// Reino de Kaabu (en.wikipedia "Kaabu": 1537–1867), no leste da Guiné-Bissau; antes e depois fica sem nome (Mali em declínio, Fuladu)
const KAABU_KEYS = ["CL k18 | HB c68 | Portuguese Guinea", "HB c68 | Portuguese Guinea"];
// Reino de Butua (Torwa), no sudoeste do Zimbábue (Khami), "c. 1450–1683" até a conquista rozvi (en.wikipedia "Kingdom of Butua";
// OpenHistoricalMap: Kingdom of Torwa); só nos anos em que a terra estava sem nome
const BUTUA_KEYS = ["HB c121 | Rhodesia", "HB c239 | Rhodesia"];
// Norte do Sudão (issue #36; en.wikipedia "Funj Sultanate"): o sultanato (1504–1821) ia até Dongola (1523) e, no auge, da Terceira
// Catarata para o sul; Dongola caiu para os Shaykiyya por volta de 1782. Ao norte da catarata, os otomanos (Qasr Ibrim até 1570,
// "fourteen years later" na Terceira Catarata; Hannik, 1585, logo ao sul dela, virou a fronteira) até a conquista egípcia de 1820–21.
// Corte em 19,8° N no vale (chaves "SD Nubia | X" em hist-overrides.json); o resto das células do hb, que ele mesmo dá ao Funje em
// 1783–1814, fica Funje de 1504 a 1781 nos anos sem outro nome.
const NUBIA_SRC = ["HB c196 | Anglo-Egyptian Sudan", "CL k10 | HB c196 | Anglo-Egyptian Sudan", "HB c36 | Anglo-Egyptian Sudan",
  "CL k10 | HB c36 | Anglo-Egyptian Sudan", "CL k10 | HB c63 | Anglo-Egyptian Sudan", "HB c63 | Anglo-Egyptian Sudan"];
const FUNJ_KEYS = ["HB c63 | Anglo-Egyptian Sudan", "CL k10 | HB c63 | Anglo-Egyptian Sudan", "HB c196 | Anglo-Egyptian Sudan",
  "CL k10 | HB c196 | Anglo-Egyptian Sudan", "HB c178 | Anglo-Egyptian Sudan"];
for (let y = 1504; y <= 1781; y++) for (const k of FUNJ_KEYS) if (freeIn(k, y)) JN.push({ y, y1: y, jn: [k, "Sultanato Funje"] });
// 1504–1583 ao norte da catarata: nenhuma fonte diz de quem era (o Funje "as far north as Dongola"), fica sem nome
const NUBIA = NUBIA_SRC.flatMap((k) => [...join(-3100, 1503, k, `SD Nubia | ${k}`), ...join(1821, 1912, k, `SD Nubia | ${k}`),
  { y: 1504, y1: 1583, r: { [`SD Nubia | ${k}`]: null }, f: { [`SD Nubia | ${k}`]: "blank" }, o: { [`SD Nubia | ${k}`]: null } }]);
// 1798–1800: a ocupação francesa parou em Assuã/Filas, a Baixa Núbia ficou com os cachefes (sem nome aqui)
const NUBIA_K = NUBIA_SRC.map((k) => `SD Nubia | ${k}`);
NUBIA.push(...join(1584, 1797, "Egypt", ...NUBIA_K), ...join(1801, 1820, "Egypt", ...NUBIA_K),
  ...NUBIA_K.map((k) => ({ y: 1798, y1: 1800, r: { [k]: null }, f: { [k]: "blank" }, o: { [k]: null } })));
// antes de 1537, Kaabu era "an imperial military province of the Mali Empire" (en.wikipedia "Kaabu"; Cliopatria: Mali Empire até 1536)
for (let y = 1500; y <= 1536; y++) for (const k of KAABU_KEYS) if (freeIn(k, y)) JN.push({ y, y1: y, jn: [k, "Império do Mali"] });
// Reino do Ndongo (Angola): OpenHistoricalMap "Kingdom of Ndongo" 1500–1562 e 1563–1574 (formas em hist-shapes/ndongo-*.geojson; a segunda é só a
// parte a mais) e en.wikipedia "Kingdom of Ndongo" (1518: embaixada a Portugal; existiu até o fim do séc. XVII, conquista portuguesa de 1671).
// Antes de 1518 e depois de 1670 as peças voltam à célula do mapa-base de onde saíram ("HB c0 | Angola", depois "Angola"). Fronteira aproximada.
const NDONGO = ["AO Ndongo", "AO Ndongo II"].flatMap((k, i) => {
  const a = i ? 1563 : 1518;
  return [...join(-3100, a - 1, "HB c0 | Angola", k), ...perYear(a, 1670, { r: { [k]: "Reino do Ndongo" }, f: { [k]: "blank" }, o: { [k]: null } }),
    ...join(1671, 1890, "HB c0 | Angola", k), ...join(1891, 1912, "Angola", k)];
});
const AFR_GAPS = [
  ...NDONGO,
  ...NUBIA,
  ...perYear(1537, 1867, { m: ["Reino de Kaabu", "blank", KAABU_KEYS], o: { [KAABU_KEYS[0]]: null } }),
  ...perYear(1492, 1499, { m: ["Reino de Butua (Torwa)", "blank", BUTUA_KEYS], o: { [BUTUA_KEYS[0]]: null } }),
  ...perYear(1530, 1682, { m: ["Reino de Butua (Torwa)", "blank", BUTUA_KEYS], o: { [BUTUA_KEYS[0]]: null } }),
];

// Gran Chaco fora das províncias do Chaco e de Formosa: a terra indígena ia até o rio Salado ("la región comprendida entre los
// ríos Pilcomayo, Paraguay, Paraná y Salado se hallaba habitada a fines del siglo XIX por los pueblos indígenas", es.wikipedia
// "Conquista del Chaco"). Forma: hist-shapes/chaco-salado.geojson (rio Salado do Natural Earth; a oeste, meridiano 64 O,
// aproximado). Antes as linhas retas das divisas de hoje (Salta, Santiago del Estero, Santa Fe) faziam a fronteira (issue #9).
const CHACO_SALADO = [
  ...perYear(-3100, 1599, { m: ["Povos indígenas", "blank", ["AR Chaco Salado"]], o: { "AR Chaco Salado": null } }),
  ...join(1600, 1916, "SA Qom | Argentina | Chaco", "AR Chaco Salado"),
];

// Erivan (Yerevan) depois do Ilcanato: ia com a Pérsia dos injuidas e muzaffáridas, que nunca chegaram lá. Segue o Azerbaijão
// (chave West Persia: chobânidas, Horda de Ouro em 1357, jalayiridas) até Timur (1393), e a Confederação Qara Qoyunlu
// em 1410–1414 (Cliopatria: chobânidas 1344–1362, jalayiridas, Qara Qoyunlu; Wikipedia: Chobanids, Jalayirid Sultanate,
// Qara Qoyunlu). Issue #23.
const ERIVAN = [
  ...perYear(1335, 1392, { mv: ["Erivan", "West Persia"] }),
  ...perYear(1410, 1414, { mv: ["Erivan", "West Persia"] }),
];


// Lotes da issue #46 (revisão das bordas 850–1945): Estados da Cliopatria cortados sobre a chave-mãe (gen-clio-layers.py grava
// hist-layers.json e hist-shapes/clio/). Anatólia 1099–1343: Bizâncio, Niceia, Império Latino e os otomanos nascentes
// (Cliopatria e OHM concordam; o mapa tratava o oeste da península como Sultanato de Rum até 1307 e como Império Otomano depois).
// Fora dos anos de cada camada a chave volta para a unidade-mãe.
const LAYERS = JSON.parse(readFileSync(new URL("./hist-layers.json", import.meta.url), "utf8"));
const CLIO_LAYERS = Object.values(LAYERS).flatMap(({ layers, rename }) => [
  ...layers.flatMap(({ key, parents, spans }) => {
    const root = parents[0];
    let from = -3100;
    const out = [];
    for (const [a, b, nome] of spans) {
      if (a > from) out.push(...join(from, a - 1, root, key));
      out.push(...perYear(a, b, { r: { [key]: nome }, f: { [key]: "blank" }, o: { [key]: null } }));
      from = b + 1;
    }
    out.push(...join(from, 1912, root, key));
    return out;
  }),
  ...rename.flatMap(([k, a, b, nome]) => perYear(a, b, { r: { [k]: nome }, f: { [k]: "blank" }, o: { [k]: null } })),
]);

export const FIX1900 = [...CLIO_LAYERS, ...KZ_STEPPE, ...UA, ...BALO, ...LADAKH, ...ALXA, ...RAJ, ...UTTAR, ...ANGEVIN, ...CHAD, ...PUNJAB, ...SAN, ...COMTAT, ...STRATH, ...WALES, ...TOUL, ...FLAND, ...SUKHO, ...BAIXABORG, ...SULITALIA, ...LEON, ...ARLES, ...SARD, ...ETH, ...WARMIA, ...LOWLAND, ...DOURO, ...ARCTIC, ...PRUSSIA_R, ...SIB, ...SIB_POST, ...MERV, ...CHACO_SALADO, ...ERIVAN, ...GUIANA, ...AFR_GAPS, ...JN];
