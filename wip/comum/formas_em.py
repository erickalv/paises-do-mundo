"""python3 formas_em.py bNN lon lat ANO…: as formas empilhadas num ponto (a última é a que aparece), com camada, anos e origem"""
import sys,pickle
from shapely.geometry import Point
b,x,y=sys.argv[1:4]; B,E=pickle.load(open(f'/home/user/{b}/bloco.pkl','rb')); P=Point(float(x),float(y))
for a in map(int,sys.argv[4:]):
    print('##',a)
    for f in sorted((f for f in B if f['y0']<=a<=f['y1'] and not f['g'].is_empty),key=lambda f:(f.get('z',1),-f['g'].area)):
        q=f['g'].bounds
        if q[0]<=P.x<=q[2] and q[1]<=P.y<=q[3] and f['g'].contains(P): print(f.get('z',1),f['y0'],f['y1'],next((n for p,q,n in E[f['e']]['nomes'] if p<=a<=q),''),round(f['g'].area,3),str(f.get('f'))[:70])
