"""muda.py NN: para as cidades da prova do bloco seguinte (cidades{NN-1}.py), os donos ano a ano na divisão do bloco NN (m3.pkl), só das que mudam no bloco ou diferem do 1º ano do seguinte; agrupa cidades com a mesma história"""
import pickle,sys,re,collections,shapely,numpy as np
from shapely.geometry import Point
nn=int(sys.argv[1]); m=pickle.load(open(f'/home/user/b{nn}/m3.pkl','rb')); N=m[1]; T=m[0]
s=open(f'/home/user/b{nn-1}/cidades{nn-1}.py').read(); i=s.index("T='''")+5; L=[l for l in s[i:s.index("'''",i)].strip('\n').split('\n') if '|' in l]
ys=range(min(e['y0'] for e in T),max(e['y1'] for e in T)+1); Q=shapely.STRtree([e['g'] for e in T]); G=collections.OrderedDict(); vis=set()
for l in L:
    h,r=l.split('|',1); n,x,y=h.rsplit(' ',2)
    if (x,y) in vis: continue
    vis.add((x,y)); p=Point(float(x),float(y)); K=[T[i] for i in sorted(Q.query(p,predicate='within'))]; r2=[]
    for a in ys:
        k=[e for e in K if e['y0']<=a<=e['y1']]; v=N[max(k,key=lambda e:e['z'])['e']] if k else '-'
        if r2 and r2[-1][1]==v: continue
        r2.append((a,v))
    d=r.split(';')[0].split(' ',1); prox=d[1] if len(d)>1 else ''
    ult=r2[-1][1]; igual=any(ult.startswith(q.strip()) for q in prox.split('/')) and len(prox)>2
    if len(r2)>1 or not igual: G.setdefault((' · '.join(f'{a%100:02d} {v[:34]}' for a,v in r2),'' if igual else prox[:40]),[]).append(n)
for (h,p),c in G.items(): print(', '.join(c)[:150],'|',h,('>> '+p) if p else '')
