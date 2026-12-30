"""tempos.py PASTA_BNN 'nome,lon,lat;…' ano1 ano2: quem governa cada ponto ao longo dos anos (z por cima; entre iguais, a forma menor, como no app)"""
import pickle,sys
from shapely.geometry import Point
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; a,b=int(sys.argv[3]),int(sys.argv[4]); S=sorted((f for f in B if f['e'][:2]=='c-' and f['y0']<=b and f['y1']>=a and not f['g'].is_empty),key=lambda f:f['g'].area)
for t in sys.argv[2].split(';'):
    n,x,y=t.split(','); p=Point(float(x),float(y)); r={}
    for z in (1,0):
        for f in S:
            if f['e'][:2]=='c-' and bool(f['z'])==bool(z) and f['y0']<=b and f['y1']>=a and f['g'].contains(p):
                for Y in range(max(a,f['y0']),min(f['y1'],b)+1): r.setdefault(Y,next(q[2] for q in E[f['e']]['nomes'] if q[0]<=Y<=q[1]))
    o=[]
    for Y in range(a,b+1):
        v=r.get(Y,'-')
        if not o or o[-1][1]!=v: o.append((Y,v))
    print(n,'|',' · '.join(f'{Y} {v[:38]}' for Y,v in o))
