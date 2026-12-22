"""Nome de cada entidade em cada ano, tirado do mapa atual (conferido à mão) quando ele fala do mesmo Estado:
python3 nomes.py SAIDA.json -> {entidade: {pt, qid, pais, nomes:[[y0,y1,nome],...]}}
Só vale o nome cujo começo (antes do parêntese) tem as palavras do nome da entidade; "Anatólia (Sultanato de Rum...)" é nome de região, não do Estado."""
import json, re, sys, unicodedata, collections
from fontes import *
FRACAS={'de','da','do','das','dos','e','reino','ducado','condado','principado','grao','imperio','republica','emirado','sultanato','coroa','grande','estado','taifa','califado','estados'}
pal=lambda t:{x for x in re.findall(r'\w+',unicodedata.normalize('NFD',t).encode('ascii','ignore').decode().lower()) if x not in FRACAS}
def serve(e,n): a,b=pal(TAB.e[e]['pt'].split(' (')[0]),pal(n.split(' (')[0]); return bool(a) and a<=b or bool(b) and b<=a
r={i:[] for i in ORD}
for y in range(1000,1301):
    c,n=atual(y); km=np.bincount(c.ravel(),weights=CELL.ravel(),minlength=len(n)+1); mel={}
    for k in km[1:].nonzero()[0]:
        if n[k]:
            e=TAB.de_app(n[k])
            if e and serve(e,n[k]) and km[k+1]>mel.get(e,(0,))[0]: mel[e]=(km[k+1],n[k])
    for e,(_,nm) in mel.items():
        L=r[e]
        if L and L[-1][2]==nm and L[-1][1]==y-1: L[-1][1]=y
        else: L.append([y,y,nm])
json.dump({i:dict(pt=e['pt'],qid=e['qid'],pais=[[p,max(a,-9999),min(b,9999)] for p,a,b in e['pais']],nomes=r[i]) for i,e in TAB.e.items()},open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
print('entidades com nome do app',sum(bool(v) for v in r.values()),'nomes',len({x[2] for v in r.values() for x in v}))
print('nome trocado:',[(i,v[0][2]) for i,v in r.items() if v and v[0][2].split(' (')[0]!=TAB.e[i]['pt'].split(' (')[0]])
