"""emendas.py: leva aos assets correções pontuais de governo sem gerar leaders.json de novo (o Archigos não é baixável da nuvem).
As regras ficam em kinds.py e hist-modern.mjs, para a próxima geração completa dar o mesmo resultado; aqui só se aplica.
- issue 60: forma de Estado tirada do parêntese (kinds.PARENTESE)
- issue 77: Tibete antes dos dalai-lamas (kinds.FORM["Tibete"])
- issue 61: a ocupação aliada da Áustria acaba em 1955: em 31/dez/1955 ela já era soberana, com o presidente Theodor Körner (1951–1957)
  e o chanceler Julius Raab (1953–1961)
python3 tools/leaders/emendas.py [--grava]   (pode ser repetido)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kinds
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../android/app/src/main/assets/")
D = {f: json.load(open(A + f + ".json", encoding="utf-8")) for f in ("leaders", "history", "religion")}
L, H, R = D["leaders"], D["history"], D["religion"]

def junta(tt):
    o = []
    for a, z, v in tt:
        if o and o[-1][1] == a - 1 and o[-1][2] == v: o[-1][1] = z
        else: o.append([a, z, v])
    return o
def troca(n, novo):
    if n in L["t"] and L["t"][n] != novo:
        print(n, "|", *L["t"][n], "->", *novo); L["t"][n] = novo

for n in sorted(kinds.PARENTESE):
    if n in L["t"]: troca(n, junta([[a, z, kinds.NAMED[n]] for a, z, _ in L["t"][n]]))
    else: print("SEM ENTRADA", n)
for n, tt in list(L["t"].items()):
    if n.startswith("Tibete (") and any("dalai-lama" in v for _, _, v in tt):
        troca(n, junta([[y, y, kinds.form_of(n, y)] for a, z, _ in tt for y in range(a, z + 1)]))

OC = "Áustria (ocupada pelos Aliados)"
for u in H["units"]:
    if u[1] == OC: u[4] = 1954
for t in (L["t"], R):
    if t[OC][-1][1] == 1955: t[OC][-1][1] = 1954
for k in ("t", "l", "c", "g", "h", "hc", "lp", "hp"):
    for e in L[k]["Áustria"]:
        if e[0] == 1956: e[0] = 1955; print("Áustria", k, e)
for e in R["Áustria"]:
    if e[0] == 1956: e[0] = 1955
if "--grava" in sys.argv:
    for f, d in D.items(): open(A + f + ".json", "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
