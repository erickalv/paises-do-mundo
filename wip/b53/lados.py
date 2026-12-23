"""lista os nomes da divisão guardada num ano, com países e km2: python3 lados.py ../b42/d2.pkl 1733 [regex]"""
import pickle,sys,re,collections
from zonas import km2
D=pickle.load(open(sys.argv[1],'rb')); y=int(sys.argv[2]); r=re.compile(sys.argv[3] if len(sys.argv)>3 else '.'); N=collections.defaultdict(lambda:collections.defaultdict(int))
for a,L in D[y].items():
    for n,g,_ in L:
        if r.search(str(n)): N[str(n)][a]+=km2(g)
for n,d in sorted(N.items()): print(n,{a:round(v) for a,v in sorted(d.items(),key=lambda t:-t[1])[:9]})
print('Z',sorted({n for n,a,b,g in D['Z'] if a<=y<=b and r.search(n)}))
