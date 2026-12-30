"""quem tem cada ponto: python3 onde.py arq.pkl 'nome,lon,lat;...' ano ano..."""
import pickle,sys
from shapely.geometry import Point
D=pickle.load(open(sys.argv[1],'rb')); D=D.get('D',D)
for t in sys.argv[2].split(';'):
    n,x,y=t.split(','); p=Point(float(x),float(y)); print(n,{a:next((q for l in D[a].values() for q,g,*_ in l if g.contains(p)),None) for a in map(int,sys.argv[3:])})
