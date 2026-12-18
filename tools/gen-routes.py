#!/usr/bin/env python3
"""Rotas e viagens históricas -> android/app/src/main/assets/routes.json

Cada rota é uma lista de pontos; cada ponto é um artigo da en.wikipedia cuja coordenada (prop=coordinates) vira o lat/lon.
Nada é inventado: se um artigo não tem coordenada, o script para. Os anos dos pontos seguem os artigos citados em `src`.
As linhas do app ligam os pontos em círculo máximo (o percurso exato entre eles não é mostrado).

    python3 tools/gen-routes.py
"""
import json, sys, time, urllib.parse, urllib.request, os

# (rótulo em português, título na en.wikipedia, ano ou None)
# VIA(lon, lat): ponto só de desenho, sem nome nem parada, para a linha reta não atravessar continentes
def VIA(lon, lat): return (None, (lat, lon), None)

ROUTES = [
 dict(id="leif", name="Leif Eriksson, rumo à América do Norte", y0=1000, y1=1000, wiki="en:Leif Erikson", color="#4A6B7C",
  src="en:Leif Erikson e en:Vinland (c. 1000; a identificação de Helluland, Markland e Vinland é a mais aceita, não certa)",
  pts=[("Brattahlíð (Groenlândia)","Qassiarsuk",1000),("Helluland (provável: Ilha de Baffin)","Baffin Island",None),
       ("Markland (provável: Labrador)","Labrador",None),("Vinland (sítio nórdico de L'Anse aux Meadows)","L'Anse aux Meadows",None)]),
 dict(id="dias", name="Bartolomeu Dias, contorna a África", y0=1487, y1=1488, wiki="en:Bartolomeu Dias", color="#2F6E91",
  src="en:Bartolomeu Dias (saída de Lisboa em 1487; Mossel Bay em fev/1488; volta a Lisboa em dez/1488)",
  pts=[("Lisboa","Lisbon",1487),VIA(-18,22),VIA(-18,12),VIA(-8,0),("Lüderitz","Lüderitz",1487),VIA(15,-37),("Mossel Bay","Mossel Bay",1488),("Great Fish River (ponto de retorno)","Great Fish River",1488),
       ("Cabo da Boa Esperança","Cape of Good Hope",1488),VIA(-8,0),VIA(-20,14),("Lisboa","Lisbon",1488)]),
 dict(id="cabral", name="Cabral, do Brasil à Índia", y0=1500, y1=1501, wiki="en:Pedro Álvares Cabral", color="#2E8B57",
  src="en:Pedro Álvares Cabral e en:Second Portuguese India Armada (saída em mar/1500; Brasil em abr/1500; Calecute em set/1500; volta em 1501)",
  pts=[("Lisboa","Lisbon",1500),("Santiago (Cabo Verde)","Santiago, Cape Verde",1500),("Porto Seguro","Porto Seguro",1500),
       VIA(-15,-35),("Cabo da Boa Esperança","Cape of Good Hope",1500),VIA(36,-30),("Ilha de Moçambique","Mozambique Island",1500),("Quíloa","Kilwa Kisiwani",1500),
       ("Melinde","Malindi",1500),("Calecute","Kozhikode",1500),("Cochim","Kochi",1500),("Cananor","Kannur",1501),
       ("Ilha de Moçambique","Mozambique Island",1501),("Cabo da Boa Esperança","Cape of Good Hope",1501),VIA(-8,0),VIA(-20,14),("Lisboa","Lisbon",1501)]),
 dict(id="cook1", name="James Cook, primeira viagem", y0=1768, y1=1771, wiki="en:First voyage of James Cook", color="#1F4E79",
  src="en:First voyage of James Cook (Plymouth ago/1768; Taiti 1769; Botany Bay abr/1770; volta jul/1771)",
  pts=[("Plymouth","Plymouth",1768),("Madeira","Madeira",1768),("Rio de Janeiro","Rio de Janeiro",1768),("Cabo Horn","Cape Horn",1769),
       ("Taiti","Tahiti",1769),("Nova Zelândia (Poverty Bay)","Poverty Bay",1769),("Botany Bay","Botany Bay",1770),("Cooktown","Cooktown, Queensland",1770),
       VIA(142.5,-10.5),("Batávia (Jacarta)","Jakarta",1770),("Cidade do Cabo","Cape Town",1771),("Santa Helena","Saint Helena",1771),VIA(-30,30),("Deal (Inglaterra)","Deal, Kent",1771)]),
 dict(id="cook2", name="James Cook, segunda viagem", y0=1772, y1=1775, wiki="en:Second voyage of James Cook", color="#6B4E9B",
  src="en:Second voyage of James Cook (Plymouth jul/1772; primeira travessia do Círculo Polar Antártico em jan/1773; volta jul/1775)",
  pts=[("Plymouth","Plymouth",1772),VIA(-20,10),("Cidade do Cabo","Cape Town",1772),VIA(40,-66),VIA(110,-55),("Dusky Sound (Nova Zelândia)","Dusky Sound",1773),
       ("Taiti","Tahiti",1773),("Tongatapu","Tongatapu",1773),VIA(178,-42),VIA(-120,-68),("Ilha de Páscoa","Easter Island",1774),("Ilhas Marquesas","Marquesas Islands",1774),
       ("Taiti","Tahiti",1774),("Vanuatu","Vanuatu",1774),("Nova Caledônia","New Caledonia",1774),VIA(178,-45),VIA(-120,-55),("Cabo Horn","Cape Horn",1774),
       ("Geórgia do Sul","South Georgia Island",1775),("Cidade do Cabo","Cape Town",1775),VIA(-30,20),("Spithead (Inglaterra)","Spithead",1775)]),
 dict(id="cook3", name="James Cook, terceira viagem", y0=1776, y1=1779, wiki="en:Third voyage of James Cook", color="#8C3B3B",
  src="en:Third voyage of James Cook (Plymouth jul/1776; Havaí 1778; Estreito de Bering 1778; Cook morre em Kealakekua em fev/1779)",
  pts=[("Plymouth","Plymouth",1776),VIA(-25,0),("Cidade do Cabo","Cape Town",1776),("Ilhas Kerguelen","Kerguelen Islands",1776),
       ("Adventure Bay (Tasmânia)","Adventure Bay, Tasmania",1777),("Queen Charlotte Sound","Queen Charlotte Sound (New Zealand)",1777),
       ("Tongatapu","Tongatapu",1777),("Taiti","Tahiti",1777),("Kauai (Havaí)","Kauai",1778),("Nootka Sound","Nootka Sound",1778),
       VIA(-170,52),("Estreito de Bering","Bering Strait",1778),VIA(-170,52),("Baía de Kealakekua","Kealakekua Bay",1779)]),
 dict(id="darwin", name="Darwin no HMS Beagle", y0=1831, y1=1836, wiki="en:Second voyage of HMS Beagle", color="#5B7F2B",
  src="en:Second voyage of HMS Beagle (Plymouth dez/1831; Galápagos set–out/1835; volta a Falmouth out/1836)",
  pts=[("Plymouth","Plymouth",1831),("Santiago (Cabo Verde)","Santiago, Cape Verde",1832),("Salvador","Salvador, Bahia",1832),VIA(-36,-18),
       ("Rio de Janeiro","Rio de Janeiro",1832),VIA(-50,-33),("Montevidéu","Montevideo",1832),VIA(-57,-39.5),("Bahía Blanca","Bahía Blanca",1832),VIA(-63,-52),
       ("Terra do Fogo","Tierra del Fuego",1832),("Ilhas Malvinas","Falkland Islands",1833),VIA(-68,-52.4),VIA(-69.5,-52.6),VIA(-70.7,-53.3),VIA(-71.8,-53.9),VIA(-74.8,-52.7),VIA(-76,-52),VIA(-76,-44),
       ("Valparaíso","Valparaíso",1834),("Ilha de Chiloé","Chiloé Island",1834),("Valdivia","Valdivia",1835),("Concepción","Concepción, Chile",1835),
       ("Callao (Lima)","Callao",1835),("Ilhas Galápagos","Galápagos Islands",1835),("Taiti","Tahiti",1835),("Bay of Islands (Nova Zelândia)","Bay of Islands",1835),
       ("Sydney","Sydney",1836),("Hobart","Hobart",1836),("King George Sound","King George Sound",1836),("Ilhas Cocos (Keeling)","Cocos (Keeling) Islands",1836),
       ("Maurício","Mauritius",1836),VIA(48,-30),("Cidade do Cabo","Cape Town",1836),("Santa Helena","Saint Helena",1836),("Ilha de Ascensão","Ascension Island",1836),
       ("Salvador","Salvador, Bahia",1836),VIA(-33,-10),VIA(-32,-3),("Açores (Terceira)","Terceira Island",1836),("Falmouth (Inglaterra)","Falmouth, Cornwall",1836)]),
 dict(id="amundsen", name="Amundsen, até o Polo Sul", y0=1910, y1=1912, wiki="en:Amundsen's South Pole expedition", color="#3B7F8C",
  src="en:Amundsen's South Pole expedition (Funchal set/1910; Baía das Baleias jan/1911; Polo Sul 14/dez/1911; Hobart mar/1912)",
  pts=[("Oslo (então Christiania)","Oslo",1910),VIA(3,57),VIA(-8,49),("Funchal (Madeira)","Funchal",1910),VIA(-28,0),VIA(-20,-35),VIA(20,-48),VIA(90,-55),VIA(160,-62),
       ("Baía das Baleias (base Framheim)","Bay of Whales",1911),("Polo Sul","South Pole",1911),("Baía das Baleias (base Framheim)","Bay of Whales",1912),VIA(160,-60),("Hobart","Hobart",1912)]),
 dict(id="colombo", name="Colombo, primeira viagem", y0=1492, y1=1493, wiki="en:Voyages of Christopher Columbus", color="#B3412E",
  src="en:Voyages of Christopher Columbus (saída de Palos em 3/ago/1492; San Salvador em 12/out/1492; volta em 1493)",
  pts=[("Palos de la Frontera","Palos de la Frontera",1492),("Las Palmas","Las Palmas de Gran Canaria",1492),
       ("Ilha de San Salvador","San Salvador Island",1492),("Môle-Saint-Nicolas","Môle-Saint-Nicolas",1492),
       ("La Navidad","La Navidad",1492),("Ilha de Santa Maria (Açores)","Santa Maria Island",1493),
       ("Lisboa","Lisbon",1493),("Palos de la Frontera","Palos de la Frontera",1493)]),
 dict(id="gama", name="Vasco da Gama, rumo à Índia", y0=1497, y1=1499, wiki="en:Vasco da Gama", color="#2E7F6B",
  src="en:Vasco da Gama (Lisboa jul/1497; Calecute mai/1498; volta em 1499)",
  pts=[("Lisboa","Lisbon",1497),("Santiago (Cabo Verde)","Santiago, Cape Verde",1497),("Cabo da Boa Esperança","Cape of Good Hope",1497),
       ("Mossel Bay","Mossel Bay",1497),("Ilha de Moçambique","Mozambique Island",1498),("Mombaça","Mombasa",1498),
       ("Melinde","Malindi",1498),("Calecute","Kozhikode",1498),("Melinde","Malindi",1499),("Ilha de Moçambique","Mozambique Island",1499),
       ("Cabo da Boa Esperança","Cape of Good Hope",1499),("Santiago (Cabo Verde)","Santiago, Cape Verde",1499),("Lisboa","Lisbon",1499)]),
 dict(id="magalhaes", name="Magalhães e Elcano, volta ao mundo", y0=1519, y1=1522, wiki="en:Magellan expedition", color="#3D6FB6",
  src="en:Magellan expedition (Sanlúcar set/1519; estreito out–nov/1520; Guam mar/1521; Cebu abr/1521; volta set/1522)",
  pts=[("Sanlúcar de Barrameda","Sanlúcar de Barrameda",1519),("Tenerife","Tenerife",1519),("Rio de Janeiro","Rio de Janeiro",1519),
       ("Puerto San Julián","Puerto San Julián",1520),("Cabo Virgenes (entrada do estreito)","Cape Virgenes",1520),
       ("Ilha Desolación (saída do estreito)","Desolación Island",1520),("Guam","Guam",1521),("Cebu","Cebu",1521),("Mactan","Mactan",1521),
       ("Brunei","Brunei",1521),("Tidore","Tidore",1521),("Timor","Timor",1522),("Cabo da Boa Esperança","Cape of Good Hope",1522),
       ("Santiago (Cabo Verde)","Santiago, Cape Verde",1522),("Sanlúcar de Barrameda","Sanlúcar de Barrameda",1522)]),
 dict(id="alexandre", name="Alexandre, o Grande: campanha na Ásia", y0=-334, y1=-323, wiki="en:Alexander the Great", color="#8A6A1F",
  src="en:Alexander the Great (travessia em 334 a.C.; Isso 333; Tiro 332; Gaugamela 331; Persépolis 330; Hidaspes 326; morte em Babilônia 323)",
  pts=[("Pela","Pella",-334),("Górdio","Gordion",-333),("Isso","Battle of Issus",-333),("Tiro","Tyre, Lebanon",-332),("Gaza","Gaza City",-332),
       ("Alexandria","Alexandria",-331),("Gaugamela","Battle of Gaugamela",-331),("Babilônia","Babylon",-331),("Susa","Susa",-331),
       ("Persépolis","Persepolis",-330),("Ecbátana","Hamadan",-330),("Bactra","Balkh",-329),("Samarcanda","Samarkand",-329),
       ("Alexandria Eschate","Khujand",-329),("Taxila","Taxila",-326),("Hidaspes","Battle of the Hydaspes",-326),("Susa","Susa",-324),("Babilônia","Babylon",-323)]),
 dict(id="polo", name="Marco Polo, de Veneza à China", y0=1271, y1=1295, wiki="en:Marco Polo", color="#7E5A7E",
  src="en:Marco Polo (partida de Veneza em 1271; Shangdu em 1275; saída da China em 1291; volta a Veneza em 1295)",
  pts=[("Veneza","Venice",1271),("Acre","Acre, Israel",1271),("Tabriz","Tabriz",None),("Ormuz","Hormuz Island",None),("Balkh","Balkh",None),
       ("Kashgar","Kashgar",None),("Dunhuang","Dunhuang",None),("Shangdu","Shangdu",1275),("Pequim","Beijing",None),("Quanzhou","Quanzhou",1291),
       ("Estreito de Malaca","Malacca City",None),("Ceilão (Galle)","Galle",None),("Ormuz","Hormuz Island",1293),("Trebizonda","Trabzon",1295),("Veneza","Venice",1295)]),
 dict(id="zhenghe", name="Zheng He, viagens do Tesouro (Ming)", y0=1405, y1=1433, wiki="en:Ming treasure voyages", color="#B0528F",
  src="en:Ming treasure voyages (sete viagens, 1405–1433; primeira até Calecute; Ormuz e costa da África nas viagens seguintes)",
  pts=[("Nanquim","Nanjing",1405),("Taicang","Taicang",1405),("Quy Nhơn (Champa)","Quy Nhon",None),("Surabaia","Surabaya",None),
       ("Palembang","Palembang",None),("Malaca","Malacca City",None),("Galle","Galle",None),("Calecute","Kozhikode",None),
       ("Ormuz","Hormuz Island",None),("Áden","Aden",None),("Mogadíscio","Mogadishu",None),("Melinde","Malindi",None)]),
 dict(id="anibal", name="Aníbal, dos Alpes a Canas", y0=-218, y1=-216, wiki="en:Hannibal", color="#7A4A2B",
  src="en:Hannibal e en:Second Punic War (Sagunto em 218 a.C.; travessia dos Alpes no outono de 218; Ticino e Trébia em 218; Trasimeno em 217; Canas em 216; o passo exato dos Alpes é disputado, por isso só há pontos de desenho)",
  pts=[("Cartagena (Qart Hadasht)","Cartagena, Spain",-218),("Sagunto","Sagunto",-218),VIA(2.9,42.7),VIA(4.7,44.0),VIA(6.9,45.1),
       ("Rio Ticino (batalha do Ticino, local exato incerto)","Ticino (river)",-218),("Rio Trébia (batalha da Trébia)","Trebbia",-218),("Lago Trasimeno","Battle of Lake Trasimene",-217),("Canas","Battle of Cannae",-216)]),
 dict(id="xuanzang", name="Xuanzang, da China à Índia", y0=629, y1=645, wiki="en:Xuanzang", color="#B5852B",
  src="en:Xuanzang (partida de Chang'an por volta de 629, ou 627 em outras versões; Turfan em 630; Índia; volta a Chang'an em 645)",
  pts=[("Chang'an (Xi'an)","Xi'an",629),("Dunhuang","Dunhuang",None),("Turfan","Turpan",630),("Samarcanda","Samarkand",None),("Balkh","Balkh",None),
       ("Bamiyan","Bamyan, Afghanistan",None),("Srinagar","Srinagar",None),("Nalanda (distrito)","Nalanda district",None),("Kanchipuram","Kanchipuram",None),
       ("Nalanda (distrito)","Nalanda district",None),("Khotan","Hotan",None),("Dunhuang","Dunhuang",None),("Chang'an (Xi'an)","Xi'an",645)]),
 dict(id="ibnbattuta", name="Ibn Battuta, 30 anos de viagens", y0=1325, y1=1354, wiki="en:Ibn Battuta", color="#2F8F83",
  src="en:Ibn Battuta (saída de Tânger em 14/jun/1325; Quanzhou em 1345; volta a Tânger em 1349; Mali e Tombuctu; Fez em 1354; as datas das paradas intermediárias variam entre as fontes)",
  pts=[("Tânger","Tangier",1325),("Túnis","Tunis",None),("Alexandria","Alexandria",None),("Cairo","Cairo",None),("Damasco","Damascus",None),("Meca","Mecca",None),
       ("Bagdá","Baghdad",None),("Áden","Aden",None),("Mogadíscio","Mogadishu",None),("Quíloa","Kilwa Kisiwani",None),VIA(46,-2),VIA(53,10),VIA(60,20),("Ormuz","Hormuz Island",None),
       ("Constantinopla (Istambul)","Istanbul",None),("Bucara","Bukhara",None),("Balkh","Balkh",None),("Délhi","Delhi",None),("Calecute","Kozhikode",None),
       ("Samudra Pasai (atual Lhokseumawe)","Lhokseumawe",None),("Quanzhou","Quanzhou",1345),VIA(105,5),VIA(104,1.5),VIA(95,5.5),VIA(80,5),VIA(60,18),("Ormuz","Hormuz Island",None),("Damasco","Damascus",1348),("Alexandria","Alexandria",None),("Túnis","Tunis",None),("Tânger","Tangier",1349),("Sijilmassa","Sijilmasa",None),
       ("Walata","Oualata",None),("Tombuctu","Timbuktu",None),("Fez","Fez, Morocco",1354)]),
 dict(id="cortes", name="Cortés, rumo a Tenochtitlán", y0=1519, y1=1521, wiki="en:Hernán Cortés", color="#A33F4F",
  src="en:Hernán Cortés e en:Spanish conquest of the Aztec Empire (Cozumel fev/1519; Veracruz abr/1519; Tenochtitlán nov/1519; Otumba jul/1520; queda de Tenochtitlán em ago/1521)",
  pts=[("Havana","Havana",1519),("Cozumel","Cozumel",1519),("Veracruz","Veracruz, Veracruz",1519),("Tlaxcala","Tlaxcala City",1519),("Cholula","Cholula, Puebla",1519),
       ("Tenochtitlán","Tenochtitlan",1519),("Otumba","Battle of Otumba",1520),("Tlaxcala","Tlaxcala City",1520),("Tenochtitlán","Tenochtitlan",1521)]),
 dict(id="pizarro", name="Pizarro, rumo ao Império Inca", y0=1531, y1=1535, wiki="en:Francisco Pizarro", color="#6E5B2E",
  src="en:Francisco Pizarro e en:Spanish conquest of the Inca Empire (saída do Panamá em 1531; Tumbes e Piura em 1532; Cajamarca em nov/1532; Cusco em 1533; fundação de Lima em jan/1535)",
  pts=[("Panamá","Panama City",1531),("Tumbes","Tumbes, Peru",1532),("Piura","Piura",1532),("Cajamarca","Cajamarca",1532),("Cusco","Cusco",1533),("Lima","Lima",1535)]),
 dict(id="lewisclark", name="Lewis e Clark, até o Pacífico", y0=1804, y1=1806, wiki="en:Lewis and Clark Expedition", color="#4C7A3A",
  src="en:Lewis and Clark Expedition (saída de St. Louis em mai/1804; Fort Mandan no inverno 1804–05; Fort Clatsop em dez/1805; volta a St. Louis em set/1806)",
  pts=[("St. Louis","St. Louis",1804),("Fort Mandan","Fort Mandan",1804),("Great Falls","Great Falls, Montana",1805),("Three Forks","Three Forks, Montana",1805),
       ("Passo de Lemhi","Lemhi Pass",1805),("Fort Clatsop","Fort Clatsop",1805),("Fort Mandan","Fort Mandan",1806),("St. Louis","St. Louis",1806)]),
 dict(id="napoleao", name="Napoleão na Rússia", y0=1812, y1=1812, wiki="en:French invasion of Russia", color="#3A4F8F",
  src="en:French invasion of Russia (travessia do Niemen em 24/jun/1812; Smolensk em ago; Borodino em 7/set; Moscou em set; retirada pelo mesmo caminho)",
  pts=[("Kovno (Kaunas)","Kaunas",1812),("Vilna (Vilnius)","Vilnius",1812),("Smolensk","Smolensk",1812),("Borodino","Borodino (village), Mozhaysky District, Moscow Oblast",1812),("Moscou","Moscow",1812),
       ("Smolensk","Smolensk",1812),("Vilna (Vilnius)","Vilnius",1812),("Kovno (Kaunas)","Kaunas",1812)]),
]

