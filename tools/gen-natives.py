"""Povos nativos das Américas (historical-basemaps) como unidades do mapa de 1900.

Uso (na pasta de trabalho, depois de hist_overlay.py e build-android-assets.mjs SEM as chaves da região, "SA " ou "NA "):
  python3 gen-natives.py <history.json> [sa|na]
Com "na", faz o mesmo para a América do Norte com o mapa de 1600 do historical-basemaps (povos da época do contato), em
hist-na.mjs; lá o nosso mapa não tem nome antes de 1600, então os povos aparecem de 1400 a 1599 onde a unidade não tem nome.
Grava em hist-overrides.json uma entrada "cut" por (povo, unidade de onde sai a terra) e escreve hist-sa.mjs com os anos
em que cada povo aparece. Regra: entre 1400 e 1599, só onde o nosso mapa tem um nome genérico ("povos indígenas",
"Reino de Cusco e outros povos"...) ou o Império Inca fora da área inca do mapa de 1530 (o Inca só chegou ao norte da
Argentina e ao centro do Chile: en.wikipedia "Inca", "Incas in Central Chile"). Fora disso a terra volta à unidade de origem.
Nas províncias de GROUPS (terras que ficaram indígenas depois da chegada dos europeus) os anos vêm da tabela, com as fontes.
"""
import json, re, sys
from shapely.geometry import shape
from shapely.strtree import STRtree
from shapely.ops import unary_union

from histjson import load_history
HIST = load_history(sys.argv[1])
REG = sys.argv[2] if len(sys.argv) > 2 else "sa"
PFX = REG.upper() + " "
MAP = {"sa": 1492, "na": 1600, "au": 1700}[REG]
OVR_PATH = "hist-overrides.json"
raw = open(OVR_PATH).read(); OVR = json.loads(raw)
OVR["1900"] = [o for o in OVR["1900"] if not o["key"].startswith(PFX)]
frag = json.load(open("data/android/frag_1900.geojson"))
keys = [re.sub(r"#[^#]*$", "", k) for k in frag["keys"]] + ["_none"]  # pieces "KEY#ISO" (hist_overlay.py split_parts) count as KEY
assert not any(k.startswith(PFX) for k in keys), f"rode hist_overlay.py 1900 sem as chaves {PFX}antes"
fg = [shape(f["geometry"]) for f in frag["features"]]; fu = [f["properties"]["u"] for f in frag["features"]]
tree = STRtree(fg)
hb = json.load(open(f"dl/hb/world_{MAP}.geojson"))
inca = unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open("dl/hb/world_1530.geojson"))["features"] if f["properties"].get("NAME") == "Inca Empire"])
si = [s["y"] for s in HIST["snaps"]].index(1900)
eras = [e for e in HIST["eras"] if e["s"] == si]
# até que ano a regra geral vale: na América do Norte, terra que o nosso mapa deixa sem nome depois de 1600 (oeste e norte do
# Canadá antes da Terra de Rupert, em 2/mai/1670, e da Colúmbia Britânica) continua com os povos do mapa de 1600
GEN_TO = {"na": 1899}.get(REG, 1599)
MIN_AREA = 0.4  # graus²: povos e pedaços menores ficam com a unidade de origem
PLACE = re.compile(r"povos indígenas|outros povos|Reino de Cusco|povos$|^\?$", re.I)  # "Povos indígenas" (nome sem país de hoje)
INCA = re.compile(r"Império Inca")
SKIP = {"Cuba (Spain)", "Hispaniola (Spain)", "Viceroyalty of New Spain", "Polynesians", "Montana", "Athabascan", "Dutch East Indies", "Papuans"}  # colônias, ilhas de fora, retalhos
groups = {}
for f in hb["features"]:
    n = f["properties"].get("NAME"); g = f.get("geometry")
    if not n or not g: continue
    s = shape(g).buffer(0); c = s.representative_point()
    box = {"sa": (-82, -34, -56, 13), "na": (-170, -52, 13, 75), "au": (110, 155, -45, -9)}[REG]
    if not (box[0] < c.x < box[1] and box[2] <= c.y < box[3]) or n in SKIP: continue
    groups[n] = unary_union([groups[n], s]) if n in groups else s
