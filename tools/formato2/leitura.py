"""python3 leitura.py bNN ANO [ANO2]: o mundo lido por cidade. Cada governo e as cidades que ele tem em 31/dez (as cerca de 900 da prova cidadesNN.py),
em ordem alfabética; as que só vêm do mapa do app saem com *. Para ler inteiro no 1º e no último ano: acha governo certo em lugar errado, que a prova herdada não vê."""
import pickle,sys,re,os,collections,shapely
from shapely.geometry import Point
P=sys.argv[1]; N=P[1:]; B,E=pickle.load(open(f'/home/user/{P}/bloco.pkl','rb'))[:2]
C={}
CF=f'/home/user/{P}/cidades{N}.py'
if not os.path.exists(CF): CF=f'/home/user/{P}/cidades{int(N)-1}.py'
for l in open(CF):
    m=re.match(r"^([^|\s'\"]+) (-?[\d.]+) (-?[\d.]+)\|",l)
    if m: C[m[1]]=(float(m[2]),float(m[3]))
ns=list(C); pts=shapely.points([C[n] for n in ns])
os.chdir('/home/user/'+P); sys.path[:0]=['/home/user/'+P]
import comp
for y in map(int,sys.argv[2:]):
    R={}
    for z in (0,1):
        F=[f for f in B if f['e'][:2]=='c-' and bool(f['z'])==bool(z) and f['y0']<=y<=f['y1'] and not f['g'].is_empty]; F.sort(key=lambda f:f['g'].area)   # entre iguais, a menor por cima, como no app
        T=shapely.STRtree([f['g'] for f in F]); i,j=T.query(pts,predicate='within'); ja=set()
        for a,b in sorted(zip(i.tolist(),j.tolist())):
            if a in ja: continue
            ja.add(a); R[a]=next(q[2] for q in E[F[b]['e']]['nomes'] if q[0]<=y<=q[1])
    A,u=comp.atual(y); G=collections.defaultdict(list)
    for k,n in enumerate(ns):
        if k in R: G[R[k]].append(n)
        else:
            x,la=C[n]; v=A[min(1799,int((90-la)/.1)),min(3599,int((x+180)/.1))]; G['*'+(str(u[v-1][0]) if v else '(mar)')].append(n)
    print('##',y,len(ns),'cidades'); [print(n,':',' '.join(sorted(G[n]))) for n in sorted(G,key=lambda n:n.lstrip('*'))]