OUT = os.path.join(os.path.dirname(__file__), "..", "android", "app", "src", "main", "assets", "routes.json")
CACHE = os.path.join(os.path.dirname(__file__), "routes-coords.json")

def fetch_rest(titles):
    """quando a API do MediaWiki limita o IP (429): o resumo REST da página traz a mesma coordenada do artigo"""
    out = {}
    for t in titles:
        u = "https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(t.replace(" ", "_"), safe="")
        r = urllib.request.Request(u, headers={"User-Agent": "PaisesDoMundo-tools/1.0 (github.com/erickalv/paises-do-mundo)"})
        d = None
        for attempt in range(6):
            try:
                d = json.load(urllib.request.urlopen(r, timeout=30)); break
            except Exception as ex:
                print("retry", t, ex, file=sys.stderr); time.sleep(15 * (attempt + 1))
        if d is None:
            out[t] = None; continue
        c = d.get("coordinates")
        out[t] = (round(c["lat"], 4), round(c["lon"], 4), d["title"]) if c else None
        time.sleep(4)
    return out

def fetch(titles):
    out = {}
    for i in range(0, len(titles), 40):
        chunk = titles[i:i+40]
        u = "https://en.wikipedia.org/w/api.php?action=query&format=json&prop=coordinates&colimit=max&redirects=1&titles=" + urllib.parse.quote("|".join(chunk))
        for attempt in range(5):
            try:
                r = urllib.request.Request(u, headers={"User-Agent": "PaisesDoMundo-tools/1.0 (github.com/erickalv/paises-do-mundo)"})
                d = json.load(urllib.request.urlopen(r, timeout=30)); break
            except Exception as ex:
                print("retry", ex, file=sys.stderr); time.sleep(10 * (attempt + 1))
        else:
            return fetch_rest(titles)
        norm = {x["from"]: x["to"] for x in d["query"].get("normalized", [])}
        red = {x["from"]: x["to"] for x in d["query"].get("redirects", [])}
        pages = {p["title"]: p for p in d["query"]["pages"].values()}
        for t in chunk:
            p = pages.get(red.get(norm.get(t, t), norm.get(t, t)))
            c = (p or {}).get("coordinates")
            out[t] = (round(c[0]["lat"], 4), round(c[0]["lon"], 4), p["title"]) if c else None
    return out

cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
need = sorted({t for r in ROUTES for n, t, _ in r["pts"] if n and t not in cache})
if need:
    for t, v in fetch(need).items(): cache[t] = v
    json.dump(cache, open(CACHE, "w"), ensure_ascii=False, indent=0)
bad = [t for t in {t for r in ROUTES for n, t, _ in r["pts"] if n} if not cache.get(t)]
if bad: sys.exit("sem coordenada na en.wikipedia: %s" % bad)

def point(n, t, y):
    if not n: return dict(n="", lat=t[0], lon=t[1])
    d = dict(n=n, lat=cache[t][0], lon=cache[t][1], w="en:" + cache[t][2])
    if y is not None: d["y"] = y
    return d

res = []
for r in sorted(ROUTES, key=lambda r: r["y0"]):
    res.append(dict(id=r["id"], name=r["name"], y0=r["y0"], y1=r["y1"], w=r["wiki"], c=r["color"], src=r["src"], p=[point(*q) for q in r["pts"]]))
json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)
print("rotas:", len(res), "paradas:", sum(1 for r in res for p in r["p"] if p["n"]))