LABEL = {"Wallmapu (Mapuche)": "Wallmapu (mapuches)", "Aónikenk (Tehuelche)": "Aónikenk (tehuelches)", "Tekohá (Guarani)": "Tekohá (guaranis)",
         "Mebêngôkre (Kayapó)": "Mebêngôkre (caiapós)", "Magüta/Ticuna": "Magüta (ticunas)", "Lokono (Arawak)": "Lokono (aruaques)",
         "Caribbean hunter-gatherers": "Caçadores-coletores do Caribe", "Yihamwo (Yagua)": "Yihamwo (yaguas)",
         "Awaeté (Asurini of the Xingu)": "Awaeté (assurinis do Xingu)", "Buglé and Ngäbé": "Buglés e ngäbes",
         # América do Norte (mapa de 1600)
         "Abnaki": "Abenakis", "Apache": "Apaches", "Assiniboin": "Assiniboines", "Athabaskan": "Povos atabascanos", "Beothuk": "Beothuks",
         "Blackfoot": "Pés-Pretos", "Caloosahatchee culture": "Calusas", "Cherokee": "Cherokees", "Cheyenne": "Cheyennes", "Chickasaw": "Chickasaws",
         "Choctaw": "Choctaws", "Comanche": "Comanches", "Cree": "Crees", "Crow": "Crows", "Delaware": "Delawares (lenapes)", "Erie": "Eries",
         "Hopie": "Hopis", "Illinois": "Illinois (illiniwek)", "Inupiaq": "Inupiat", "Iroquois": "Iroqueses (haudenosaunee)", "Mayas": "Maias",
         "Mi'kma'ki": "Mi'kma'ki (mi'kmaq)", "Montagnais Innu": "Innus (montagnais)", "Naskapi Innu": "Innus (naskapis)", "Navaho": "Navajos",
         "Northern Paiute": "Paiutes do norte", "Southern Paiute": "Paiutes do sul", "Obiwa": "Ojíbuas", "Osage": "Osages", "Pawnee": "Pawnees",
         "Shawnee": "Shawnees", "Shoshoni": "Shoshones", "Subarctic forest hunter-gatherers": "Caçadores-coletores da floresta subártica",
         "Santee": "Dakotas (santees)", "Teton": "Lakotas (tetons)", "Yankton": "Nakotas (yanktons)", "Yankontai": "Nakotas (yanktonais)",
         "Ute": "Utes", "Winebago": "Ho-Chunks (winnebagos)", "Yup'ik & Cup'ik": "Yupiks e cupiks", "Muskogee": "Muscogees (creeks)",
         "Kijkitat": "Klickitats", "Australian aboriginal hunter-gatherers": "Povos aborígenes", "Tasmanian hunter-gatherers": "Povos aborígenes da Tasmânia", "Nez Perce": "Nez Percés", "Otomies": "Otomis", "Zacatecs": "Zacatecos", "Zuni": "Zunis"}
# América do Norte depois de 1600: no interior dos EUA o nosso mapa punha colônias e reivindicações (Detroit inglês desde 1608,
# Illinois na Nova França desde 1600, Luisiana nas Grandes Planícies). Os povos ficam até o ano anterior ao da organização do
# território americano homônimo (en.wikipedia "Organized incorporated territories of the United States"; Kentucky: condado
# de Kentucky, 31/dez/1776; Ontário: Alto Canadá, 1791). Ficaram de fora os estados com colônias de fato antes disso (costa leste, Flórida, Luisiana,
# Alabama, Mississippi, Texas, Novo México, Califórnia).
# Nomes e formas são os do mapa de 1600 (o historical-basemaps usa os mesmos até 1715); o resto do estado fica "Povos indígenas".
NA_US = {"OH": 1787, "IN": 1800, "MI": 1805, "IL": 1809, "MO": 1812, "AR": 1819, "WI": 1836, "IA": 1838, "OR": 1848, "MN": 1849,
         "UT": 1850, "WA": 1853, "KS": 1854, "NE": 1854, "CO": 1861, "NV": 1861, "ND": 1861, "SD": 1861, "ID": 1863, "AZ": 1863,
         "MT": 1864, "WY": 1868, "KY": 1777, "TN": 1790}
