// Correções da comparação com o atlas (historical-basemaps) e a Cliopatria: ver docs/comparacao-atlas.md.
// Eventos do mapa de 1900 (anos 840–1912), somados ao fim de EVENTS[1900]: no mesmo ano vencem os anteriores.
// Unidades novas (chaves "UA ...", etc.) vêm de hist-overrides.json. Antes de 849 nada muda: as chaves novas
// voltam para a unidade de onde saíram.
import { SA_NATIVES } from "./hist-sa.mjs";
import { NA_NATIVES } from "./hist-na.mjs";
import { AU_NATIVES } from "./hist-au.mjs";
import { HB_GAPS } from "./hist-gaps.mjs";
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
  ...join(840, 848, "Russian Empire", "UA Sumy", "UA Kharkiv", "UA Donbas", "UA Zaporozhia", "UA Kirovohrad", "UA Kherson"),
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
  ...join(840, 848, "British Raj", BAL),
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
  ...join(840, 848, "Kashmir", LAD),
  ...join(849, 929, "Tibet", LAD),
  ...named(930, 1459, LAD, "Reino de Maryul (Ladakh)"),
  ...named(1460, 1834, LAD, "Reino de Ladakh (dinastia Namgyal)"),
  ...join(1835, 1912, "Kashmir", LAD),
];

// Alxa (oeste da Mongólia Interior), que aparecia como Liao e Jin no tempo do Xia Ocidental. Fontes (en.wikipedia): Western Xia
// (Hexi e Ordos); Khara-Khoto (cidade tangute no Alxa); a Cliopatria e o atlas põem o Alxa no Xia Ocidental.
const ALXA = [
  ...join(840, 1031, "CN Inner Mongolia", "CN Alxa"),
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
  ...join(840, 848, "British Raj", UK),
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
  ...join(840, 1150, "France", ANJ),
  ...named(1151, 1153, ANJ, "Condado de Anjou (Henrique Plantageneta)"),
  ...own(1154, 1202, ANJ, "Anjou, Maine e Touraine (Inglaterra)"),
  ...join(1203, 1912, "France", ANJ),
  ...join(840, 1151, "France", POI),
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
  ...join(840, 848, "French Congo", TDK, TDB, TDW, TDN, TDS),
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
  ...join(840, 1751, "British Raj", PB),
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
const SAN = [];
for (let y = 840; y <= 1912; y++) {
  const byParent = new Map(), byName = new Map();
  for (const [key, parent, rng] of [...SA_NATIVES, ...NA_NATIVES, ...AU_NATIVES, ...HB_GAPS]) {
    const hit = rng.find(([a, b]) => a <= y && y <= b), name = hit?.[2], tgt = hit?.[3];
    if (tgt) { if (!byParent.has(tgt)) byParent.set(tgt, []); byParent.get(tgt).push(key); } // same name as a unit of our map: join it
    else if (name) { if (!byName.has(name)) byName.set(name, []); byName.get(name).push(key); }
    else { if (!byParent.has(parent)) byParent.set(parent, []); byParent.get(parent).push(key); }
  }
  for (const [parent, keys] of byParent) SAN.push({ y, y1: y, m: [null, null, [parent, ...keys]] });
  for (const [name, keys] of byName) SAN.push({ y, y1: y, r: { [keys[0]]: name }, f: { [keys[0]]: NAT_FLAG[name]?.[0] ?? "blank" }, o: { [keys[0]]: NAT_FLAG[name]?.[1] ?? null }, ...(keys.length > 1 ? { m: [null, null, keys] } : {}) });
}

export const FIX1900 = [...UA, ...BALO, ...LADAKH, ...ALXA, ...RAJ, ...UTTAR, ...ANGEVIN, ...CHAD, ...PUNJAB, ...SAN];
