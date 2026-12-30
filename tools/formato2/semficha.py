"""python3 semficha.py bNN bMM: nomes da divisão de bNN (m3.pkl) sem ficha em fichasNN.txt, nas entidades da emenda bMM nem em remenda.py; rodar antes da emenda"""
import sys,pickle
sys.path.insert(0,'/home/user'); import remenda
b,m=sys.argv[1:3]; T,N=pickle.load(open(f'/home/user/{b}/m3.pkl','rb'))[:2]
E=pickle.load(open(f'/home/user/{m}/bloco.pkl','rb'))[1]; tem={n for v in E.values() for _,_,n in v['nomes']}
FI={l.split('|')[0] for l in open(f'/home/user/{b}/fichas{b[1:]}.txt') if '|' in l}
for q in (f'/home/user/b31/eras.pkl',):
    for v in pickle.load(open(q,'rb')).values(): tem|=set(v)
print(sorted({N[e['e']] for e in T}-tem-FI-set(remenda.FICHA)))