GROUPS_NA = {f"US-{st}": ([f"US-{st}"], [[1400, y - 1, None]]) for st, y in NA_US.items()}
# Oklahoma: Território Indígena, com fronteiras do Indian Intercourse Act de 30/jun/1834, para onde foram removidas as nações
# cherokee, chickasaw, choctaw, muscogee (creek) e seminole; Território de Oklahoma separado em 2/mai/1890 (en.wikipedia
# "Indian Territory"). Antes de 1834, os povos do mapa de 1600.
GROUPS_NA["US-OK"] = (["US-OK"], [[1400, 1833, None], [1834, 1889, "Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)"]])
GROUPS_NA["CA-ON"] = (["CA-ON"], [[1400, 1790, None]])  # Ontário: Alto Canadá criado em 26/dez/1791 (en.wikipedia "Upper Canada")
# Quebec: a Nova França de fato era o vale do São Lourenço (polígono "New France" dos mapas de 1650 e 1700 do historical-basemaps);
# alargado em 0,3° porque o polígono é grosseiro e deixa de fora Montreal (1642) e Tadoussac; o resto da província fica com os povos do mapa de 1600 até o Tratado de Paris (10/fev/1763, en.wikipedia "Treaty of Paris (1763)").
# O vale é cortado antes (PRECUT) e fica com a unidade de origem (posto de Tadoussac em 1600, Québec fundada em 3/jul/1608, en.wikipedia
# "Tadoussac", "Quebec City"); antes de 1600 ele tem o povo do mapa de 1600 que o cobre.
GROUPS_NA["CA-QC"] = (["CA-QC"], [[1400, 1762, None]])
# Yukon e Territórios do Noroeste: a Terra de Rupert era a bacia da Baía de Hudson; o vale do Mackenzie e o Yukon (bacia do Ártico
# e do Pacífico) eram o "Território do Noroeste", só licenciado à companhia em 1821, e passaram ao Canadá em 15/jul/1870
# (en.wikipedia "Rupert's Land", "North-Western Territory"). Lá ficam os povos do mapa de 1600 até 1869.
GROUPS_NA["CA-YT"] = (["CA-YT"], [[1400, 1869, None]])
GROUPS_NA["CA-NT"] = (["CA-NT"], [[1400, 1869, None]])
PRECUT_NA = [("NA Nova França (vale do São Lourenço) | Canada", {"map": 1650, "name": "New France", "buffer": 0.3, "iso": ["CA-QC"], "from": ["Canada"]},
              "Canada", [[1400, 1599, "Caçadores-coletores da floresta subártica"]]),
# a Terra de Rupert do mapa vai além da bacia da Baía de Hudson (norte de Alberta e de Saskatchewan: bacias do Athabasca e do
# Peace, que correm para o Ártico). O contorno da bacia vem do OpenHistoricalMap (relação 2831206, "Rupert's Land" 1819–1870,
# CC0); fora dele era o "Território do Noroeste", licenciado à Cia. da Baía de Hudson em 1821 e passado ao Canadá em 15/jul/1870
# (en.wikipedia "North-Western Territory"). Depois de 1869 o pedaço volta à unidade-mãe (Canadá desde 1870).
             ("NA Território do Noroeste | Rupert's Land", {"file": "hist-shapes/rupert-land-1819.geojson", "outside": True, "iso": ["CA-AB", "CA-SK", "CA-MB"], "from": ["Rupert's Land"]},
              "Rupert's Land", [[1400, 1820, "Caçadores-coletores da floresta subártica"], [1821, 1869, "Território do Noroeste (licença da Cia. da Baía de Hudson)"]])]
