import pickle,sys
from shapely.geometry import Point
B,E=pickle.load(open(sys.argv[1],'rb')); a,b=int(sys.argv[3]),int(sys.argv[4])
for p in sys.argv[2].split(';'):
    n,x,y=p.split(','); P=Point(float(x),float(y)); print('##',n)
    for f in sorted((f for f in B if f['y0']<=b and f['y1']>=a and f['g'].contains(P)),key=lambda f:f['y0']): print('   ',f['y0'],f['y1'],f['e'],'z' if f['z'] else '',round(f['g'].area,1))
