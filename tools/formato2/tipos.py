"""tipos.py: corrige a forma de governo/situação que o app mostra, pela tabela tipos.txt (ver o cabeçalho dela).
O app lê primeiro leaders.json (por nome) e só depois hist2.json (por ficha): a correção vai para o arquivo de onde o texto veio.
python3 tipos.py [--grava]   (sem --grava só mostra)"""
import json,re,sys,os,collections
D=os.path.dirname(os.path.abspath(__file__)); A=os.environ.get('ASSETS') or os.path.join(D,'../../android/app/src/main/assets')
H=json.load(open(A+'/hist2.json')); LJ=json.load(open(A+'/leaders.json')); LT=LJ['t']; U=H['u']
R=[]; D_=[]; RR=[]
for l in open(os.path.join(D,'tipos.txt')):
    if l.startswith('R | '): RR.append(re.split(r'\s\|\s',l.strip())[1:])
    elif l.startswith('D | '): D_.append(re.split(r'\s\|\s',l.strip())[1:])
    elif l.strip() and l[0]!='#':
        n,de,pa,an=[x.strip() for x in re.split(r'\s\|\s',l.strip())]
        R.append((re.compile(n),de,pa,(1000,2026) if an=='*' else tuple(map(int,an.split('-'))),l.strip()))
at=lambda L,y:next((q[2] for q in L if q[0]<=y<=q[1]),None)
def poe(L,muda):
    """muda = {ano: texto}; devolve a lista de faixas com os anos trocados"""
    Y={}
    for a,z,v in L:
        for y in range(a,z+1): Y.setdefault(y,v)
    Y.update(muda); o=[]
    for y in sorted(Y):
        if o and o[-1][1]==y-1 and o[-1][2]==Y[y]: o[-1][1]=y
        else: o.append([y,y,Y[y]])
    return o
mh=collections.defaultdict(dict); mj=collections.defaultdict(dict); usos=collections.Counter(); rel=collections.defaultdict(list)
for k,u in U.items():
    for a,z,n in u['n']:
        for y in {y for q in u['p'] for y in range(max(a,q[0]),min(z,q[1])+1)}:
            v=at(LT.get(n,[]),y); j=v is not None; v=v if j else at(u.get('t',[]),y)
            for i,(rx,de,pa,(y0,y1),l) in enumerate(R):
                if y0<=y<=y1 and rx.search(n) and (v is None if de=='-' else v is not None and re.fullmatch(de,v)):
                    novo=n.split(" ")[0].replace("Grão-D","Grão-d") if pa=="=" else pa
                    if novo!=v:
                        (mj[n] if j else mh[k])[y]=novo; usos[i]+=1; rel[(n,v,novo,'J' if j else 'H')].append(y)
                    break
for (n,v,novo,j),Y in sorted(rel.items(),key=str): print(j,n,'|',v,'->',novo,'|',min(Y),max(Y))
for i,r in enumerate(R):
    if not usos[i]: print('SEM USO:',r[4])
print('nomes',len({x[0] for x in rel}),'fichas',len(mh),'nomes em leaders.json',len(mj))
if '--grava' in sys.argv:
    for k,m in mh.items(): U[k]['t']=poe(U[k].get('t',[]),m)
    for n,an,txt in D_:
        a,z=map(int,an.split('-')); fs=[u for u in U.values() if any(q[2]==n and q[0]<=z and q[1]>=a for q in u['n'])]; assert fs,n
        for u in fs: u['o']=poe(u.get('o',[]),{y:txt for y in range(a,z+1) if at(u['n'],y)==n})
    for rx,de,pa in RR:
        for u in U.values():
            if any(re.search(rx,q[2]) for q in u['n']): u['r']=[[a,z,pa if v==de else v] for a,z,v in u.get('r',[])]
    for n,m in mj.items(): LT[n]=poe(LT[n],m)
    for f,d in (('hist2',H),('leaders',LJ)): open(f'{A}/{f}.json','w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