REST = "Povos indígenas"
# no sul do Ontário viviam wendats, neutros e outros povos que o mapa de 1600 não tem: lá a mancha subártica fica sem nome de povo
GLABEL = {("CA-ON", "Subarctic forest hunter-gatherers"): REST}
# Austrália (mapa de 1700, nações aborígenes): até o ano anterior à primeira colônia britânica que ficou em cada estado (en.wikipedia):
# Nova Gales do Sul proclamada em 7/fev/1788; Terra de Van Diemen, posto no Derwent em ago/1803; Moreton Bay, set/1824; Swan
# River Colony, 17/jun/1829; Austrália Meridional, proclamação em Glenelg em 28/dez/1836; Melbourne, 30/ago/1835 (Sullivan Bay,
# 1803, mudou-se no ano seguinte); Port Darwin, 5/fev/1869 (Fort Dundas 1824–1828, Raffles Bay 1827–1829, Port Essington
# 1838–1849 e Escape Cliffs 1864–1867 foram abandonados).
AU_COL = {"AU-NSW": 1788, "AU-ACT": 1788, "AU-TAS": 1803, "AU-QLD": 1824, "AU-WA": 1829, "AU-SA": 1836, "AU-VIC": 1835, "AU-NT": 1869}
GROUPS_AU = {iso: ([iso], [[1400, y - 1, None]]) for iso, y in AU_COL.items()}
PUEL = "Puelmapu (mapuches, ranqueles e tehuelches)"
# Terras indígenas independentes depois de 1532 (en.wikipedia). None = o nome do povo no mapa de 1492; "gen" = a regra geral acima.
# Conquest of the Desert ("1870s – 1884", Puelmapu = Patagônia e Pampa): fim da 1ª varredura "by December 1878", Choele Choel em
# 1879; Neuquén conquistado "within a year" depois da campanha de 1881; última batalha em 18/out/1884 e rendição dois meses depois
# no Chubut. Occupation of Araucanía (1861–1883; Villarrica refundada em 1/jan/1883); Arauco War (Curalaba em 1598 e destruição
# das Sete Cidades). History of Uruguay (Colônia do Sacramento em 1680; charruas, chanás e guaranis no séc. XVI).
GROUPS = {
    "Pampa": (["AR-L", "AR-R"], [[1400, 1599, None], [1600, 1878, PUEL]]),
    "Neuquen": (["AR-Q"], [[1400, 1599, None], [1600, 1881, PUEL]]),
    "Patagonia": (["AR-U", "AR-Z"], [[1400, 1599, None], [1600, 1883, PUEL]]),
    "Araucania": (["CL-AR"], ["gen", [1599, 1882, "Wallmapu (mapuches independentes)"]]),
    # Gran Chaco: os povos "resisted Spanish control of the Chaco, often with success, from the 16th until the early 20th
    # centuries" (en.wikipedia "Gran Chaco"); "en 1917 se concluyó con la conquista del territorio" (es.wikipedia "Conquista del
    # Chaco"). Só o Chaco argentino (Chaco e Formosa): para o paraguaio e o boliviano não há data. Os mapas de 1914 em diante
    # não têm essas chaves, então de 1913 a 1916 o Chaco já aparece como Argentina.
    "Chaco": (["AR-H", "AR-P"], [[1400, 1599, None], [1600, 1916, "Gran Chaco (qom, wichís, pilagás e outros povos)"]]),
    "Uruguay": (["UY-AR", "UY-SA", "UY-PA", "UY-RN", "UY-SO", "UY-CO", "UY-SJ", "UY-MO", "UY-CA", "UY-FD", "UY-FS", "UY-DU", "UY-TA", "UY-RV",
                 "UY-CL", "UY-TT", "UY-LA", "UY-MA", "UY-RO"], [[1400, 1679, None]]),
}
# Brasil: a terra portuguesa cresceu aos poucos (pedido do Erick, 4/dez/2026: "o território conquistado pelos portugueses foi
# aos poucos, respeitar esse tempo"). Em cada estado de hoje ficam os povos do mapa de 1492 até o ano anterior ao primeiro
# povoado português permanente (o resto do estado fica "Povos indígenas"). Anos da en.wikipedia (página da cidade, salvo nota):
# SP São Vicente 22/jan/1532; BA Porto Seguro 30/jun/1534; PE Olinda 12/mar/1535; ES Vila Velha 23/mai/1535; RJ Rio de Janeiro
# 1565 (França Antártica 1555–1567 não desenhada); AL Porto Calvo 1570 ("Alagoas"); PB Filipeia 5/ago/1585; SE São Cristóvão
# 1591 ("Sergipe"); RN Forte dos Reis Magos, obra iniciada em 6/jan/1598; CE forte de Martim Soares Moreno, 1612 ("Fortaleza";
# a tentativa de Pero Coelho em 1603 não durou); MA São Luís francesa desde 8/set/1612 (França Equinocial, já no mapa) e portuguesa em 1615;
# PA Belém 12/jan/1616; PR Paranaguá 29/jul/1648; SC São Francisco do Sul 1658; AM forte de São José da Barra do Rio Negro 1669
# ("Manaus"); MG Ribeirão do Carmo (Mariana) 16/jul/1696; PI freguesia da Mocha (Oeiras) 1697; MT Cuiabá 8/abr/1719; GO e DF
# Vila Boa 1727 ("Goiás, Goiás"); TO Natividade 1734 (IBGE); RS Rio Grande 1737; AP Macapá 4/fev/1758; RR forte de São Joaquim
# 1775 (a en.wikipedia "Roraima" diz 1755; ficou o ano mais tardio); RO Forte Príncipe da Beira 1776 ("Rondônia"; os postos de
# 1753–1769 não duraram); MS Corumbá 1778. Fora: AC (Bolívia até 1903, já no mapa).
BR_COL = {"SP": 1532, "BA": 1534, "PE": 1535, "ES": 1535, "RJ": 1565, "AL": 1570, "PB": 1585, "SE": 1591, "RN": 1598, "CE": 1612,
          "MA": 1612, "PA": 1616, "PR": 1648, "SC": 1658, "AM": 1669, "MG": 1696, "PI": 1697, "MT": 1719, "GO": 1727, "DF": 1727,
          "TO": 1734, "RS": 1737, "AP": 1758, "RR": 1775, "RO": 1776, "MS": 1778}
