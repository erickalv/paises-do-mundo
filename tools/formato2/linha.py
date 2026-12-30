"""python3 linha.py bloco.pkl 'nome,lon,lat;…' [ano1 ano2]: quem governa cada ponto ao longo dos anos (nome em vigor), trechos iguais juntos"""
import pickle,sys
from shapely.geometry import Point
B,E=pickle.load(open(sys.argv[1],'rb')); a0,b0=(int(x) for x in sys.argv[3:5]) if len(sys.argv)>4 else (1550,1899)
for s in sys.argv[2].split(';'):
    n,x,y=s.split(','); p=Point(float(x),float(y)); D={}
    for f in B:
        if f['e'][:2]!='c-' or f['y1']<a0 or f['y0']>b0: continue
        l,s_,r,t=f['g'].bounds
        if not(l<=p.x<=r and s_<=p.y<=t) or not f['g'].contains(p): continue
        for a in range(max(a0,f['y0']),min(b0,f['y1'])+1):
            if a not in D or f['z']: D[a]=next(q[2] for q in E[f['e']]['nomes'] if q[0]<=a<=q[1])
    o=[]
    for a in range(a0,b0+1):
        v=D.get(a,'-')
        if o and o[-1][2]==v: o[-1][1]=a
        else: o.append([a,a,v])
    print(n+':','; '.join(f'{a}-{b} {v}' for a,b,v in o))
