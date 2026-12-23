import pickle,sys
from shapely.geometry import Point
F,E=pickle.load(open(sys.argv[1],'rb'))
for t in sys.argv[2].split(';'):
    n,x,y=t.split(','); p=Point(float(x),float(y))
    print(n,{a:next((E[f['e']]['nomes'][-1][2]+('*' if f['z'] else '') for f in sorted(F,key=lambda f:-bool(f['z'])) if f['y0']<=a<=f['y1'] and f['g'].contains(p)),None) for a in map(int,sys.argv[3:])})
