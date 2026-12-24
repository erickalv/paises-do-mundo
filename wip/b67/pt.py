"""quem tem o ponto: python3 pt.py [d2.pkl] < 'nome lon lat [ano,ano]' -> divisão do bloco seguinte em 1700 (com zonas) e mapa do app nos anos"""
import sys,pickle
from shapely.geometry import Point
import comp
P=[l.split() for l in sys.stdin if l.strip()]
D=pickle.load(open('../b42/d2.pkl','rb')); L=[(n,g) for l in D[1700].values() for n,g,_ in l]; Z=[(z[0],z[3]) for z in D['Z'] if z[1]<=1700<=z[2]]
Y=[1683,1690,1699]
A={}
for p in P:
    n,x,y=p[0],float(p[1]),float(p[2]); q=Point(x,y); a=[m for m,g in L if g.contains(q)]; z=[m for m,g in Z if g.contains(q)]; o=[]
    for t in Y:
        if t not in A: A[t]=comp.atual(t)
        m,u=A[t]; i=m[int((90-y)/.1),int((x+180)/.1)]; o.append(u[i-1][0] if i else '-')
    print(n,'| 1700:',a,z,'| app',' / '.join(str(v) for v in dict.fromkeys(o)))
