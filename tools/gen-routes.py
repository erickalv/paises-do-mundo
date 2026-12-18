#!/usr/bin/env python3
"""Rotas e viagens históricas -> android/app/src/main/assets/routes.json

Cada rota é uma lista de pontos; cada ponto é um artigo da en.wikipedia cuja coordenada (prop=coordinates) vira o lat/lon.
Nada é inventado: se um artigo não tem coordenada, o script para. Os anos dos pontos seguem os artigos citados em `src`.
As linhas do app ligam os pontos em círculo máximo (o percurso exato entre eles não é mostrado).

    python3 tools/gen-routes.py
"""
import json, sys, time, urllib.parse, urllib.request, os

# (rótulo em português, título na en.wikipedia, ano ou None)
ROUTES = [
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
]

OUT = os.path.join(os.path.dirname(__file__), "..", "android", "app", "src", "main", "assets", "routes.json")
CACHE = os.path.join(os.path.dirname(__file__), "routes-coords.json")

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
            sys.exit("falha na API")
        norm = {x["from"]: x["to"] for x in d["query"].get("normalized", [])}
        red = {x["from"]: x["to"] for x in d["query"].get("redirects", [])}
        pages = {p["title"]: p for p in d["query"]["pages"].values()}
        for t in chunk:
            p = pages.get(red.get(norm.get(t, t), norm.get(t, t)))
            c = (p or {}).get("coordinates")
            out[t] = (round(c[0]["lat"], 4), round(c[0]["lon"], 4), p["title"]) if c else None
    return out

cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
need = sorted({t for r in ROUTES for _, t, _ in r["pts"] if t not in cache})
if need:
    for t, v in fetch(need).items(): cache[t] = v
    json.dump(cache, open(CACHE, "w"), ensure_ascii=False, indent=0)
bad = [t for t in {t for r in ROUTES for _, t, _ in r["pts"]} if not cache.get(t)]
if bad: sys.exit("sem coordenada na en.wikipedia: %s" % bad)

res = []
for r in ROUTES:
    res.append(dict(id=r["id"], name=r["name"], y0=r["y0"], y1=r["y1"], w=r["wiki"], c=r["color"], src=r["src"],
        p=[dict(n=n, y=y, lat=cache[t][0], lon=cache[t][1], w="en:" + cache[t][2]) if y is not None else dict(n=n, lat=cache[t][0], lon=cache[t][1], w="en:" + cache[t][2]) for n, t, y in r["pts"]]))
json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)
print("rotas:", len(res), "pontos:", sum(len(r["p"]) for r in res))
