"""python3 cidfinal.py bNN NN…: as cidades com data de cidNN.txt conferidas no resultado final da emenda (bloco.pkl), por região; (mapa do app) = governo que o mapa de base já mostra, conta à parte"""
import sys,pickle,os,re,collections
from shapely.geometry import Point
D=os.path.dirname(os.path.abspath(__file__))
B,E=pickle.load(open(f'{D}/{sys.argv[1]}/bloco.pkl','rb'))
A=[(f['y0'],f['y1'],f.get('z',1),f['g'].bounds,f['g'].area,f['g'],f['e']) for f in B if not f['g'].is_empty]
F={}
for l in open(D+'/funda.txt'):
    q=l.rstrip('\n').split('|')
    if len(q)==5 and l[0]!='#': F.setdefault(q[0],[]).append((int(q[1]),q[2]))
def nomes(n,a):
    v=n; vi=[]
    while v not in vi:
        vi.append(v); c=[(u,m) for u,m in F.get(v,[]) if a<=u]
        if c: v=min(c)[1]
    return vi
def reg(x,y):
    if x<-25: return 'Américas'
    if y>=36 and x<40 and not(x>26 and y<42) and not(-1<x<12 and y<37.4): return 'Europa'
    if (x>110 and y<-10) or (x>140 and y<20): return 'Oceania'
    if (x<34.2 and y<37.4) or (x<52 and y<13): return 'África'
    if x<63: return 'Oriente Médio e Cáucaso'
    if y>50: return 'Sibéria'
    if x<92 and y<36: return 'Índia'
    return 'Ásia Central, China, Coreia e Japão' if y>=22 else 'Sudeste Asiático'
R=collections.defaultdict(collections.Counter)
for n in sys.argv[2:]:
    for l in open(f'{D}/b{n}/cid{n}.txt'):
        m=re.match(r'(.+?)\s(-?[\d.]+)\s(-?[\d.]+)\|(.+)',l)
        if not m: continue
        x,y=float(m[2]),float(m[3]); P=Point(x,y)
        for q in m[4].split(';'):
            a,e=q.strip().split(' ',1); a=int(a)
            L=[t for t in A if t[0]<=a<=t[1] and t[3][0]<=x<=t[3][2] and t[3][1]<=y<=t[3][3] and t[5].contains(P)]
            r=reg(x,y)
            if not L: R[r]['base']+=1; print('base',m[1],a,e); continue
            t=max(L,key=lambda t:(t[2],-t[4])); v=nomes(next((nn for p,s,nn in E[t[6]]['nomes'] if p<=a<=s),''),a)
            if any(k.startswith(e.strip()) for k in v): R[r]['ok']+=1
            else: R[r]['difere']+=1; print('DIFERE',m[1],a,'esperado',e,'| veio',' -> '.join(v))
for r,c in R.items(): print('REGIÃO',r,dict(c))
print('TOTAL',dict(sum(R.values(),collections.Counter())))
