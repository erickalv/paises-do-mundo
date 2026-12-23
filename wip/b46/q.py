"""resumo do OHM por país e período: q.py AAA BBB ... [y0 y1]"""
import pickle,sys
from zonas import km2
B=pickle.load(open('bruto.pkl','rb')); N={r['id']:r['n'] for r in pickle.load(open('ohm.pkl','rb'))}
a=[x for x in sys.argv[1:] if not x.isdigit()]; ys=[int(x) for x in sys.argv[1:] if x.isdigit()] or [1789,1799]
for k in a:
    o,f=B[k]; ant=None
    for y in range(ys[0],ys[1]+1):
        if o[y]!=ant: ant=o[y]; print(k,y,'; '.join(f"{N.get(i,'—')}({km2(g)/1000:.1f})" for i,g in f[o[y]].items() if km2(g)>20))
