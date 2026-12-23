"""python3 testa.py BLOCO 'Nome,lon,lat;…': donos de cada cidade ano a ano na divisão (m3.pkl), antes da emenda"""
import pickle,sys
from shapely.geometry import Point
m=pickle.load(open(f'/home/user/b{sys.argv[1]}/m3.pkl','rb')); N=m[1]; T=m[0]
ys=range(min(e['y0'] for e in T),max(e['y1'] for e in T)+1)
for q in sys.argv[2].split(';'):
    n,x,y=q.split(','); p=Point(float(x),float(y)); L=[e for e in T if e['g'].contains(p)]; r=[]
    for a in ys:
        k=[e for e in L if e['y0']<=a<=e['y1']]; v=N[max(k,key=lambda e:e['z'])['e']] if k else '-'
        if r and r[-1][2]==v: r[-1][1]=a
        else: r.append([a,a,v])
    print(n+':','; '.join(f'{a%100:02d}-{b%100:02d} {v}' for a,b,v in r)[:400])
