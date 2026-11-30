// Correções da comparação com o atlas (historical-basemaps) e a Cliopatria: ver docs/comparacao-atlas.md.
// Eventos do mapa de 1900 (anos 840–1912), somados ao fim de EVENTS[1900]: no mesmo ano vencem os anteriores.
// Unidades novas (chaves "UA ...", etc.) vêm de hist-overrides.json. Antes de 849 nada muda: as chaves novas
// voltam para a unidade de onde saíram.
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
const UTTAR = [
  ...join(840, 1759, "British Raj", UK),
  ...named(1760, 1803, UK, "Reinos de Garhwal e Kumaon (Kumaon gurkha desde 1790)"),
  ...join(1804, 1815, "Nepal", UK),
  ...join(1816, 1912, "British Raj", UK),
];


export const FIX1900 = [...UA, ...BALO, ...LADAKH, ...ALXA, ...RAJ, ...UTTAR];
