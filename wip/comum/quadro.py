"""quadro.py PASTA_BNN ANO oeste sul leste norte passo: quadro de letras de quem se vê em cada ponto (mesma regra de visiveis.py)"""
import pickle,sys,shapely,collections,numpy as np
from shapely.geometry import box
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; W,S,L,N,P=map(float,sys.argv[3:8])
X=np.arange(W,L,P); Y=np.arange(N,S,-P*.6); xx,yy=np.meshgrid(X,Y)
for y in map(int,sys.argv[2].split(',')):
    T=np.full(xx.shape,'',object)
    for z in (1,0):
        for f in B:
            if f['e'][:2]!='c-' or bool(f['z'])!=bool(z) or not f['y0']<=y<=f['y1'] or not f['g'].intersects(box(W,S,L,N)): continue
            n=next(q[2] for q in E[f['e']]['nomes'] if q[0]<=y<=q[1]); shapely.prepare(f['g']); m=shapely.contains_xy(f['g'],xx,yy)&(T==''); T[m]=n
    C=collections.Counter(T[T!='']); L_='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'; K={n:(L_[i] if i<len(L_) else '?') for i,(n,_) in enumerate(C.most_common())}
    print(y); [print(f'{Y[j]:5.1f} '+''.join(K.get(v,'.') for v in T[j])) for j in range(len(Y))]
    print(' '.join(f'{k}={n[:34]}' for n,k in K.items()))