for st, y in BR_COL.items(): GROUPS[f"BR-{st}"] = ([f"BR-{st}"], [[1400, y - 1, None]])
# Amazônia espanhola: o mapa de 1715 do historical-basemaps tem "Amazon hunter-gatherers" (sem domínio europeu) em quase todo
# o interior; nas províncias que ficam quase inteiras nessa mancha (≥ 85%) e cuja primeira cidade permanente tem data na
# en.wikipedia, os povos do mapa de 1492 ficam até o ano anterior a ela: Leticia, 25/abr/1867 (CO-AMA); Puerto Maldonado,
# 10/jul/1902 (PE-MDD); Florencia, 25/dez/1902 (CO-CAQ); Cobija, 1906 (BO-N); Mitú, 1936 (CO-VAU; o mapa de 1900 vai até 1912).
# 16/dez (#43), com data na en.wikipedia (mesmo sem a mancha de 1715): Napo, Baeza fundada em 14/mai/1559 (Archidona 1560);
# Loreto, San Francisco de Borja, ata de 9/dez/1619 e fundação completa em 1634 (usado 1634); Beni, missão de Loreto 1682
# (Trinidad 1686). Sem data única na Wikipedia, ficaram de fora: Ucayali (Pucallpa "anos 1840" ou 1888), Guaviare, Meta (San
# Martín sem data), Pastaza, Orellana, Sucumbíos, Guainía e Amazonas da Venezuela, além das que a mancha de 1715 cobre por erro.
SA_AMAZ = {"CO-AMA": 1867, "PE-MDD": 1902, "CO-CAQ": 1902, "BO-N": 1906, "CO-VAU": 1936, "EC-N": 1559, "PE-LOR": 1634, "BO-B": 1682}
for iso, y in SA_AMAZ.items(): GROUPS[iso] = ([iso], [[1400, y - 1, None]])
if REG == "na": GROUPS = GROUPS_NA
if REG == "au": GROUPS, REST = GROUPS_AU, "Povos aborígenes"
adm = {}
for f in json.load(open("dl/admin1.geojson"))["features"]:  # some provinces come in several features (NSW and Lord Howe)
    i = f["properties"]["iso_3166_2"]; g = shape(f["geometry"]).buffer(0)
    adm[i] = unary_union([adm[i], g]) if i in adm else g
