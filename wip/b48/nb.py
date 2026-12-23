"""nomes do OHM na divisão por país: python3 nb.py 1763 1788 PAÍS..."""
import pickle,sys,collections
from zonas import km2
B=pickle.load(open('bruto.pkl','rb')); N={r['id']:r['n'] for r in pickle.load(open('ohm.pkl','rb'))}
a,b=int(sys.argv[1]),int(sys.argv[2]); c={}
def fx(l):
    o=[]
    for y in sorted(l):
        if o and o[-1][1]==y-1: o[-1][1]=y
        else: o.append([y,y])
    return ' '.join(f'{p%100}-{q%100}' if p!=q else str(p%100) for p,q in o)
for k in sys.argv[3:]:
    d=collections.defaultdict(lambda:collections.defaultdict(list))
    for y in range(a,b+1):
        for i,g in B[k][1][B[k][0][y]].items():
            q=c.setdefault(id(g),round(km2(g)/1000,1))
            if q>=.1: d[N.get(i,'—')][q].append(y)
    print(k,'; '.join(n+' '+','.join(f'{q}[{fx(l)}]' for q,l in v.items()) for n,v in d.items()))
