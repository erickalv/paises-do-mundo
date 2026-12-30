"""python3 antes.py NN ANO: na divisão (m3.pkl), nomes em vigor no ANO cujo artigo dá fundação mais tarde (ficha year_start). Antes da emenda: vira regra em nasce.txt, funda.txt ou nomesNN.py"""
import json,pickle,re,sys,glob
n,Y=sys.argv[1],int(sys.argv[2]); m=pickle.load(open(f'/home/user/b{n}/m3.pkl','rb')); T,N=m[0],m[1]; art={}
for a in sorted(glob.glob('/home/user/b[3-7][0-9]/fichas*.txt')):
    for l in open(a):
        q=l.rstrip('\n').split('|')
        if len(q)==5 and l[0]!='#': art[q[0]]=q[4]
F={}
for l in open('/home/user/funda.txt'):
    q=l.rstrip('\n').split('|')
    if len(q)==5 and l[0]!='#': F.setdefault(q[0],[]).append((int(q[1]),q[2])); art.setdefault(q[2],q[4])
nasce=[(l.split('|')[0],int(l.split('|')[1].split(';')[0]),l.split('|')[2]) for l in open('/home/user/nasce.txt') if '|' in l and l[0]!='#']
def ini(t):
    try: s=open('/home/user/b57/wiki/'+t+'.txt').read(9000)
    except OSError: return
    q=re.search(r'\|\s*year_start\s*=\s*(?:\{\{circa\|)?[^\d\n|]{0,12}(\d{3,4})',s); return q and int(q[1])
S={}
for f in T:
    if f['y0']<=Y<=f['y1']: S[N[f['e']]]=S.get(N[f['e']],0)+f['g'].area
for k in sorted(S):
    v=k; 
    while any(Y<=a and d!=v for a,d in F.get(v,[])): v=min((a,d) for a,d in F[v] if Y<=a)[1]
    y=art.get(v) and ini(art[v])
    if y and y>Y and not any(v.startswith(p) and a>Y and not c for p,a,c in nasce): print(y,'|',k,'' if v==k else '-> '+v,'|',art[v],'|',round(S[k],2))
