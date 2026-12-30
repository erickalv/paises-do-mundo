"""python3 pontos_em.py bNN lon,lat,ano…: o governo à vista em cada ponto e ano, logo depois da emenda (bloco.pkl)"""
import sys,pickle,os
from shapely.geometry import Point
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))
F={}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'funda.txt')):
    q=l.rstrip('\n').split('|')
    if len(q)==5 and l[0]!='#': F.setdefault(q[0],[]).append((int(q[1]),q[2]))
def mostra(n,a):   # o nome que o app mostra: antes da fundação vale o nome antigo (funda.txt, em cadeia)
    v=n; vi=set()
    while v not in vi:
        vi.add(v); c=[(u,m) for u,m in F.get(v,[]) if a<=u]
        if c: v=min(c)[1]
    return n if v==n else n+' -> '+v
for q in sys.argv[2:]:
    x,y,a=q.split(','); P=Point(float(x),float(y)); a=int(a)
    L=[f for f in B if f['y0']<=a<=f['y1'] and not f['g'].is_empty and f['g'].bounds[0]<=P.x<=f['g'].bounds[2] and f['g'].bounds[1]<=P.y<=f['g'].bounds[3] and f['g'].contains(P)]
    L.sort(key=lambda f:(f.get('z',1),-f['g'].area)); print(q,mostra(next((n for p,r,n in E[L[-1]['e']]['nomes'] if p<=a<=r),''),a) if L else '(mapa do app)')
