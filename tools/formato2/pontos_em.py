"""python3 pontos_em.py bNN lon,lat,ano…: o governo à vista em cada ponto e ano, logo depois da emenda (bloco.pkl)"""
import sys,pickle
from shapely.geometry import Point
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))
for q in sys.argv[2:]:
    x,y,a=q.split(','); P=Point(float(x),float(y)); a=int(a)
    L=[f for f in B if f['y0']<=a<=f['y1'] and not f['g'].is_empty and f['g'].bounds[0]<=P.x<=f['g'].bounds[2] and f['g'].bounds[1]<=P.y<=f['g'].bounds[3] and f['g'].contains(P)]
    L.sort(key=lambda f:(f.get('z',1),-f['g'].area)); print(q,next((n for p,r,n in E[L[-1]['e']]['nomes'] if p<=a<=r),'') if L else '(mapa do app)')
