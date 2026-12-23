"""grade.py PASTA_BNN ANO x0,y0,x1,y1 [passo]: grade de letras com quem governa cada ponto (mesma regra de linha.py), para achar chão no dono errado"""
import pickle,sys,shapely,string,numpy as np
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; y=int(sys.argv[2]); x0,y0,x1,y1=map(float,sys.argv[3].split(',')); p=float(sys.argv[4]) if len(sys.argv)>4 else 1
X=np.arange(x0,x1+1e-6,p); Y=np.arange(y1,y0-1e-6,-p); G=[[None]*len(X) for _ in Y]; P=shapely.points([(a,b) for b in Y for a in X]); bb=shapely.box(x0,y0,x1,y1)
for z in (0,1):
    for f in B:
        if f['e'][:2]!='c-' or bool(f['z'])!=bool(z) or not f['y0']<=y<=f['y1'] or not f['g'].intersects(bb): continue
        n=next(q[2] for q in E[f['e']]['nomes'] if q[0]<=y<=q[1]); shapely.prepare(f['g'])
        for i in np.nonzero(shapely.contains(f['g'],P))[0]:
            r,c=divmod(int(i),len(X))
            if z or G[r][c] is None: G[r][c]=n
L={}; S=string.ascii_uppercase+string.ascii_lowercase+string.digits+'!@#$%&*+=?'
for r,b in zip(G,Y): print(f'{b:6.1f} '+''.join('.' if n is None else L.setdefault(n,S[len(L)%len(S)]) for n in r))
print('; '.join(f'{v}={k}' for k,v in L.items()))
