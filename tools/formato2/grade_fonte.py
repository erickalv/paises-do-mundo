"""grade_fonte.py FONTE.pkl ANO x0,y0,x1,y1 PASSO: a mesma grade de letras de grade.py, mas com as formas de uma fonte (clio.pkl, ohm.pkl)"""
import pickle,sys,shapely,string,numpy as np
CL=pickle.load(open(sys.argv[1],'rb')); y=int(sys.argv[2]); x0,y0,x1,y1=map(float,sys.argv[3].split(',')); p=float(sys.argv[4])
X=np.arange(x0,x1+1e-6,p); Y=np.arange(y1,y0-1e-6,-p); P=shapely.points([(a,b) for b in Y for a in X]); G=[['.']*len(X) for _ in Y]; S=string.ascii_uppercase+string.ascii_lowercase; L={}
for r in CL:
    if isinstance(r,dict): r=(r['n'],r['y0'],r['y1'],r['g'])
    if r[1]<=y<=r[2] and r[3].intersects(shapely.box(x0,y0,x1,y1)):
        shapely.prepare(r[3])
        for i in np.nonzero(shapely.contains(r[3],P))[0]: a,b=divmod(int(i),len(X)); G[a][b]=L.setdefault(r[0],S[len(L)%52])
for r,b in zip(G,Y): print(f'{b:6.1f} '+''.join(r))
print('; '.join(f'{v}={k}' for k,v in L.items()))
