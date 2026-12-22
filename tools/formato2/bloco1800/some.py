import pickle,comp,collections,numpy as np
from rasterio.features import rasterize
F,NM,US=pickle.load(open('m3.pkl','rb')); ER=pickle.load(open('eras.pkl','rb'))
R=collections.defaultdict(list)
for y in range(1919,1946):
    fs=[f for f in F if f['y0']<=y<=f['y1'] and y in US[NM[f['e']]]]
    fs.sort(key=lambda f:(f['z'],-f['g'].area))
    M=rasterize([(f['g'],i+1) for i,f in enumerate(fs)],(comp.H,comp.W),transform=comp.T,fill=0,dtype='int32')
    A,u=comp.atual(y); nm=[NM[f['e']] for f in fs]
    vis={u[i-1][0] for i in np.unique(A[M==0]) if i>0}|{nm[i-1] for i in np.unique(M) if i>0}
    for i,x in enumerate(u):
        if x[0] and x[0] not in vis:
            m=A==i+1; v,c=np.unique(M[m],return_counts=True); a=sorted([(int(k),nm[j-1] if j else '-') for j,k in zip(v,c)],reverse=True)[:3]
            R[x[0],str([n for _,n in a])].append(y)
for (n,a),l in sorted(R.items()): print(n,l[0],l[-1],len(l),'->',a[:200])