GSHP = {g: unary_union([adm[i] for i in isos]) for g, (isos, _) in GROUPS.items()}
GSHP_ALL = unary_union(list(GSHP.values()))
ALL_G = [i for isos, _ in GROUPS.values() for i in isos]
entries, rows = [], []
for k, c, parent, rr in (PRECUT_NA if REG == "na" else []):  # cortes que vêm antes dos povos
    entries.append({"key": k, "cut": c}); rows.append([k, parent, rr])
for n, s in sorted(groups.items()):
    share = {}
    for i in tree.query(s, predicate="intersects"):
        a = s.intersection(fg[i]).area
        if a > 0: share[keys[fu[i]]] = share.get(keys[fu[i]], 0) + a
    tot = sum(share.values())
    if tot < MIN_AREA: continue
    in_inca = s.intersection(inca).area / s.area > 0.5
    for parent, a in sorted(share.items(), key=lambda kv: -kv[1]):
        if a < MIN_AREA: continue  # retalhos
        if parent == "_none": continue
        pidx = keys.index(parent)
        gen = []
        for e in eras:
            nm = e["u"][e["m"][pidx]][0] or "?"
            for y in range(max(e["y0"], 1400), min(e["y1"], GEN_TO) + 1):
                if PLACE.search(nm) or (INCA.search(nm) and not in_inca): gen.append(y)
        label = LABEL.get(n, n)
        pieces = [(None, s.difference(GSHP_ALL))] + [(g, s.intersection(GSHP[g])) for g in GROUPS]
        for g, part in pieces:
            pa = sum(part.intersection(fg[i]).area for i in tree.query(part, predicate="intersects") if keys[fu[i]] == parent) if not part.is_empty else 0
            if pa < MIN_AREA: continue
            yrs = {}
            for r in (["gen"] if g is None else GROUPS[g][1]):
                if r == "gen":
                    for y in gen: yrs[y] = label
                else:
                    for y in range(r[0], r[1] + 1): yrs[y] = r[2] or GLABEL.get((g, n), label)
            if not yrs: continue
            rng = []
            for y in sorted(yrs):
                if rng and rng[-1][1] == y - 1 and rng[-1][2] == yrs[y]: rng[-1][1] = y
                else: rng.append([y, y, yrs[y]])
            key = f"{PFX}{n} | {parent}" + (f" | {g}" if g else "")
            cut = {"map": MAP, "name": n, "from": [parent]}
            if g: cut["iso"] = GROUPS[g][0]
            else: cut["iso_not"] = ALL_G
            entries.append({"key": key, "cut": cut})
            rows.append([key, parent, rng])
if True:  # o resto de cada estado (terra sem povo no mapa de 1600), cortado depois dos povos
    for g, (isos, rr) in GROUPS.items():
        G = GSHP[g]; share = {}
        for i in tree.query(G, predicate="intersects"):
            a = G.intersection(fg[i]).area
            if a > 0: share[keys[fu[i]]] = share.get(keys[fu[i]], 0) + a
        for parent, a in share.items():
            if a < 0.05 or parent == "_none": continue
            key = f"{PFX}{REST} | {parent} | {g}"
            entries.append({"key": key, "cut": {"bbox": [110, -45, 155, -9] if REG == "au" else [-180, -90, 180, 90], "iso": isos, "from": [parent]}})  # Austrália: sem as ilhas desabitadas (Lord Howe)
            rows.append([key, parent, [[r[0], r[1], r[2] or REST] for r in rr if r != "gen"]])
OVR["1900"] += entries
open(OVR_PATH, "w").write(json.dumps(OVR, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
import os
with open(os.path.join(os.path.dirname(os.path.realpath(__file__)), f"hist-{REG}.mjs"), "w") as fo:
    fo.write(f"// Gerado por gen-natives.py: povos nativos {dict(sa='da América do Sul', na='da América do Norte', au='da Austrália')[REG]} do mapa de {MAP} do historical-basemaps (chave, unidade de origem, [ano inicial, ano final, nome]).\n")
    fo.write(f"export const {REG.upper()}_NATIVES = [\n" + ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in rows) + ",\n];\n")
print("povos", len(groups), "chaves", len(rows))
